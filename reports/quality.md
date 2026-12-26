# Data quality | AdventureWorks

See [source profile](source_profile.csv) for original shapes, missing cells, exact duplicate counts and SHA-256 digests. Raw files are unchanged. Input has 121,317 lines and 31,465 orders. Output has 121,317 lines, 16 fields, zero missing cells and zero duplicate line IDs.

* All orders are shipped (5). Dates parse from 2022-05-30 through 2025-06-29. Use complete interior periods for comparisons.
* Blank end dates (195) mean open cost intervals. Products without subcategories (209) do not appear on sold lines. Unused fields such as tracking, account references and modification timestamps stay in raw files only.
* Normalized surrounding label spaces and tested for case collisions. Mapped binary channel flags and saved dates in ISO format. Dimension joins preserve all lines. Use positive unit costs with inclusive dates. For 64 lines after the last recorded interval (sales 37,107.22), carry forward the last standard cost and flag estimated=1. Their combined estimated profit is 6,414.38. See cost_check.csv for matched-only results.
* Quantities are positive, discounts within 0–1 and prices nonnegative. Recomputed extended prices match within 0.000001. Largest absolute order subtotal difference is 0.000050 from precision differences. Use unrounded line totals.
* Retained 10,737 sales above the upper IQR fence of 2,763.74 (Q3 + 1.5 × IQR). Large lines reconcile to headers. Kept 21,829 negative-profit lines to measure exposure. No imputation of sales or removal of repeated purchases.
