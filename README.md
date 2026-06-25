# SalesInsight Cloud ☁️ — API d'analyse de ventes, prête pour le cloud

**SalesInsight Cloud** est un **micro-service d'analyse de données** : il charge un
jeu de données de ventes, calcule des indicateurs (chiffre d'affaires, panier moyen,
top produits, ventes par mois / catégorie / région) et les expose via une **API REST**
et un **tableau de bord**.

Le projet est **cloud-native** : conteneurisé avec **Docker**, configuré par
**variables d'environnement**, testé en **intégration continue (GitHub Actions)** et
**déployable en ligne** (Render, Railway, AWS…).

---

## Pourquoi « cloud » ?

Ce projet applique les bonnes pratiques attendues pour un déploiement cloud :

| Pratique cloud | Comment c'est fait ici |
|----------------|------------------------|
| **Conteneurisation** | `Dockerfile` + `docker-compose.yml` — l'app tourne dans un conteneur portable |
| **Configuration externalisée** | base de données et port lus dans les **variables d'environnement** (`DATABASE_URL`, `PORT`) — approche *12-factor* |
| **Serveur de production** | `gunicorn` (serveur WSGI), et non le serveur de développement |
| **Health check** | endpoint `/health` utilisé par les plateformes cloud pour surveiller le service |
| **Intégration continue (CI)** | GitHub Actions lance les tests **à chaque push** + construit l'image Docker |
| **Déploiement** | `render.yaml` (Render) et `Procfile` (Railway/Heroku) prêts à l'emploi |
| **Base portable** | SQLite en local, **PostgreSQL** en production via `DATABASE_URL` |

---

## Fonctionnalités

- **Analyse de données** : CA total, nombre de commandes, panier moyen, articles vendus
- **Agrégations** : ventes par mois, par catégorie, par région, top produits
- **API REST** + **tableau de bord** (graphiques Chart.js)
- **Chargement automatique** des données au démarrage (le service est utilisable dès le déploiement)

## Technologies

Python · Flask · Flask-SQLAlchemy · pandas · gunicorn · Docker · GitHub Actions ·
Chart.js · SQLite / PostgreSQL

---

## Lancer en local

### Option A — directement avec Python

```bash
pip install -r requirements.txt
python seed.py     # (optionnel) recharge les données
python run.py      # http://127.0.0.1:5000
```

### Option B — avec Docker (comme dans le cloud)

```bash
docker compose up --build
# puis ouvrir http://localhost:5000
```

## Déployer dans le cloud (gratuit, sans carte bancaire)

**Sur Render :**
1. Pousser ce dépôt sur GitHub.
2. Sur https://render.com → *New* → *Blueprint* → sélectionner le dépôt.
   Render lit `render.yaml` et déploie automatiquement le service.
3. L'URL publique fournie expose le tableau de bord et l'API. 🎉

> Render détecte aussi le `Dockerfile` : le service tourne exactement comme en local.

## L'API REST

| Route | Description |
|-------|-------------|
| `GET /health` | Vérification de santé (cloud) |
| `GET /api/kpis` | Indicateurs clés |
| `GET /api/revenue-by-month` | CA par mois |
| `GET /api/revenue-by-category` | CA par catégorie |
| `GET /api/revenue-by-region` | CA par région |
| `GET /api/top-products?limite=5` | Meilleurs produits |

Exemple :

```bash
curl http://localhost:5000/api/kpis
```

## Structure du projet

```
salesinsight-cloud/
├── app/
│   ├── __init__.py       # fabrique de l'application (+ chargement auto des données)
│   ├── config.py         # configuration par variables d'environnement
│   ├── database.py · models.py
│   ├── analytics.py      # ⭐ calculs d'indicateurs (agrégations SQL)
│   ├── data_loader.py    # chargement du CSV
│   └── api.py            # API REST + /health
├── templates/ · static/  # tableau de bord (Chart.js)
├── data/sales.csv        # jeu de données (1085 ventes)
├── tests/                # tests (analyse + API)
├── Dockerfile · docker-compose.yml · .dockerignore
├── render.yaml · Procfile          # déploiement cloud
├── .github/workflows/ci.yml        # intégration continue
└── requirements.txt · run.py · seed.py
```

## Tests

```bash
pytest
```

Les tests s'exécutent aussi automatiquement sur GitHub à chaque modification (CI).

---

## Auteure

Projet réalisé par **Safoura Mamboune Ndam** — étudiante en ingénierie informatique,
spécialité **Transformation Digitale & Innovation**.
