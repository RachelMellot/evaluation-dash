from dash import Dash, dcc, html
import dash

app = Dash(__name__, use_pages=True, suppress_callback_exceptions=True)
server = app.server

app.layout = html.Div(
    [
        html.Nav(
            [
                dcc.Link(
                    page["name"],
                    href=page["relative_path"],
                    style={"marginRight": "12px", "textDecoration": "none"},
                )
                for page in dash.page_registry.values()
            ],
            style={"maxWidth": "1030px", "margin": "10px auto 0 auto"},
        ),
        dash.page_container,
    ],
    style={"minHeight": "100vh", "padding": "10px 14px", "backgroundColor": "#f3f3f3"},
)

if __name__ == "__main__":
    app.run(debug=True)