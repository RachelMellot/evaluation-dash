from dash import Dash, dcc, html
import dash

app = Dash(__name__, use_pages=True, suppress_callback_exceptions=True)
server = app.server

app.layout = html.Div(
    [
        html.H1("Evaluation Dash - Tableau de bord"),
        html.Nav(
            [
                dcc.Link(
                    page["name"],
                    href=page["relative_path"],
                    style={"marginRight": "12px"},
                )
                for page in dash.page_registry.values()
            ]
        ),
        html.Hr(),
        dash.page_container,
    ],
    style={"maxWidth": "1100px", "margin": "0 auto", "padding": "16px"},
)

if __name__ == "__main__":
    app.run(debug=True)