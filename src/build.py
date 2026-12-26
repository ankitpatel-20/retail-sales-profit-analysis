"""Rebuild the frozen AdventureWorks retail case from the seven original extracts."""
from pathlib import Path
import hashlib
import sqlite3
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "reports"
audit = []


def read(table, fields, names):
    path = ROOT / "data/raw" / (table + ".csv")
    raw = pd.read_csv(path, sep="\t", header=None, encoding="cp1252")
    x = raw[fields].copy()
    x.columns = names.split()
    audit.append([table, len(raw), raw.shape[1], raw.isna().sum().sum(),
                  raw.duplicated().sum(), x.isna().sum().sum(),
                  hashlib.sha256(path.read_bytes()).hexdigest()])
    return x


def clean():
    audit.clear()
    h = read("SalesOrderHeader", [0,2,5,6,12,19], "order_id date status online region subtotal")
    d = read("SalesOrderDetail", [0,1,3,4,6,7,8], "order_id line_id units sku price discount sales")
    p = read("Product", [0,1,18], "sku product sub")
    s = read("ProductSubcategory", [0,1,2], "sub cat subcategory")
    c = read("ProductCategory", [0,1], "cat category")
    r = read("SalesTerritory", [0,1], "region territory")
    costs = read("ProductCostHistory", [0,1,2,3], "sku start end standard")
    pd.DataFrame(audit, columns="table rows columns null_cells duplicate_rows selected_nulls sha256".split()).to_csv(
        REPORT / "source_profile.csv", index=False)
    assert h.status.eq(5).all() and h.online.isin([0,1]).all()
    assert d.units.gt(0).all() and d.discount.between(0,1).all() and d.price.ge(0).all()
    np.testing.assert_allclose(d.sales, d.units*d.price*(1-d.discount), atol=1e-6, rtol=0)
    delta = (d.groupby("order_id").sales.sum() - h.set_index("order_id").subtotal).abs()
    assert delta.notna().all() and delta.max() < .01
    h["date"] = pd.to_datetime(h.date)
    h["channel"] = h.online.map({1:"Online", 0:"Offline"})
    x = d
    for dim, key in [(h,"order_id"), (p,"sku"), (s,"sub"), (c,"cat"), (r,"region")]:
        x = x.merge(dim, on=key, validate="m:1")
        assert len(x) == len(d), key
    # Expand candidate cost intervals, then require one applicable record per line.
    costs = costs.sort_values(["sku","start"])
    costs["last_cost"] = ~costs.duplicated("sku", keep="last")
    x = x.merge(costs, on="sku")
    x["estimated"] = (x.date > pd.to_datetime(x.end)).astype(int)
    x = x[(x.date >= pd.to_datetime(x.start)) &
          (x.last_cost | x.estimated.eq(0))].copy()
    print("Dated costs matched", x.estimated.eq(0).sum(), "of", len(d))
    assert len(x) == x.line_id.nunique() == len(d) and x.standard.gt(0).all()
    for k in ["category","subcategory","product","territory"]:
        x[k] = x[k].str.strip()
        assert x[k].nunique() == x[k].str.casefold().nunique() and x[k].ne("").all()
    x["profit"] = (x.sales - x.units*x.standard).round(6)
    x = x["line_id order_id date channel territory sku product category subcategory units price discount standard estimated sales profit".split()].sort_values("line_id")
    assert not x.isna().any().any()
    x.to_csv(ROOT / "data/cleaned/lines.csv", index=False)
    numeric = x[["units","price","discount","standard","sales","profit"]]
    numeric.describe().T.to_csv(REPORT / "statistics.csv")
    numeric.corr().to_csv(REPORT / "correlations.csv")
    q1, q3 = x.sales.quantile([.25,.75])
    high = q3 + 1.5*(q3-q1)
    (REPORT / "quality.md").write_text(f"""# Data quality | AdventureWorks

See [source profile](source_profile.csv) for original shapes, missing cells, exact duplicate counts and SHA-256 digests. Raw files are unchanged. Input has {len(d):,} lines and {len(h):,} orders. Output has {len(x):,} lines, {x.shape[1]} fields, zero missing cells and zero duplicate line IDs.

* All orders are shipped (5). Dates parse from {x.date.min():%Y-%m-%d} through {x.date.max():%Y-%m-%d}. Use complete interior periods for comparisons.
* Blank end dates ({costs.end.isna().sum()}) mean open cost intervals. Products without subcategories ({p['sub'].isna().sum()}) do not appear on sold lines. Unused fields such as tracking, account references and modification timestamps stay in raw files only.
* Normalized surrounding label spaces and tested for case collisions. Mapped binary channel flags and saved dates in ISO format. Dimension joins preserve all lines. Use positive unit costs with inclusive dates. For {x.estimated.sum()} lines after the last recorded interval (sales {x.loc[x.estimated.eq(1),"sales"].sum():,.2f}), carry forward the last standard cost and flag estimated=1. Their combined estimated profit is {x.loc[x.estimated.eq(1),"profit"].sum():,.2f}. See cost_check.csv for matched-only results.
* Quantities are positive, discounts within 0–1 and prices nonnegative. Recomputed extended prices match within 0.000001. Largest absolute order subtotal difference is {delta.max():.6f} from precision differences. Use unrounded line totals.
* Retained {(x.sales>high).sum():,} sales above the upper IQR fence of {high:,.2f} (Q3 + 1.5 × IQR). Large lines reconcile to headers. Kept {x.profit.lt(0).sum():,} negative-profit lines to measure exposure. No imputation of sales or removal of repeated purchases.
""", encoding="utf8")
    return x


def database(x):
    with sqlite3.connect(ROOT / "data/retail.sqlite") as db:
        db.executescript((ROOT / "sql/schema.sql").read_text())
        for table, cols in [("orders","order_id date channel territory"),
                            ("products","sku product category subcategory"),
                            ("lines","line_id order_id sku units price discount standard estimated sales profit")]:
            frame = x[cols.split()].drop_duplicates().copy()
            if table == "orders":
                frame["date"] = frame.date.dt.strftime("%Y-%m-%d")
            db.executemany(f"INSERT INTO {table} VALUES ({','.join(['?']*len(frame.columns))})",
                           frame.itertuples(index=False, name=None))
        for sql in (ROOT / "sql/analysis.sql").read_text().split(";"):
            if sql.strip():
                name = sql.strip().splitlines()[0][3:]
                result = pd.read_sql_query(sql, db)
                assert not result.empty
                result.to_csv(REPORT / (name+".csv"), index=False, float_format="%.6f")
        assert not db.execute("PRAGMA foreign_key_check").fetchall()
    db.close()


if __name__ == "__main__":
    data = clean()
    database(data)
    from dashboard import render
    render(data, ROOT / "dashboards/Retail.html")
