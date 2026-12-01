import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import plotly.express as px

import app


class DashboardTests(unittest.TestCase):
    def render(
        self, product="all", start="2024-01-01", end="2024-12-31", metric="Total Value"
    ):
        return app.update_dashboard(product, start, end, metric)

    def test_totals_and_row_segments(self):
        cards, bar, line = self.render()
        self.assertEqual(cards[0].children[1].children, "$7,077,560.00")
        self.assertEqual(cards[1].children[1].children, "5,024")
        self.assertEqual(len(bar.data[0].x), 1000)
        self.assertEqual(sum(bar.data[0].y), 7077560)
        self.assertEqual(sum(line.data[0].y), 7077560)

    def test_original_bar_segments_and_hover_are_preserved(self):
        for product in ("all", "Monitor"):
            for metric in ("Total Value", "Quantity"):
                with self.subTest(product=product, metric=metric):
                    _, bar, _ = self.render(product, metric=metric)
                    rows = (
                        app.df
                        if product == "all"
                        else app.df[app.df["Product"] == product]
                    )
                    original = px.bar(rows, x="Product", y=metric)
                    self.assertEqual(list(bar.data[0].x), list(original.data[0].x))
                    self.assertEqual(list(bar.data[0].y), list(original.data[0].y))
                    self.assertEqual(
                        bar.data[0].hovertemplate, original.data[0].hovertemplate
                    )
                    self.assertEqual(bar.layout.barmode, original.layout.barmode)
                    self.assertGreater(bar.data[0].marker.line.width, 0)

    def test_cleared_controls_use_full_dataset(self):
        cards, _, _ = self.render(None, None, None)
        self.assertEqual(cards[0].children[1].children, "$7,077,560.00")

    def test_empty_and_reversed_ranges(self):
        for start, end in [("2024-01-01", "2024-01-01"), ("2024-12-31", "2024-01-01")]:
            cards, bar, line = self.render("Monitor", start, end)
            self.assertEqual(cards[2].children[1].children, "$0.00")
            self.assertTrue(bar.layout.annotations)
            self.assertTrue(line.layout.annotations)

    def test_product_quantity(self):
        cards, bar, line = self.render("Monitor", metric="Quantity")
        self.assertEqual(cards[1].children[1].children, "806")
        self.assertEqual(sum(bar.data[0].y), 806)
        self.assertEqual(sum(line.data[0].y), 806)

    def test_invalid_csv(self):
        samples = [
            "Date,Product\n2024-01-01,Mouse\n",
            "Date,Product,Quantity,Unit Price,Total Value\n",
            "Date,Product,Quantity,Unit Price,Total Value\ninvalid,Mouse,1,1,1\n",
            "Date,Product,Quantity,Unit Price,Total Value\n2024-01-01,Mouse,-1,1,-1\n",
        ]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sales.csv"
            for sample in samples:
                path.write_text(sample)
                with self.assertRaises(ValueError):
                    app.load_sales(path)
            with self.assertRaises(ValueError):
                app.load_sales(Path(directory) / "missing.csv")

    def test_import_from_another_directory(self):
        environment = dict(os.environ, PYTHONPATH=str(Path(app.__file__).parent))
        result = subprocess.run(
            [sys.executable, "-B", "-c", "import app"],
            cwd=tempfile.gettempdir(),
            env=environment,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_http_routes_and_callback(self):
        client = app.app.server.test_client()
        for route in (
            "/",
            "/_dash-layout",
            "/_dash-dependencies",
            "/assets/custom.css",
        ):
            with client.get(route) as response:
                self.assertEqual(response.status_code, 200)
        response = client.post(
            "/_dash-update-component",
            json={
                "output": next(iter(app.app.callback_map)),
                "outputs": [
                    {"id": "kpis-container", "property": "children"},
                    {"id": "bar-chart", "property": "figure"},
                    {"id": "line-chart", "property": "figure"},
                ],
                "inputs": [
                    {"id": "product-dropdown", "property": "value", "value": None},
                    {"id": "date-range", "property": "start_date", "value": None},
                    {"id": "date-range", "property": "end_date", "value": None},
                    {"id": "metric-radio", "property": "value", "value": "Total Value"},
                ],
                "state": [],
                "changedPropIds": ["product-dropdown.value"],
            },
        )
        self.assertEqual(response.status_code, 200)


if __name__ == "__main__":
    unittest.main()
