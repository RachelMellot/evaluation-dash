# evaluation-dash

Ce repository sert de base de travail pour une evaluation en **Python Dash**.

L'objectif est de construire une petite application de data visualisation interactive, avec:
- une logique Python claire,
- des composants Dash pour l'interface,
- des graphiques Plotly,
- et une manipulation de donnees avec Pandas.

## A quoi sert ce repo

Application Dash multi-pages realisée dans le cadre de l'evaluation M2 MECEN.

- Page 1 (`/table`) : tableau filtre par region et type d'avocat.
- Page 2 (`/compare`) : comparaison du prix moyen dans le temps entre deux regions.
- Page 3 (`/markdown`) : affichage de contenus Markdown dans un accordion.


## Stack technique

- Python >= 3.13
- Dash
- Plotly
- Pandas

## Structure actuelle

- `app.py` : application Dash.
- `pages/` : pages secondaires Dash.
- `pyproject.toml` : configuration du projet et dependances.
- `README.md` : presentation du projet.

## Lancer le projet

Exemple de commandes :

```bash
uv sync
uv run python app.py
```
