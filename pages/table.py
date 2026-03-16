# page 1
from pathlib import Path

import dash
import pandas as pd
from dash import Input, Output, callback, dash_table, dcc, html

# enregistre la page pour multi-pages
dash.register_page(__name__, path="/", name="Table")

ALL_VALUE = "__all__"
# Colonnes a masquer
HIDDEN_COLUMNS = {"Unnamed: 0", "4046", "4225", "4770", "Small Bags", "Large Bags", "XLarge Bags"}
# Def ordre d'affichage 
TARGET_ORDER = ["Date", "AveragePrice", "Total Volume", "Total Bags", "type", "year", "region"]


def load_data() -> pd.DataFrame:
    """Charge et nettoie le CSV principal."""
    csv_path = Path(__file__).resolve().parents[1] / "datas" / "avocado.csv"
    df = pd.read_csv(csv_path)

    # Supprime les colonnes d'index
    unnamed_cols = [c for c in df.columns if c.lower().startswith("unnamed")]
    if unnamed_cols:
        df = df.drop(columns=unnamed_cols, errors="ignore")
    # Harmonisation de la date
    if "Date" in df.columns:
        date_series = pd.to_datetime(df["Date"], errors="coerce")
        df["Date"] = date_series.dt.strftime("%Y-%m-%dT%H:%M:%S").fillna(df["Date"].astype(str))

    return df

df_base = load_data()

# Seules les colonnes presentes dans le CSV et non masquees sont affichees.
available_columns = [c for c in TARGET_ORDER if c in df_base.columns and c not in HIDDEN_COLUMNS]
if not available_columns:
    available_columns = [c for c in df_base.columns if c not in HIDDEN_COLUMNS]

# Valeurs des filtres sans doublons
region_values = sorted(df_base["region"].dropna().unique().tolist()) if "region" in df_base.columns else []
type_values = sorted(df_base["type"].dropna().unique().tolist()) if "type" in df_base.columns else []

region_options = [{"label": r, "value": r} for r in region_values]
type_options = [{"label": "Tous", "value": ALL_VALUE}] + [{"label": t, "value": t} for t in type_values]

default_region = region_values[0] if region_values else None
default_type = ALL_VALUE

# On définit le layout de la page avec 
# - des dropdowns pour les filtres 
# - une table pour les données
layout = html.Div(
    [
        html.Div(
            [
                html.Div(
                    [
                        html.Label("Sélectionner une région:", style={"display": "block", "marginBottom": "8px"}),
                        dcc.Dropdown(
                            id="table-region-dropdown",
                            options=region_options,
                            value=default_region,
                            clearable=False,
                        ),
                    ],
                    style={"flex": "1", "minWidth": "280px"},
                ),
                html.Div(
                    [
                        html.Label("Sélectionner un type:", style={"display": "block", "marginBottom": "8px"}),
                        dcc.Dropdown(
                            id="table-type-dropdown",
                            options=type_options,
                            value=default_type,
                            clearable=False,
                        ),
                    ],
                    style={"flex": "1", "minWidth": "280px"},
                ),
            ],
            style={"display": "flex", "gap": "22px", "marginBottom": "16px", "flexWrap": "wrap"},
        ),
        # on définit la table Dash avec les données et les styles personnalisés
        dash_table.DataTable(
            id="table-avocado",
            columns=[{"name": c, "id": c} for c in available_columns],
            data=df_base[available_columns].to_dict("records"),
            page_size=8,
            sort_action="native",
            style_table={
                "overflowX": "auto",
                "borderRadius": "8px",
                "overflow": "hidden",
                "border": "1px solid #c2c7cc",
                "backgroundColor": "#f2f2f2",
            },
            style_header={
                "backgroundColor": "#167ee6",
                "color": "white",
                "fontWeight": "700",
                "fontSize": "20px",
                "border": "1px solid #167ee6",
                "textAlign": "left",
                "padding": "10px 12px",
            },
            style_cell={
                "backgroundColor": "#d7d7d7",
                "color": "#111111",
                "border": "1px solid #bfc4c9",
                "textAlign": "left",
                "padding": "10px 12px",
                "fontSize": "15px",
                "fontFamily": "Segoe UI, Arial, sans-serif",
            },
            style_data_conditional=[
                {"if": {"row_index": "odd"}, "backgroundColor": "#d0d0d0"},
                {"if": {"row_index": "even"}, "backgroundColor": "#d8d8d8"},
            ],
        ),
    ],
    # styles globaux de la page
    style={
        "width": "100%",
        "margin": "0",
        "padding": "12px",
        "backgroundColor": "#e8e8e8",
    },
)

# On définit un callback pour mettre à jour les données de la table en fonction des filtres sélectionnés
@callback(
    Output("table-avocado", "data"),
    Input("table-region-dropdown", "value"),
    Input("table-type-dropdown", "value"),
)
def update_table(selected_region: str, selected_type: str):
    df = df_base.copy()

    if selected_region and "region" in df.columns:
        df = df[df["region"] == selected_region]

    if selected_type and selected_type != ALL_VALUE and "type" in df.columns:
        df = df[df["type"] == selected_type]

    if df.empty:
        return []

    return df[available_columns].to_dict("records")
# la fonction de callback filtre les données en fonction des valeurs sélectionnées dans les dropdowns 
# et met à jour la table avec les données filtrées.