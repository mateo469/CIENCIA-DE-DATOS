import dash
from dash import dcc, html, Input, Output
import plotly.express as px
import pandas as pd

# Dataset de ejemplo
df = px.data.gapminder()

# Inicializar app
app = dash.Dash(__name__)

app.layout = html.Div(style={"fontFamily": "Arial", "padding": "20px"}, children=[
    html.H1("🌍 Dashboard Mundial", style={"textAlign": "center"}),

    # Filtros
    html.Div([
        html.Label("Selecciona continente:"),
        dcc.Dropdown(
            id="continent-dropdown",
            options=[{"label": c, "value": c} for c in df["continent"].unique()],
            value="Asia",
            clearable=False
        ),
        html.Label("Selecciona año:"),
        dcc.Slider(
            id="year-slider",
            min=df["year"].min(),
            max=df["year"].max(),
            step=5,
            value=2007,
            marks={str(y): str(y) for y in df["year"].unique()},
        )
    ], style={"marginBottom": "30px"}),

    # KPIs
    html.Div([
        html.Div(id="kpi1", style={"width": "30%", "display": "inline-block", "textAlign": "center"}),
        html.Div(id="kpi2", style={"width": "30%", "display": "inline-block", "textAlign": "center"}),
        html.Div(id="kpi3", style={"width": "30%", "display": "inline-block", "textAlign": "center"})
    ], style={"marginBottom": "40px"}),

    # Gráficas
    dcc.Graph(id="scatter-plot"),
    dcc.Graph(id="bar-plot")
])

# Callbacks
@app.callback(
    [Output("scatter-plot", "figure"),
     Output("bar-plot", "figure"),
     Output("kpi1", "children"),
     Output("kpi2", "children"),
     Output("kpi3", "children")],
    [Input("continent-dropdown", "value"),
     Input("year-slider", "value")]
)
def update_dashboard(continent, year):
    dff = df[(df["continent"] == continent) & (df["year"] == year)]

    # Gráfico de dispersión
    scatter = px.scatter(
        dff, x="gdpPercap", y="lifeExp",
        size="pop", color="country", hover_name="country",
        log_x=True, size_max=60,
        title=f"Relación PIB per cápita vs Esperanza de vida ({continent}, {year})"
    )

    # Gráfico de barras
    bar = px.bar(
        dff, x="country", y="pop", color="country",
        title=f"Población por país ({continent}, {year})"
    )

    # KPIs
    avg_life = round(dff["lifeExp"].mean(), 1)
    avg_gdp = round(dff["gdpPercap"].mean(), 1)
    total_pop = f"{dff['pop'].sum():,}"

    kpi1 = html.Div([
        html.H3("🧬 Vida promedio"),
        html.H2(f"{avg_life} años")
    ], style={"background": "#e3f2fd", "padding": "15px", "borderRadius": "10px"})

    kpi2 = html.Div([
        html.H3("💰 PIB per cápita"),
        html.H2(f"${avg_gdp}")
    ], style={"background": "#e8f5e9", "padding": "15px", "borderRadius": "10px"})

    kpi3 = html.Div([
        html.H3("👥 Población total"),
        html.H2(total_pop)
    ], style={"background": "#fff3e0", "padding": "15px", "borderRadius": "10px"})

    return scatter, bar, kpi1, kpi2, kpi3


if __name__ == "__main__":
    app.run(debug=True)
