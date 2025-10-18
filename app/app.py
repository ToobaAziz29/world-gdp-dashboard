from dash import Dash, html, dcc
from dash.dependencies import Input, Output
import plotly.express as px
import pandas as pd
import sys, os

# ✅ Import your data loader
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from scripts.load_data import load_data

# ----------------- Load Data -----------------
df = load_data()

# ----------------- Initialize App -----------------
app = Dash(__name__, suppress_callback_exceptions=True)  # ✅ Fixes ID not found warning
app.title = "🌍 World GDP Insights Dashboard"

# ----------------- Layout -----------------
app.layout = html.Div(
    style={
        "fontFamily": "Arial, sans-serif",
        "background": "linear-gradient(to bottom right, #0f172a, #1e293b)",
        "color": "white",
        "padding": "20px",
        "minHeight": "100vh",
    },
    children=[
        html.H1(
            "🌎 World GDP Dashboard",
            style={
                "textAlign": "center",
                "color": "#f8fafc",
                "fontSize": "40px",
                "marginBottom": "10px",
            },
        ),
        html.P(
            "📊 Explore and compare GDP trends across regions and countries.",
            style={"textAlign": "center", "color": "#cbd5e1", "fontSize": "18px"},
        ),

        html.Br(),

        # --- Tabs Section ---
        dcc.Tabs(
            id="tabs",
            value="overview-tab",
            style={
                "fontWeight": "bold",
                "fontSize": "18px",
                "backgroundColor": "#1e293b",
                "color": "white",
            },
            children=[
                dcc.Tab(label="📈 Overview", value="overview-tab", style={"backgroundColor": "#1e293b", "color": "white"}),
                dcc.Tab(label="🌍 Regional Summary", value="summary-tab", style={"backgroundColor": "#1e293b", "color": "white"}),
            ],
        ),

        html.Div(id="tab-content"),  # content changes by tab
    ],
)

# ----------------- Tabs Content Callback -----------------
@app.callback(Output("tab-content", "children"), Input("tabs", "value"))
def render_tab(tab):
    if tab == "overview-tab":
        return html.Div([
            # --- Dropdown Section ---
            html.Div(
                style={
                    "backgroundColor": "#1e293b",
                    "padding": "20px",
                    "borderRadius": "15px",
                    "boxShadow": "0 4px 12px rgba(255,255,255,0.08)",
                    "width": "70%",
                    "margin": "auto",
                },
                children=[
                    html.Label("🌍 Select Region:", style={"fontWeight": "bold", "color": "#f8fafc"}),
                    dcc.Dropdown(
                        id="region-dropdown",
                        options=[{"label": r, "value": r} for r in sorted(df["Region_Name"].unique())],
                        value=sorted(df["Region_Name"].unique())[0],
                        clearable=False,
                        style={"color": "black"}
                    ),
                    html.Br(),
                    html.Label("🏳️‍🌈 Select Countries:", style={"fontWeight": "bold", "color": "#f8fafc"}),
                    dcc.Dropdown(
                        id="country-dropdown",
                        multi=True,
                        clearable=False,
                        placeholder="Select one or more countries...",
                        style={"color": "black"}
                    ),
                ],
            ),

            html.Br(),

            html.Div(id="summary-cards", style={
                "display": "flex", "justifyContent": "center", "gap": "20px", "flexWrap": "wrap"
            }),

            html.Br(),

            html.Div(
                dcc.Graph(id="region-graph"),
                style={
                    "backgroundColor": "#1e293b",
                    "borderRadius": "15px",
                    "padding": "10px",
                    "boxShadow": "0 4px 12px rgba(255,255,255,0.1)",
                    "width": "90%",
                    "margin": "auto",
                },
            ),
        ])

    elif tab == "summary-tab":
        avg_gdp = df.groupby("Region_Name")["Total_Gdp_Million"].mean().reset_index()
        fig = px.bar(
            avg_gdp,
            x="Region_Name",
            y="Total_Gdp_Million",
            title="🌍 Average GDP by Region",
            color="Region_Name",
            text_auto=".2s",
            template="plotly_dark"
        )
        fig.update_layout(title_x=0.5)

        return html.Div(
            dcc.Graph(figure=fig),
            style={
                "backgroundColor": "#1e293b",
                "borderRadius": "15px",
                "padding": "20px",
                "boxShadow": "0 4px 12px rgba(255,255,255,0.1)",
                "width": "90%",
                "margin": "auto",
            },
        )


# ----------------- Dropdown + Graph Callbacks -----------------
@app.callback(
    Output("country-dropdown", "options"),
    Output("country-dropdown", "value"),
    Input("region-dropdown", "value")
)
def update_country_dropdown(selected_region):
    countries = sorted(df[df["Region_Name"] == selected_region]["Country_Name"].unique())
    options = [{"label": c, "value": c} for c in countries]
    return options, [countries[0]]


@app.callback(
    Output("region-graph", "figure"),
    Output("summary-cards", "children"),
    Input("region-dropdown", "value"),
    Input("country-dropdown", "value")
)
def update_graph(selected_region, selected_countries):
    if isinstance(selected_countries, str):
        selected_countries = [selected_countries]

    filtered_df = df[(df["Region_Name"] == selected_region) &
                     (df["Country_Name"].isin(selected_countries))]

    fig = px.line(
        filtered_df,
        x="Year",
        y="Total_Gdp_Million",
        color="Country_Name",
        title=f"GDP Trends in {selected_region}",
        markers=True,
        template="plotly_dark"
    )

    fig.update_layout(
        title_x=0.5,
        xaxis_title="Year",
        yaxis_title="Total GDP (in Millions)",
        hovermode="x unified",
        font=dict(family="Arial", size=14),
    )

    latest_year = filtered_df["Year"].max()
    latest_data = filtered_df[filtered_df["Year"] == latest_year]

    cards = []
    for _, row in latest_data.iterrows():
        cards.append(
            html.Div(
                style={
                    "backgroundColor": "#334155",
                    "borderRadius": "10px",
                    "padding": "15px 20px",
                    "textAlign": "center",
                    "width": "200px",
                    "boxShadow": "0 2px 6px rgba(255,255,255,0.1)",
                },
                children=[
                    html.H4(row["Country_Name"], style={"color": "#f8fafc"}),
                    html.P(f"Year: {int(row['Year'])}", style={"color": "#cbd5e1"}),
                    html.H3(f"{row['Total_Gdp_Million']:,} M", style={"color": "#10b981"}),
                ],
            )
        )

    return fig, cards


# ----------------- Run Server -----------------
if __name__ == "__main__":
    app.run(debug=True)
