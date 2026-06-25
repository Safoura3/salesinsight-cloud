"""Chargement du jeu de donnees (CSV) dans la base."""
from datetime import datetime
from pathlib import Path

import pandas as pd

from .database import db
from .models import Sale


def charger_csv(chemin: str) -> int:
    """Charge les ventes depuis un fichier CSV. Renvoie le nombre de lignes inserees."""
    chemin = Path(chemin)
    if not chemin.exists():
        return 0

    df = pd.read_csv(chemin)
    ventes = []
    for _, r in df.iterrows():
        ventes.append(Sale(
            order_id=str(r["order_id"]),
            date=datetime.fromisoformat(str(r["date"])).date(),
            produit=str(r["produit"]),
            categorie=str(r["categorie"]),
            quantite=int(r["quantite"]),
            prix_unitaire=float(r["prix_unitaire"]),
            total=float(r["total"]),
            region=str(r["region"]),
        ))
    db.session.bulk_save_objects(ventes)
    db.session.commit()
    return len(ventes)
