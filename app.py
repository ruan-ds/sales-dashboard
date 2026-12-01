import os
from pathlib import Path

import dash
import pandas as pd
import plotly.express as px
from dash import Input, Output, dcc, html


def load_sales(path):
    """Load and validate the sales data before building the dashboard."""
    try:
        data = pd.read_csv(path)
    except (OSError, ValueError) as exc:
        raise ValueError(f"Could not read sales CSV: {path}") from exc
    required = {"Date", "Product", "Quantity", "Unit Price", "Total Value"}
    missing = required - set(data.columns)
    if missing:
        raise ValueError(f"Missing CSV columns: {', '.join(sorted(missing))}")
    if data.empty or data[list(required)].isna().any().any():
        raise ValueError("Sales CSV must contain rows with no missing required values.")
    try:
        data["Date"] = pd.to_datetime(data["Date"], errors="raise")
        for column in ("Quantity", "Unit Price", "Total Value"):
            data[column] = pd.to_numeric(data[column], errors="raise")
    except (ValueError, TypeError) as exc:
        raise ValueError("Sales CSV contains invalid dates or numeric values.") from exc
    numeric = data[["Quantity", "Unit Price", "Total Value"]]
    if (numeric < 0).any().any() or numeric.isin(
        [float("inf"), float("-inf")]
    ).any().any():
        raise ValueError("Sales values must be finite and non-negative.")
    if (
        data["Date"].isna().any()
        or data["Product"].astype(str).str.strip().eq("").any()
    ):
        raise ValueError("Sales dates and product names must not be empty.")
    return data


df = load_sales(Path(__file__).resolve().parent / "sales.csv")

# Initialize the Dash application
app = dash.Dash(__name__)


# Define callback function that updates dashboard components based on user inputs
@app.callback(
    # Output components that will be updated
    [
        Output("kpis-container", "children"),  # KPI cards container
        Output("bar-chart", "figure"),  # Bar chart figure
        Output("line-chart", "figure"),
    ],  # Line chart figure
    # Input components that trigger the callback
    [
        Input("product-dropdown", "value"),  # Selected product from dropdown
        Input("date-range", "start_date"),  # Start date from date picker
        Input("date-range", "end_date"),  # End date from date picker
        Input("metric-radio", "value"),
    ],  # Selected metric from radio buttons
)
def update_dashboard(selected_product, start_date, end_date, selected_metric):
    # Create date filter mask using boolean indexing
    start = pd.to_datetime(start_date, errors="coerce")
    end = pd.to_datetime(end_date, errors="coerce")
    start = df["Date"].min() if pd.isna(start) else start
    end = df["Date"].max() if pd.isna(end) else end
    mask = (df["Date"] >= start) & (df["Date"] <= end)
    if selected_metric not in ("Total Value", "Quantity"):
        selected_metric = "Total Value"
    # Apply date filter to dataframe and create a copy
    filtered_df = df.loc[mask].copy()

    # Apply product filter if specific product is selected (not 'all')
    if selected_product not in (None, "all", ""):
        filtered_df = filtered_df[filtered_df["Product"] == selected_product]

    # Calculate KPI metrics from filtered data
    total_revenue = filtered_df["Total Value"].sum()  # Sum of all sales values
    total_quantity = filtered_df["Quantity"].sum()  # Sum of all quantities sold
    average_ticket = (
        filtered_df["Total Value"].mean() if not filtered_df.empty else 0
    )  # Average transaction value

    # Separate labels from values to keep metrics easy to scan.
    kpis = [
        html.Div(
            [
                html.Span(label, className="kpi-label"),
                html.Strong(value, className="kpi-value"),
                html.Span(description, className="kpi-description"),
            ],
            className="kpi-card",
        )
        for label, value, description in [
            ("Total Revenue", f"${total_revenue:,.2f}", "Sales in the selected period"),
            (
                "Total Quantity Sold",
                f"{total_quantity:,}",
                "Units in the selected period",
            ),
            (
                "Average Ticket",
                f"${average_ticket:,.2f}",
                "Average sales value per row",
            ),
        ]
    ]

    # Group filtered data by date and sum the selected metric for time series
    df_time_filtered = filtered_df.groupby("Date", as_index=False)[
        selected_metric
    ].sum()

    # Create bar chart showing selected metric by product
    df_product = filtered_df.groupby("Product", as_index=False)[selected_metric].sum()
    fig_bar = px.bar(
        df_product,
        x="Product",
        y=selected_metric,
        title=f"{selected_metric} per Product",
    )
    # Create line chart showing selected metric over time
    fig_line = px.line(
        df_time_filtered,
        x="Date",
        y=selected_metric,
        title=f"{selected_metric} Over Time",
    )
    metric_label = "Revenue ($)" if selected_metric == "Total Value" else "Quantity"
    fig_bar.update_traces(
        marker_color="#528fff",
        marker_line_width=0,
        hovertemplate="%{x}<br>%{y:,.2f}<extra></extra>",
    )
    fig_line.update_traces(
        line={"color": "#66b5ff", "width": 2.5},
        hovertemplate="%{x|%b %d, %Y}<br>%{y:,.2f}<extra></extra>",
    )
    for figure, title in [
        (fig_bar, f"{metric_label} by product"),
        (fig_line, f"{metric_label} over time"),
    ]:
        figure.update_layout(
            title={
                "text": title,
                "x": 0.04,
                "y": 0.94,
                "font": {"size": 18, "color": "#edf3ff"},
            },
            paper_bgcolor="#1e293b",
            plot_bgcolor="#1e293b",
            font={"family": "Segoe UI, sans-serif", "color": "#aebed3", "size": 13},
            margin={"l": 64, "r": 28, "t": 78, "b": 58},
            height=380,
            bargap=0.38,
            hoverlabel={"bgcolor": "#142238", "font_color": "#edf3ff"},
        )
        figure.update_xaxes(
            title=None,
            showgrid=False,
            zeroline=False,
            automargin=True,
            tickfont={"size": 12},
        )
        figure.update_yaxes(
            title=None,
            gridcolor="rgba(174,190,211,0.09)",
            zeroline=False,
            automargin=True,
        )
    fig_line.update_layout(hovermode="x unified")

    if filtered_df.empty:
        for figure in (fig_bar, fig_line):
            figure.add_annotation(
                text="No sales match the selected filters.",
                x=0.5,
                y=0.5,
                xref="paper",
                yref="paper",
                showarrow=False,
            )

    # Return updated components: KPIs, bar chart, and line chart
    return kpis, fig_bar, fig_line


