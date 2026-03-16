from dash import Dash, dcc, html
import dash

# Active le mode multi-pages Dash
app = Dash(__name__, use_pages=True, suppress_callback_exceptions=True)
server = app.server

# Liens de navigation affiches dans le bandeau en haut
NAV_ITEMS = [
    ("Affichage des données", "/"),
    ("Comparaison entre région", "/compare"),
    ("Aide en ligne", "/markdown"),
]

# Layout global de l'application:
# - un header commun a toutes les pages
# - puis le conteneur des pages Dash
app.layout = html.Div(
    [
        html.Div(
            [
                html.Div(
                    "Application des M2 MECEN",
                    style={
                        "color": "white",
                        "fontWeight": "700",
                        "fontSize": "22px",
                    },
                ),
                html.Div(
                    [
                        dcc.Link(
                            label,
                            href=href,
                            style={
                                "color": "white",
                                "textDecoration": "none",
                                "marginLeft": "24px",
                                "fontSize": "15px",
                                "opacity": 0.95,
                            },
                        )
                        for label, href in NAV_ITEMS
                    ],
                    style={"display": "flex", "alignItems": "center"},
                ),
            ],
            style={
                "display": "flex",
                "justifyContent": "space-between",
                "alignItems": "center",
                "backgroundColor": "#1f6fe5",
                "padding": "12px 14px",
            },
        ),
        dash.page_container,
    ],
    style={
        "width": "100%",
        "minHeight": "100vh",
        "margin": "0",
        "backgroundColor": "#e8e8e8",
        "padding": "0",
    },
)

if __name__ == "__main__":
    app.run(debug=True)