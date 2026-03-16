# page 2

from pathlib import Path

import dash
import pandas as pd
import plotly.express as px
from dash import Input, Output, callback, dcc, html

dash.register_page(__name__, path="/compare", name="Compare")


def load_data() -> pd.DataFrame:
    """Charge et nettoie le CSV principal pour la page de comparaison."""
    csv_path = Path(__file__).resolve().parents[1] / "datas" / "avocado.csv"
    df = pd.read_csv(csv_path)

    unnamed_cols = [c for c in df.columns if c.lower().startswith("unnamed")]
    if unnamed_cols:
        df = df.drop(columns=unnamed_cols, errors="ignore")
    
    # On vérifie que les colonnes nécessaires sont présentes et on nettoie les données
    required = {"Date", "AveragePrice", "region"}
    missing = required - set(df.columns)
    if missing:
        return pd.DataFrame(columns=["Date", "AveragePrice", "region"])

    # Harmonisation de la date et conversion des types
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["AveragePrice"] = pd.to_numeric(df["AveragePrice"], errors="coerce")
    df = df.dropna(subset=["Date", "AveragePrice", "region"]).copy()
    return df


df_base = load_data()
region_values = sorted(df_base["region"].dropna().unique().tolist()) if not df_base.empty else [] 
# on récupère les régions disponibles pour les dropdowns de sélection

# ici on définit des valeurs par défaut pour les dropdowns de sélection des régions
default_region_1 = region_values[0] if len(region_values) >= 1 else None
default_region_2 = region_values[1] if len(region_values) >= 2 else default_region_1

# On crée une fonction qui construit le graphique 
def build_region_figure(df: pd.DataFrame, region_name: str):
    """Construit une figure Plotly pour une région donnée."""
    if df.empty or not region_name:
        fig = px.line(title="Aucune donnée")
        fig.update_layout(
            template="plotly_white",
            margin=dict(l=20, r=20, t=50, b=30),
            xaxis_title="Date",
            yaxis_title="Prix moyen ($)",
        )
        return fig

    dfr = df[df["region"] == region_name].sort_values("Date")

    # si on n'a pas de données pour la région sélectionnée, on affiche un graphique vide avec un message
    if dfr.empty:
        fig = px.line(title=f"Aucune donnée pour {region_name}")
        fig.update_layout(
            template="plotly_white",
            margin=dict(l=20, r=20, t=50, b=30),
            xaxis_title="Date",
            yaxis_title="Prix moyen ($)",
        )
        return fig

    # on construit le graphique avec les données filtrées pour la région sélectionnée
    fig = px.line(
        dfr,
        x="Date",
        y="AveragePrice",
        title=f"Prix moyen dans le temps - {region_name}",
    )
    fig.update_traces(line=dict(color="#6178ff", width=2), mode="lines")
    # on personnalise le layout 
    fig.update_layout(
        template="plotly_white",
        margin=dict(l=20, r=20, t=50, b=30),
        xaxis_title="Date",
        yaxis_title="Prix moyen ($)",
        title_font_size=12,
    )
    # on personnalise les axes pour une meilleure lisibilité des dates
    fig.update_xaxes(
        tickformat="%b %Y",
        dtick="M6",
        ticklabelmode="period",
        hoverformat="%b %Y",
    )
    return fig

# Ici on définit le layout de la page de comparaison avec 
# - des dropdowns pour sélectionner les régions à comparer 
# - des graphiques pour afficher les prix moyens dans le temps pour chaque région. 
layout = html.Div(
    [
        html.Div(
            "Prix moyen dans le temps",
            style={
                "backgroundColor": "#1f6be5",
                "color": "white",
                "padding": "8px 12px",
                "borderRadius": "2px",
                "fontSize": "22px",
                "marginBottom": "12px",
            },
        ),
        html.Div(
            [
                html.Div(
                    [
                        html.Span(
                            "Région 1:",
                            style={
                                "display": "inline-block",
                                "backgroundColor": "#17b7e5",
                                "color": "white",
                                "padding": "2px 8px",
                                "borderRadius": "10px",
                                "fontWeight": "600",
                                "fontSize": "12px",
                                "marginBottom": "6px",
                            },
                        ),
                        dcc.Dropdown(
                            id="compare-region-1",
                            options=[{"label": r, "value": r} for r in region_values],
                            value=default_region_1,
                            clearable=False,
                        ),
                    ],
                    style={"flex": "1", "minWidth": "280px"},
                ),
                html.Div(
                    [
                        html.Span(
                            "Région 2:",
                            style={
                                "display": "inline-block",
                                "backgroundColor": "#17b7e5",
                                "color": "white",
                                "padding": "2px 8px",
                                "borderRadius": "10px",
                                "fontWeight": "600",
                                "fontSize": "12px",
                                "marginBottom": "6px",
                            },
                        ),
                        dcc.Dropdown(
                            id="compare-region-2",
                            options=[{"label": r, "value": r} for r in region_values],
                            value=default_region_2,
                            clearable=False,
                        ),
                    ],
                    style={"flex": "1", "minWidth": "280px"},
                ),
            ],
            style={"display": "flex", "gap": "18px", "marginBottom": "14px", "flexWrap": "wrap"},
        ),
        html.Div(
            [
                dcc.Graph(id="compare-fig-1", style={"flex": "1", "minWidth": "320px", "height": "420px"}),
                dcc.Graph(id="compare-fig-2", style={"flex": "1", "minWidth": "320px", "height": "420px"}),
            ],
            style={"display": "flex", "gap": "14px", "flexWrap": "wrap"},
        ),
    ],
    style={
        "width": "100%",
        "margin": "0",
        "padding": "12px",
        "backgroundColor": "#e8e8e8",
    },
)

# On définit les callbacks pour mettre à jour les graphiques en fonction des régions sélectionnées dans les dropdowns
@callback(
    Output("compare-fig-1", "figure"),
    Output("compare-fig-2", "figure"),
    Input("compare-region-1", "value"),
    Input("compare-region-2", "value"),
)
def update_compare_charts(region_1: str, region_2: str):
    fig_1 = build_region_figure(df_base, region_1)
    fig_2 = build_region_figure(df_base, region_2)
    return fig_1, fig_2
# la fonction des callbacks utilise la fonction de construction de graphique 
# pour générer les figures à afficher dans les graphiques de la page en fonction des régions sélectionnées.