# Keep the original dark blue identity with a compact, responsive layout.
app.title = "Sales Dashboard"
app.layout = html.Main(
    [
        html.Header(
            [
                html.Div(
                    [
                        html.P("SALES ANALYTICS", className="eyebrow"),
                        html.H1("Sales Dashboard"),
                        html.P(
                            "Explore your sales. Understand your performance.",
                            className="subtitle",
                        ),
                    ]
                ),
                html.Div(
                    [
                        html.Span("DATA COVERAGE", className="coverage-label"),
                        html.Span(
                            f"{df['Date'].min():%b %d, %Y} - {df['Date'].max():%b %d, %Y}",
                            className="coverage-value",
                        ),
                    ],
                    className="data-coverage",
                ),
            ],
            className="dashboard-header",
        ),
        html.Section(
            [
                html.Div(
                    [
                        html.Label(
                            "Product",
                            htmlFor="product-dropdown",
                            className="control-label",
                        ),
                        dcc.Dropdown(
                            id="product-dropdown",
                            options=[{"label": "All Products", "value": "all"}]
                            + [
                                {"label": p, "value": p}
                                for p in sorted(df["Product"].unique())
                            ],
                            value="all",
                            className="dropdown",
                        ),
                    ],
                    className="filter-field",
                ),
                html.Div(
                    [
                        html.Label(
                            "Date range",
                            htmlFor="start-date",
                            className="control-label",
                        ),
                        dcc.DatePickerRange(
                            id="date-range",
                            start_date_id="start-date",
                            end_date_id="end-date",
                            min_date_allowed=df["Date"].min().date(),
                            max_date_allowed=df["Date"].max().date(),
                            start_date=df["Date"].min().date(),
                            end_date=df["Date"].max().date(),
                            display_format="MMM D, YYYY",
                            minimum_nights=0,
                            number_of_months_shown=1,
                            className="date-picker",
                        ),
                    ],
                    className="filter-field date-field",
                ),
                html.Fieldset(
                    [
                        html.Legend("Chart metric", className="control-label"),
                        dcc.RadioItems(
                            id="metric-radio",
                            options=[
                                {"label": "Revenue ($)", "value": "Total Value"},
                                {"label": "Quantity", "value": "Quantity"},
                            ],
                            value="Total Value",
                            className="radio-group",
                        ),
                    ],
                    className="filter-field metric-field",
                ),
            ],
            className="controls-container",
            **{"aria-label": "Sales filters"},
        ),
        html.Section(
            id="kpis-container",
            className="kpi-container",
            **{"aria-label": "Sales summary", "aria-live": "polite"},
        ),
        html.Section(
            [
                dcc.Graph(
                    id="bar-chart",
                    className="dash-graph",
                    config={"displaylogo": False, "responsive": True},
                ),
                dcc.Graph(
                    id="line-chart",
                    className="dash-graph",
                    config={"displaylogo": False, "responsive": True},
                ),
            ],
            className="charts-container",
            **{"aria-label": "Sales charts"},
        ),
    ],
    className="dashboard-shell",
)

# Enable development debugging only when explicitly requested
if __name__ == "__main__":
    app.run(debug=os.environ.get("DASH_DEBUG", "0") == "1")
