# Sales Dashboard

An interactive sales dashboard built with Python, Dash, pandas, and Plotly Express.
Explore a CSV dataset using product and date filters, summary metrics, and charts
that update together.

## Preview

![Sales overview](assets/dashboard_preview.png)

![Sales over time](assets/dashboard_time_preview.png)

The screenshots show the original layout. The current interface retains the dark
blue theme with refined spacing, typography, and responsive controls.

## Features

- Product filter populated from the dataset.
- Date range filter.
- Revenue and quantity metrics for both charts.
- Summary cards for total revenue, units sold, and average sales value per row.
- Product columns with one stacked segment per CSV row: hover over a segment to
  inspect its product and value for the selected metric.
- A time series that sums the selected metric by date.
- A responsive dark theme shared by the interface and charts.

## Technical overview

The project demonstrates pandas filtering and grouping, reactive Dash callbacks,
Plotly Express charts, and custom CSS. The application remains in a single Python
module to keep its structure simple.

## Requirements

Validated with Python 3.12.14 and the versions pinned in `requirements`:

- pandas 2.3.2
- Plotly 6.3.0
- Dash 3.2.0

Direct dependencies are pinned; transitive dependencies are resolved at installation.

## Installation and usage

Install Python 3.12, clone the repository, and create a virtual environment:

```sh
git clone https://github.com/ruan-ds/sales-dashboard.git
cd sales-dashboard
python -m venv .venv
```

Activate it in PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Or on Linux/macOS:

```sh
source .venv/bin/activate
```

Install dependencies and start the application:

```sh
python -m pip install -r requirements
python app.py
```

Open [the local dashboard](http://127.0.0.1:8050/). This server is intended for local
development. Debug mode is off by default. To enable it in PowerShell:

```powershell
$env:DASH_DEBUG="1"
python app.py
```

On Linux/macOS:

```sh
DASH_DEBUG=1 python app.py
```

## Dataset and metrics

`sales.csv` lives next to `app.py`. Required columns are:

| Column | Description |
| --- | --- |
| `Date` | Sales date, using `YYYY-MM-DD`. |
| `Product` | Non-empty product name. |
| `Quantity` | Number of units sold. |
| `Unit Price` | Price per unit. |
| `Total Value` | Sales value for that row. |

The file must contain at least one row, with no missing required values. Numeric
values must be finite and non-negative. The application validates the file at
startup; restart it after editing the data.

Total revenue is the sum of `Total Value`; total quantity is the sum of `Quantity`.
The **Average Sale Value** card is the mean of `Total Value` per row. It does not
represent an average per distinct order because the dataset has no order identifier.
The `$` symbol is a display convention; the dataset does not specify a currency.
Repeated rows are preserved because there are no sale identifiers to distinguish
duplicates from legitimate repeated transactions.

Clearing the product filter selects all products. Missing dates use the dataset
boundaries. Empty or reversed date ranges display zero values and an explanatory
message. Product column segments preserve the input row order and the original
hover information; the time series is aggregated by date.

## Project structure

```text
app.py              Dash application, data loading, and callbacks
sales.csv           Input dataset
requirements        Pinned direct dependencies
assets/             Stylesheet and preview images
tests/              Regression tests
docs/adr/           Architecture decision records
```

## Verification

With the virtual environment activated:

```sh
python -m unittest discover -s tests -v
```

The tests cover filters, totals, original column segments and hover information,
invalid CSV files, importing from another directory, and HTTP routes and callbacks.
They complement visual review in the browser.

## Architecture decisions

- [ADR-008: Commit conventions](docs/adr/ADR-008-commit-conventions.md)
- [ADR-010: Writing rules for project ADRs](docs/adr/ADR-010-adr-writing-rules.md)

- [ADR-011: Noncommercial licensing and contribution permissions](docs/adr/ADR-011-noncommercial-licensing-and-contributions.md)

## License and attribution

This project uses the custom [Sales Dashboard Noncommercial License 1.0](LICENSE).
Personal, educational, experimental, and other noncommercial use, modification,
and free redistribution are permitted under its conditions. Commercial use,
including internal business operations, requires prior express written permission.
See [commercial licensing](COMMERCIAL-LICENSING.md) for requests.

Modified and redistributed projects must explicitly credit **sales-dashboard** and
**ruan-ds**, link to https://github.com/ruan-ds/sales-dashboard in their README or
equivalent accessible documentation, preserve the license and applicable notices,
and identify modifications. Attribution does not authorize commercial use.

This is source-available software under a noncommercial license, not an OSI-approved
open-source project. Third-party components and input data have their own rights;
the license does not establish the provenance of the CSV dataset.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) and explicitly accept [CLA.md](CLA.md)
before a contribution is merged. Contributors keep ownership of their contributions
and grant the permissions needed for incorporation and alternative licensing,
including commercial use. Contributions do not create a partnership, equity
interest, or automatic entitlement to payment.
