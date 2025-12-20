# Dockerfile pour Frontend Nuxt.js - Render optimized
FROM node:18-alpine

WORKDIR /app

# Copier package.json et package-lock.json
COPY package*.json ./

# Installer les dépendances
RUN npm ci --only=production

# Copier le code source
COPY . .

# Build pour production
RUN npm run build

# Exposer le port (Render utilise PORT env var)
EXPOSE $PORT

# Commande de démarrage pour production
CMD ["npm", "run", "preview"]