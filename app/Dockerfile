# Utiliser Python slim
FROM python:3.11-slim

# Définir le dossier de travail
WORKDIR /app

# Copier les fichiers de requirements
COPY requirements.txt .

# Installer les dépendances
RUN pip install --no-cache-dir -r requirements.txt

# Copier le code de l’application
COPY . .

# Exposer le port Flask
EXPOSE 8080

# Lancer l’application Flask
CMD ["python", "app.py"]

