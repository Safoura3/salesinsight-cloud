"""Configuration commune aux tests : application isolee avec base en memoire."""
from datetime import date

import pytest

from app import create_app
from app.database import db
from app.models import Sale


class TestConfig:
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    DATA_PATH = "___aucun_fichier___.csv"  # empeche le chargement auto pendant les tests


VENTES_TEST = [
    Sale(order_id="A1", date=date(2025, 1, 5), produit="Clavier", categorie="Informatique",
         quantite=2, prix_unitaire=50.0, total=100.0, region="IDF"),
    Sale(order_id="A2", date=date(2025, 1, 9), produit="Souris", categorie="Informatique",
         quantite=1, prix_unitaire=30.0, total=30.0, region="IDF"),
    Sale(order_id="A3", date=date(2025, 2, 2), produit="Cafetiere", categorie="Maison",
         quantite=1, prix_unitaire=60.0, total=60.0, region="Sud"),
]


@pytest.fixture
def app():
    app = create_app(TestConfig)
    with app.app_context():
        db.create_all()
        db.session.add_all([Sale(**{c.name: getattr(v, c.name)
                                    for c in Sale.__table__.columns if c.name != "id"})
                            for v in VENTES_TEST])
        db.session.commit()
        yield app


@pytest.fixture
def client(app):
    return app.test_client()
