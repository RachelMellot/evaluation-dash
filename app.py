from dash import Dash, dcc, html
import dash

app = Dash(__name__, use_pages=True, suppress_callback_exceptions=True)
server = app.server

NAV_ITEMS = [
    ("Affichage des données", "/"),
    ("Comparaison entre région", "/compare"),
    ("Aide en ligne", "/markdown"),
]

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
        "maxWidth": "1030px",
        "margin": "20px auto",
        "backgroundColor": "#e8e8e8",
        "border": "1px solid #4f4f4f",
        "boxShadow": "12px 12px 0 #8c8c8c",
        "padding": "14px",
    },
)

if __name__ == "__main__":
    app.run(debug=True)