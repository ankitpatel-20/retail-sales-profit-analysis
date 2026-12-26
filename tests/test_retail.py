"""Regression tests for this fixed Microsoft snapshot. Run from repository root."""
import hashlib
import json
from pathlib import Path
import sqlite3
import unittest
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]


class RetailTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x = pd.read_csv(ROOT/'data/cleaned/lines.csv')
        cls.db = sqlite3.connect((ROOT/'data/retail.sqlite').as_uri()+'?mode=ro', uri=True)

    @classmethod
    def tearDownClass(cls):
        cls.db.close()

    def test_inputs(self):
        files = pd.read_csv(ROOT/'reports/source_profile.csv')
        self.assertEqual(len(files), 7)
        for row in files.itertuples():
            raw = ROOT/'data/raw'/(row.table+'.csv')
            self.assertEqual(hashlib.sha256(raw.read_bytes()).hexdigest(), row.sha256)

    def test_keys(self):
        self.assertEqual(len(self.x), 121317)
        self.assertEqual(self.x.order_id.nunique(), 31465)
        self.assertTrue(self.x.line_id.is_unique)
        self.assertFalse(self.x.isna().any().any())
        self.assertEqual(self.db.execute('PRAGMA integrity_check').fetchone()[0], 'ok')
        self.assertEqual(self.db.execute('PRAGMA foreign_key_check').fetchall(), [])

    def test_costs(self):
        x = self.x
        self.assertEqual(x.estimated.sum(), 64)
        np.testing.assert_allclose(x.sales-x.units*x.standard, x.profit, atol=1e-6)
        self.assertAlmostEqual(x.profit.sum(), 12557780.599088, places=4)
        self.assertAlmostEqual(x.sales.sum(), 109846381.399888, places=4)

    def test_queries(self):
        statements = (ROOT/'sql/analysis.sql').read_text().strip().rstrip(';').split(';')
        self.assertEqual(len(statements), 13)
        for statement in statements:
            name = statement.strip().splitlines()[0][3:]
            result = pd.read_sql_query(statement, self.db)
            expected = pd.read_csv(ROOT/'reports'/(name+'.csv'), dtype={'year': str})
            pd.testing.assert_frame_equal(result, expected, check_dtype=False, check_exact=False,
                                          rtol=1e-9, atol=1e-6)

    def test_segments(self):
        for column, report in [('channel','channels'),('category','categories'),('territory','territories')]:
            g = self.x.groupby(column)
            ref = pd.read_csv(ROOT/'reports'/(report+'.csv')).set_index(column).sort_index()
            np.testing.assert_allclose(g.sales.sum(), ref.sales)
            np.testing.assert_allclose(g.profit.sum(), ref.profit)
            np.testing.assert_allclose(100*g.profit.sum()/g.sales.sum(), ref.margin_pct, atol=1e-6)
            np.testing.assert_array_equal(g.order_id.nunique(), ref.orders)

    def test_outputs(self):
        for name in ['dashboards/Retail.html','screenshots/view0.png','screenshots/view2.png',
                     'reports/channel_margin.png','data/raw/license.txt','README.md']:
            self.assertGreater((ROOT/name).stat().st_size, 100)
        notebook = json.loads((ROOT/'notebooks/Retail.ipynb').read_text(encoding='utf8'))
        for cell in notebook['cells']:
            if cell['cell_type']=='code':
                self.assertTrue(cell['execution_count'])
                self.assertFalse(any(o['output_type']=='error' for o in cell['outputs']))

