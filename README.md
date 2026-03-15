# evaluation-dash

Ce repository sert de base de travail pour une evaluation en **Python Dash**.

L'objectif est de construire une petite application de data visualisation interactive, avec:
- une logique Python claire,
- des composants Dash pour l'interface,
- des graphiques Plotly,
- et une manipulation de donnees avec Pandas.

## A quoi sert ce repo

- Centraliser le code de l'application Dash (fichier principal `app.py`).
- Organiser eventuellement des pages supplementaires dans le dossier `pages/`.
- Servir de support pour l'evaluation (code + structure + execution).

## Stack technique

- Python >= 3.13
- Dash
- Plotly
- Pandas

## Structure actuelle

- `app.py` : point d'entree de l'application Dash.
- `pages/` : pages secondaires Dash.
- `pyproject.toml` : configuration du projet et dependances.
- `README.md` : presentation du projet.

## Lancer le projet

Exemple de commandes :

```bash
uv sync
uv run python app.py
```
