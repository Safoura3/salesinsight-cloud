"""Tests du module d'analyse de donnees."""
from app import analytics


def test_kpis(app):
    k = analytics.kpis()
    assert k["chiffre_affaires"] == 190.0      # 100 + 30 + 60
    assert k["nb_commandes"] == 3
    assert k["nb_articles_vendus"] == 4         # 2 + 1 + 1
    assert k["panier_moyen"] == round(190.0 / 3, 2)


def test_revenue_by_category(app):
    cat = analytics.revenue_by_category()
    assert cat["Informatique"] == 130.0         # 100 + 30
    assert cat["Maison"] == 60.0


def test_top_products(app):
    top = analytics.top_products(limite=2)
    assert top[0]["produit"] == "Clavier"       # plus gros CA
    assert top[0]["chiffre_affaires"] == 100.0
    assert len(top) == 2
