"""Modele de donnees : une vente (transaction)."""
from datetime import date as date_type
from .database import db


class Sale(db.Model):
    __tablename__ = "sales"

    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.String(30), nullable=False)
    date = db.Column(db.Date, nullable=False)
    produit = db.Column(db.String(120), nullable=False)
    categorie = db.Column(db.String(60), nullable=False)
    quantite = db.Column(db.Integer, nullable=False, default=1)
    prix_unitaire = db.Column(db.Float, nullable=False, default=0.0)
    total = db.Column(db.Float, nullable=False, default=0.0)
    region = db.Column(db.String(60), nullable=False, default="")

    def to_dict(self) -> dict:
        return {
            "order_id": self.order_id,
            "date": self.date.isoformat() if isinstance(self.date, date_type) else self.date,
            "produit": self.produit,
            "categorie": self.categorie,
            "quantite": self.quantite,
            "prix_unitaire": self.prix_unitaire,
            "total": self.total,
            "region": self.region,
        }
