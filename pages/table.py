# page 1
# La page 1 va permettre d’afficher dans un tableau les données du jeu de données. 
# Cette page doit comporter des menus déroulants pour filtrer les données affichées dans le tableau en fonction de la région et du type d’avocat.

# Un menu déroulant pour sélectionner la région.
# Un menu déroulant pour sélectionner le type d’avocat.
# Un composant de tableau pour afficher les données.

#  Le premier menu déroulant doit proposer la liste des régions sans doublon.
#  Le second menu déroulant doit proposer la liste des types d’avocats sans doublon et proposer la
#possibilité de sélectionner les deux types d’avocats en même temps (Tous).
#   Le tableau ne doit pas afficher les colonnes suivantes :
# "Unnamed : 0"
# "4046"
# "4225"
# "4770"
# "Small Bags"
# "Large Bags"
# "XLarge Bags"

from pathlib import Path
import dash
import pandas as pd
from dash import Input, Output, callback, dash_table, dcc, html

dash.register_page(__name__, path="/", name="Page 1 - Tableau")

ALL_VALUE = "__all__"

def load_data() -> pd.DataFrame:
    csv_path = Path(__file__).resolve().parents[1] / "datas" / "avocado.csv"
    df = pd.read_csv(csv_path)
    unnamed_cols = [c for c in df.columns if c.lower().startswith("unnamed")]
    if unnamed_cols:
        df = df.drop(columns=unnamed_cols)

    return df

df_base = load_data()

region_values = sorted(df_base["region"].dropna().unique().tolist()) if "region" in df_base.columns else []
type_values = sorted(df_base["type"].dropna().unique().tolist()) if "type" in df_base.columns else []

region_options = [{"label": "Toutes les regions", "value": ALL_VALUE}] + [
    {"label": r, "value": r} for r in region_values
]
type_options = [{"label": "Tous les types", "value": ALL_VALUE}] + [
    {"label": t, "value": t} for t in type_values
]

layout = html.Div(
    [
        html.H2("Page 1 - Tableau des avocats"),
        html.Div(
            [
                html.Div(
                    [
                        html.Label("Region"),
                        dcc.Dropdown(
                            id="table-region-dropdown",
                            options=region_options,
                            value=ALL_VALUE,
                            clearable=False,
                        ),
                    ],
                    style={"minWidth": "280px", "flex": "1"},
                ),
                html.Div(
                    [
                        html.Label("Type d'avocat"),
                        dcc.Dropdown(
                            id="table-type-dropdown",
                            options=type_options,
                            value=ALL_VALUE,
                            clearable=False,
                        ),
                    ],
                    style={"minWidth": "280px", "flex": "1"},
                ),
            ],
            style={"display": "flex", "gap": "12px", "flexWrap": "wrap", "marginBottom": "12px"},
        ),
        html.Div(id="table-count-message", style={"marginBottom": "8px", "fontWeight": "600"}),
        dash_table.DataTable(
            id="table-avocado",
            columns=[{"name": c, "id": c} for c in df_base.columns],
            data=df_base.head(200).to_dict("records"),
            page_size=15,
            sort_action="native",
            filter_action="none",
            style_table={"overflowX": "auto"},
            style_cell={"padding": "8px", "textAlign": "left", "fontSize": 13},
            style_header={"fontWeight": "bold"},
        ),
    ],
    style={"padding": "8px"},
)

@callback(
    Output("table-avocado", "data"),
    Output("table-count-message", "children"),
    Input("table-region-dropdown", "value"),
    Input("table-type-dropdown", "value"),
)
def update_table(selected_region: str, selected_type: str):
    df = df_base.copy()

    if selected_region and selected_region != ALL_VALUE and "region" in df.columns:
        df = df[df["region"] == selected_region]

    if selected_type and selected_type != ALL_VALUE and "type" in df.columns:
        df = df[df["type"] == selected_type]

    if df.empty:
        return [], "Aucune ligne pour ce filtre."

    # Limite d'affichage pour garder une app fluide le jour J.
    df_show = df.head(200)
    return df_show.to_dict("records"), f"{len(df)} ligne(s) trouvee(s) - {len(df_show)} affichee(s)."


