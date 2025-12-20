# Dockerfile pour Render avec Playwright - Production optimized
FROM python:3.11-slim

# Variables d'environnement pour Playwright
ENV PLAYWRIGHT_BROWSERS_PATH=/home/app/ms-playwright
ENV PLAYWRIGHT_SKIP_VALIDATE_HOST_REQUIREMENTS=true
ENV PYTHONUNBUFFERED=1
ENV PATH="/home/app/.local/bin:$PATH"

# Installation des dépendances système pour Playwright Chromium
RUN apt-get update && apt-get install -y --no-install-recommends \
    wget \
    gnupg \
    ca-certificates \
    fonts-liberation \
    libasound2 \
    libatk-bridge2.0-0 \
    libatk1.0-0 \
    libatspi2.0-0 \
    libcairo2 \
    libcups2 \
    libdbus-1-3 \
    libdrm2 \
    libexpat1 \
    libgbm1 \
    libglib2.0-0 \
    libgtk-3-0 \
    libnspr4 \
    libnss3 \
    libpango-1.0-0 \
    libpangocairo-1.0-0 \
    libwayland-client0 \
    libx11-6 \
    libxcb1 \
    libxcomposite1 \
    libxdamage1 \
    libxext6 \
    libxfixes3 \
    libxkbcommon0 \
    libxrandr2 \
    xvfb \
    && rm -rf /var/lib/apt/lists/*

# Créer un utilisateur non-root
RUN useradd --create-home --shell /bin/bash app
USER app
WORKDIR /home/app

# Créer le dossier pour Playwright
RUN mkdir -p /home/app/ms-playwright

# Copier les requirements
COPY --chown=app:app requirements.txt .

# Installer les dépendances Python
RUN pip install --no-cache-dir -r requirements.txt

# Installer Playwright et Chromium
RUN python -m playwright install chromium

# Copier le code de l'application
COPY --chown=app:app . .

# Port d'exposition (Render utilise PORT env var)
EXPOSE $PORT

# Commande de démarrage
CMD uvicorn main:app --host 0.0.0.0 --port $PORT