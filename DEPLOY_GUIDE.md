# 🚀 Déploiement Backend (Render) + Frontend (Vercel)

## 🔧 Backend sur Render

1. **Créer un Web Service**
   - Repository: Votre repo GitHub
   - Root Directory: `backend_scraping`
   - Environment: Docker
   - Dockerfile Path: `Dockerfile`

2. **Variables d'environnement:**
   ```
   SUPABASE_URL=https://gjueqbxfntdylocegqfu.supabase.co
   SUPABASE_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
   SUPABASE_SERVICE_ROLE_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
   ```

## 🌐 Frontend sur Vercel

1. **Importer le projet**
   - Root Directory: `frontend_scraping`
   - Framework: Nuxt.js

2. **Variable d'environnement:**
   ```
   NUXT_PUBLIC_API_URL=https://votre-backend.onrender.com/api/scraper
   ```

## ✅ Configuration terminée

- **Backend**: Render (Docker + Playwright)
- **Frontend**: Vercel (Nuxt.js optimisé)
- **CORS**: Configuré pour Vercel
- **API**: Prête pour la production