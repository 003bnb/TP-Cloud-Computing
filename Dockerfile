
# Image Python légère
FROM python:3.12-slim

# Répertoire de travail dans le conteneur
WORKDIR /app

# Copier les fichiers de l'application
COPY app.py .
COPY test_app.py .

# Port utilisé par l'application
EXPOSE 5000

# Lancer l'application
CMD ["python", "app.py"]
