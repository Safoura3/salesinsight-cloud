"""
Module d'analyse des ventes (la partie "data" du projet).

Il calcule des indicateurs a partir de la base de donnees :
chiffre d'affaires, nombre de commandes, panier moyen, repartition par mois,
par categorie, par region, et meilleurs produits.

On s'appuie sur les fonctions d'agregation SQL (SUM, COUNT, AVG) via SQLAlchemy,
ce qui est efficace meme sur de gros volumes.
"""

from sqlalchemy import func

from .database import db
from .models import Sale


def kpis() -> dict:
    """Indicateurs cles globaux."""
    total_ca = db.session.query(func.coalesce(func.sum(Sale.total), 0.0)).scalar()
    nb_commandes = db.session.query(func.count(Sale.id)).scalar()
    nb_articles = db.session.query(func.coalesce(func.sum(Sale.quantite), 0)).scalar()
    panier_moyen = (total_ca / nb_commandes) if nb_commandes else 0.0
    return {
        "chiffre_affaires": round(total_ca, 2),
        "nb_commandes": int(nb_commandes),
        "nb_articles_vendus": int(nb_articles),
        "panier_moyen": round(panier_moyen, 2),
    }


def revenue_by_month() -> dict:
    """Chiffre d'affaires par mois (format AAAA-MM), trie chronologiquement."""
    mois = func.strftime("%Y-%m", Sale.date)
    lignes = (
        db.session.query(mois.label("mois"), func.sum(Sale.total))
        .group_by("mois").order_by("mois").all()
    )
    return {mois: round(ca, 2) for mois, ca in lignes}


def revenue_by_category() -> dict:
    """Chiffre d'affaires par categorie, du plus grand au plus petit."""
    lignes = (
        db.session.query(Sale.categorie, func.sum(Sale.total))
        .group_by(Sale.categorie).order_by(func.sum(Sale.total).desc()).all()
    )
    return {cat: round(ca, 2) for cat, ca in lignes}


def revenue_by_region() -> dict:
    """Chiffre d'affaires par region."""
    lignes = (
        db.session.query(Sale.region, func.sum(Sale.total))
        .group_by(Sale.region).order_by(func.sum(Sale.total).desc()).all()
    )
    return {region: round(ca, 2) for region, ca in lignes}


def top_products(limite: int = 5) -> list:
    """Meilleurs produits par chiffre d'affaires."""
    lignes = (
        db.session.query(
            Sale.produit,
            func.sum(Sale.total).label("ca"),
            func.sum(Sale.quantite).label("qte"),
        )
        .group_by(Sale.produit).order_by(func.sum(Sale.total).desc()).limit(limite).all()
    )
    return [{"produit": p, "chiffre_affaires": round(ca, 2), "quantite": int(q)} for p, ca, q in lignes]
