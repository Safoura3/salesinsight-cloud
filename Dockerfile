# Image de base legere avec Python
FROM python:3.12-slim

# Dossier de travail dans le conteneur
WORKDIR /app

# On installe d'abord les dependances (meilleure mise en cache Docker)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Puis on copie le reste du code
COPY . .

# Port expose par le conteneur
EXPOSE 5000

# Lancement en production avec gunicorn (serveur WSGI robuste).
# $PORT est fourni par la plupart des plateformes cloud (Render, Railway...).
CMD ["sh", "-c", "gunicorn 'app:create_app()' --bind 0.0.0.0:${PORT:-5000} --workers 2"]
