# Verification record

The supplied snapshot was built on Windows using Python 3.14. The installed versions of all seven direct dependencies matched requirements.txt. Plotly was staged in a local package folder. A fresh virtual environment install was not tested.

|Check|Outcome|
|---|---|
|Python rebuild|Completed from the seven raw inputs. See [quality checks](quality.md).|
|SQLite|Integrity and foreign-key checks passed. All 13 queries returned rows and matched CSV exports within rounding tolerance. SQL year labels are read as strings for comparison.|
|Independent totals|Pandas matched SQLite sales, profit, margin and distinct orders by channel, category and territory.|
|Notebook|Executed five code cells in order with nbconvert. Reviewed the saved chart and numerical outputs.|
|Browser|Headless Chrome loaded the local dashboard, switched through nine period/channel views and returned to the default. All four KPI values matched SQLite on each selection. Reviewed default and offline screenshots.|
|Regression tests|Six unittest cases passed. Run from the repository root with python -m unittest discover -s tests -v.|

Browser QA is separate from unittest. To repeat it, install Google Chrome and the optional Python package playwright, then run `python tests/check_browser.py` from the project root. This refreshes both screenshots. Other browsers, mobile sizing and a public GitHub deployment were not tested. The figure is designed for desktop viewing. The channel menu has precomputed selections and no live data refresh.

No real customer data is required. Microsoft sample identifiers remain in the unchanged fictional source. No personal accounts, external publishing or private credentials are needed.
