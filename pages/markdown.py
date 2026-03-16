# page 3

from pathlib import Path

import dash
from dash import dcc, html

dash.register_page(__name__, path="/markdown", name="Markdown")

# On définit une fonction pour lire les fichiers markdown d'explication et les afficher dans des sections accordéon sur la page d'aide en ligne.
def read_md(filename: str) -> str:
    """Lit un fichier markdown et retourne son contenu sous forme de chaîne de caractères."""
    md_path = Path(__file__).resolve().parents[1] / "sujet" / filename
    if not md_path.exists():
        return f"# Fichier introuvable\n\n`{md_path}`"
    return md_path.read_text(encoding="utf-8")

# On lit les fichiers markdown d'explication pour les différentes sections de la page d'aide en ligne.
content_accueil = read_md("expli1.md")
content_layout = read_md("expli2.md")
content_callback = read_md("expli3.md")

# On définit une fonction pour créer une section accordéon avec un titre et du contenu markdown.
def accordion_section(title: str, markdown_text: str, is_open: bool = False):
    """Crée une section accordéon avec un titre et du contenu markdown."""
    return html.Details(
        [
            html.Summary(
                title,
                style={
                    "padding": "14px 18px",
                    "cursor": "pointer",
                    "fontSize": "15px",
                    "color": "#3a3f46",
                    "listStyle": "none",
                    "backgroundColor": "#f7f7f7",
                    "borderBottom": "1px solid #d9d9d9",
                },
            ), # le titre de la section accordéon 
            html.Div(
                dcc.Markdown(markdown_text),
                style={
                    "padding": "20px 24px",
                    "backgroundColor": "white",
                    "fontSize": "15px",
                    "lineHeight": "1.7",
                    "color": "#2d3338",
                },
            ), # le contenu de la section accordéon affiché en markdown
        ],
        open=is_open, # indique si la section accordéon est ouverte ou fermée par défaut
        style={
            "border": "1px solid #d6d6d6",
            "borderRadius": "6px",
            "overflow": "hidden",
            "marginBottom": "10px",
            "backgroundColor": "white",
        }, # les styles pour la section accordéon
    )

# On définit le layout de la page d'aide en ligne avec 
# - un header 
# - des sections accordéon pour chaque thème d'explication.
layout = html.Div(
    [
        html.Div(
            "Presentation de Dash",
            style={
                "color": "white",
                "fontSize": "30px",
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
        ), # le header de la page d'aide en ligne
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
        ), # les sections accordéon pour chaque thème d'explication de la page d'aide en ligne
    ],
    style={
        "width": "100%",
        "margin": "0",
        "padding": "12px",
        "backgroundColor": "#e8e8e8",
    },
)


