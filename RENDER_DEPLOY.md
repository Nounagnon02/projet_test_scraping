# 🚀 Déploiement sur Render

## Configuration Backend

1. **Créer un nouveau Web Service sur Render**
   - Repository: Votre repo GitHub
   - Environment: Docker
   - Dockerfile Path: `./backend_scraping/Dockerfile`
   - Docker Context: `./backend_scraping`

2. **Variables d'environnement à configurer:**
   ```
   SUPABASE_URL=https://gjueqbxfntdylocegqfu.supabase.co
   SUPABASE_KEY=votre_service_role_key
   SUPABASE_SERVICE_ROLE_KEY=votre_service_role_key
   PLAYWRIGHT_BROWSERS_PATH=/ms-playwright
   PLAYWRIGHT_SKIP_VALIDATE_HOST_REQUIREMENTS=true
   ```

## Configuration Frontend

1. **Créer un nouveau Web Service sur Render**
   - Repository: Votre repo GitHub
   - Environment: Docker
   - Dockerfile Path: `./frontend_scraping/Dockerfile`
   - Docker Context: `./frontend_scraping`

2. **Variables d'environnement à configurer:**
   ```
   NUXT_PUBLIC_API_URL=https://votre-backend.onrender.com/api/scraper
   ```

## ⚠️ Limitations Render + Playwright

- **Mémoire**: 512MB max sur plan gratuit
- **Timeout**: 30s pour les requêtes HTTP
- **Cold start**: ~30s de démarrage

## 🎯 Optimisations recommandées

1. **Scraping asynchrone** avec queue system
2. **Pagination** des résultats
3. **Cache** des données fréquentes
4. **Timeout** réduit pour Playwright