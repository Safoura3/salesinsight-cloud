"""
Configuration de l'application via variables d'environnement (approche cloud).

En production (cloud), on ne code jamais les parametres en dur : on les lit
dans l'environnement. Cela permet de changer de base de donnees ou de port
sans modifier le code.
"""
import os


class Config:
    # URL de la base : SQLite par defaut, mais on peut brancher PostgreSQL
    # (ex. sur le cloud) via la variable DATABASE_URL.
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL", "sqlite:///salesinsight.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Chemin du jeu de donnees a charger au demarrage si la base est vide.
    DATA_PATH = os.environ.get("DATA_PATH", "data/sales.csv")
