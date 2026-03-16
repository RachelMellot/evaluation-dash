# page 3

# La page 3 doit permettre de manipuler les 3 fichiers Markdown fournis (expli1.md, expli2.md et expli3.md) et
# d’afficher leur contenu dans un composant "accordion". Cette page portera le nom "markdown.py".

# Vous devez placer les éléments suivants dans votre layout pour la page 3 :
# Un titre
# Un composant "accordion" avec trois sections, chacune correspondant à un fichier Markdown
# (expli1.md, expli2.md et expli3.md).

# Chaque section de l’accordion doit afficher le contenu du fichier Markdown correspondant lorsqu’elle
# est ouverte.

from pathlib import Path

import dash
from dash import dcc, html

dash.register_page(__name__, path="/markdown", name="Markdown")


def read_md(filename: str) -> str:
    md_path = Path(__file__).resolve().parents[1] / "sujet" / filename
    if not md_path.exists():
        return f"# Fichier introuvable\n\n`{md_path}`"
    return md_path.read_text(encoding="utf-8")


content_accueil = read_md("expli1.md")
content_layout = read_md("expli2.md")
content_callback = read_md("expli3.md")


def accordion_section(title: str, markdown_text: str, is_open: bool = False):
    return html.Details(
        [
            html.Summary(
                title,
                style={
                    "padding": "14px 18px",
                    "cursor": "pointer",
                    "fontSize": "28px",
                    "color": "#3a3f46",
                    "listStyle": "none",
                    "backgroundColor": "#f7f7f7",
                    "borderBottom": "1px solid #d9d9d9",
                },
            ),
            html.Div(
                dcc.Markdown(markdown_text),
                style={
                    "padding": "20px 24px",
                    "backgroundColor": "white",
                    "fontSize": "30px",
                    "lineHeight": "1.7",
                    "color": "#2d3338",
                },
            ),
        ],
        open=is_open,
        style={
            "border": "1px solid #d6d6d6",
            "borderRadius": "6px",
            "overflow": "hidden",
            "marginBottom": "10px",
            "backgroundColor": "white",
        },
    )


layout = html.Div(
    [
        html.Div(
            "Presentation de Dash",
            style={
                "color": "white",
                "fontSize": "56px",
                "fontWeight": "700",
                "textAlign": "center",
                "padding": "36px 12px",
                "marginBottom": "14px",
                "borderRadius": "2px",
                "textTransform": "uppercase",
                "backgroundColor": "#7e0030",
                "backgroundImage": (
                    "radial-gradient(circle at 25px 25px, rgba(255,0,98,0.28) 24px, rgba(0,0,0,0) 25px),"
                    "radial-gradient(circle at 75px 25px, rgba(255,0,98,0.20) 24px, rgba(0,0,0,0) 25px),"
                    "radial-gradient(circle at 25px 75px, rgba(255,0,98,0.20) 24px, rgba(0,0,0,0) 25px),"
                    "radial-gradient(circle at 75px 75px, rgba(255,0,98,0.28) 24px, rgba(0,0,0,0) 25px)"
                ),
                "backgroundSize": "100px 100px",
            },
        ),
        html.Div(
            [
                accordion_section("Accueil", content_accueil, is_open=False),
                accordion_section("Layout", content_layout, is_open=True),
                accordion_section("CallBack", content_callback, is_open=False),
            ],
            style={
                "backgroundColor": "#f1f2f4",
                "padding": "14px",
                "borderRadius": "6px",
                "border": "1px solid #d8d8d8",
            },
        ),
    ],
    style={
        "maxWidth": "1030px",
        "margin": "20px auto",
        "padding": "22px",
        "backgroundColor": "#e8e8e8",
        "borderRadius": "6px",
        "border": "1px solid #b6b6b6",
        "boxShadow": "12px 12px 0 #8c8c8c",
    },
)


