"""(Re)charge le jeu de donnees dans la base, manuellement."""
from app import create_app
from app.database import db
from app.data_loader import charger_csv

app = create_app()
with app.app_context():
    db.drop_all()
    db.create_all()
    n = charger_csv(app.config["DATA_PATH"])
    print(f"{n} ventes chargees dans la base.")
