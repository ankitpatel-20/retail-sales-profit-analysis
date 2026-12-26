# Retail Sales & Profit Analysis

**[Open the live dashboard](https://ankitpatel-20.github.io/retail-sales-profit-analysis/)** · Use the top-right menu to compare online and offline sales by year.

**Where should the sales team review pricing first?** Offline bikes generated $66.33 million in sales but lost an estimated $986,512 at standard cost. Across both channels, bikes were the largest contributor to gross profit. Looking only at category totals would hide the loss.

This AI-assisted portfolio project uses fictional Microsoft AdventureWorks data. It simulates an analysis for a retail sales manager, a merchandise buyer and a finance analyst. It does not describe employment or realized savings.

[Offline dashboard file](dashboards/Retail.html) · [Management brief](reports/brief.md) · [Executed notebook](notebooks/Retail.ipynb) · [SQL](sql/analysis.sql) · [Interview and portfolio kit](reports/portfolio.md)

![Dashboard for all channels](screenshots/view0.png)

## Open the results offline on Windows

1. Extract the entire ZIP with **Extract All**. Double-click **dashboards → Retail.html**. Chrome or Edge can display the file offline. GitHub visitors should download the file first.
2. Use the top-right dropdown. Select **Full period · Offline** and look at Bikes. Switch to Online to compare. Choose 2023 and 2024 for complete calendar years. Hover over chart marks for amounts. Use Ctrl and minus to zoom out on a small screen.
3. Open **reports → brief.md** in a text editor or read it on GitHub. For a guided walkthrough see the [beginner guide](reports/start.md).

## Findings

|Measure|30 May 2022 – 29 June 2025|
|---|---:|
|Net merchandise sales|$109,846,381.40|
|Estimated gross profit|$12,557,780.60|
|Gross margin|11.43%|
|Distinct shipped orders|31,465|
|Units sold|274,914|
|Average order value|$3,491.07|

[Totals](reports/totals.csv) use assumed USD. [Cost sensitivity](reports/cost_check.csv) shows that removing 64 lines with carried-forward costs leaves the rounded margin at 11.43%. Standard costs exclude overhead and selling expenses. These figures cannot establish net income.

## How the project works

* **Source** — Seven unchanged tab-separated CSVs from [Microsoft SQL Server Samples](https://github.com/microsoft/sql-server-samples/tree/master/samples/databases/adventure-works/oltp-install-script), distributed with the [MIT notice](data/raw/license.txt). [Field guide and KPIs](reports/dictionary.md).
* **Preparation** — Python, Pandas and NumPy validate line amounts, match dated costs, normalize categories and write [121,317 clean lines](data/cleaned/lines.csv). See the [quality report](reports/quality.md).
* **Storage** — [SQLite schema](sql/schema.sql) separates orders, products and line items. The retail view joins them. Python executes 13 SQL queries and saves one CSV per query under reports.
* **Presentation** — Plotly embeds nine precomputed views in a single offline file. A Jupyter notebook uses Matplotlib to examine channel differences. Screenshots show the [default](screenshots/view0.png) and [offline](screenshots/view2.png) views.
* **Verification** — [Tests](tests/test_retail.py) check inputs, calculations, relationships, query exports and artifacts. [QA notes](reports/qa.md) cover browser checks.

## Rebuild from source (optional)

The packaged results work without installation. To regenerate them, use Windows with 64-bit Python 3.14 and an internet connection for the initial package install. Open the extracted project folder in File Explorer, type powershell in the address bar and press Enter. Run each line in order.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe src\build.py
.\.venv\Scripts\python.exe -m jupyter nbconvert --execute --to notebook --inplace notebooks\Retail.ipynb
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

To explore interactively, run `.\.venv\Scripts\python.exe -m jupyter lab notebooks\Retail.ipynb`. SQLite is included with Python. Open data/retail.sqlite in any SQLite client and run sql/analysis.sql for independent exploration. The schema script recreates empty tables and is called by the builder before loading data.

This is a frozen case study. Rebuilding replaces generated tables, CSV reports, quality notes and the dashboard. The notebook regenerates the figure. Screenshots and written conclusions describe this snapshot and require review if inputs change. Keep raw files and the Microsoft notice together. The offline version runs without credentials or hosted services. GitHub Pages serves a copy of dashboards/Retail.html as index.html on the gh-pages branch. Refresh that copy after rebuilding the dashboard to update the live site.
