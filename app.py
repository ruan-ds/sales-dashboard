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

    # Create KPI cards as HTML div elements with formatted values
    kpis = [
        html.Div(f"Total Revenue: ${total_revenue:,.2f}", className="kpi-card"),
        html.Div(f"Total Quantity Sold: {total_quantity}", className="kpi-card"),
        html.Div(f"Average Ticket: ${average_ticket:,.2f}", className="kpi-card"),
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
    # Apply dark theme styling to bar chart
    fig_bar.update_layout(
        paper_bgcolor="#1e293b",  # Background color around the plot area
        plot_bgcolor="#1e293b",  # Background color of the plot area itself
        font={"color": "#e2e8f0"},  # Light gray color for all text elements
    )
    # Style the grid lines with subtle transparency
    fig_bar.update_xaxes(
        showgrid=True, gridcolor="rgba(255,255,255,0.05)"
    )  # X-axis grid lines
    fig_bar.update_yaxes(
        showgrid=True, gridcolor="rgba(255,255,255,0.05)"
    )  # Y-axis grid lines

    # Create line chart showing selected metric over time
    fig_line = px.line(
        df_time_filtered,
        x="Date",
        y=selected_metric,
        title=f"{selected_metric} Over Time",
    )
    # Apply dark theme styling to line chart
    fig_line.update_layout(
        paper_bgcolor="#1e293b",  # Background color around the plot area
        plot_bgcolor="#1e293b",  # Background color of the plot area itself
        font={"color": "#e2e8f0"},  # Light gray color for all text elements
    )
    # Style the grid lines with subtle transparency
    fig_line.update_xaxes(
        showgrid=True, gridcolor="rgba(255,255,255,0.05)"
    )  # X-axis grid lines
    fig_line.update_yaxes(
        showgrid=True, gridcolor="rgba(255,255,255,0.05)"
    )  # Y-axis grid lines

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


# Define the application layout structure
app.layout = html.Div(
    [
        # Main dashboard title
        html.H1("Sales Dashboard"),
        # Controls section container
        html.Div(
            [
                # Product selection dropdown
                html.Label(
                    "Select Product:", className="control-label"
                ),  # Label for product dropdown
                dcc.Dropdown(
                    id="product-dropdown",  # Unique ID for callback reference
                    options=[
                        {"label": "All Products", "value": "all"}
                    ]  # Default "All" option
                    + [
                        {"label": p, "value": p} for p in df["Product"].unique()
                    ],  # Dynamic options from data
                    value="all",  # Default selected value
                    className="dropdown",  # CSS class for styling
                ),
                # Date range selection
                html.Label(
                    "Select Date Range:", className="control-label"
                ),  # Label for date picker
                dcc.DatePickerRange(
                    id="date-range",  # Unique ID for callback reference
                    min_date_allowed=df["Date"]
                    .min()
                    .date(),  # Minimum selectable date from data
                    max_date_allowed=df["Date"]
                    .max()
                    .date(),  # Maximum selectable date from data
                    start_date=df["Date"].min().date(),  # Default start date
                    end_date=df["Date"].max().date(),  # Default end date
                    display_format="YYYY-MM-DD",  # Date display format
                    className="date-picker",  # CSS class for styling
                ),
                # Metric selection radio buttons
                html.Label(
                    "Select Metrics:", className="control-label"
                ),  # Label for radio buttons
                dcc.RadioItems(
                    id="metric-radio",  # Unique ID for callback reference
                    options=[  # Available metric options
                        {
                            "label": "Revenue ($)",
                            "value": "Total Value",
                        },  # Revenue option
                        {"label": "Quantity", "value": "Quantity"},  # Quantity option
                    ],
                    value="Total Value",  # Default selected metric
                    className="radio-group",  # CSS class for custom styling
                ),
            ],
            className="controls-container",
        ),  # Container CSS class
        # KPIs display container (populated by callback)
        html.Div(id="kpis-container", className="kpi-container"),
        # Charts section
        dcc.Graph(id="bar-chart", className="dash-graph"),  # Bar chart component
        dcc.Graph(id="line-chart", className="dash-graph"),  # Line chart component
    ]
)

# Enable development debugging only when explicitly requested
if __name__ == "__main__":
    app.run(debug=os.environ.get("DASH_DEBUG", "0") == "1")
