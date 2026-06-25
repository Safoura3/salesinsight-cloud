"""
Fabrique d'application (application factory).

create_app() configure l'application a partir des variables d'environnement,
initialise la base et, si elle est vide, charge automatiquement le jeu de
donnees. Ce chargement automatique est pratique en cloud : une fois deploye,
le service est immediatement fonctionnel, sans etape manuelle.
"""

from flask import Flask, render_template

from .config import Config
from .database import db
from .api import api


def create_app(config_object: type = Config) -> Flask:
    app = Flask(__name__, static_folder="../static", template_folder="../templates")
    app.config.from_object(config_object)

    db.init_app(app)

    with app.app_context():
        from . import models  # enregistre les tables
        db.create_all()

        # Chargement automatique des donnees si la base est vide
        from .models import Sale
        from .data_loader import charger_csv
        if db.session.query(Sale).first() is None:
            n = charger_csv(app.config["DATA_PATH"])
            if n:
                app.logger.info("Donnees chargees : %d ventes", n)

    app.register_blueprint(api)

    @app.route("/")
    def dashboard():
        return render_template("dashboard.html")

    return app
