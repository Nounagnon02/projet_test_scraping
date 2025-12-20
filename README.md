# 🤖 Projet Web Scraping BrainyQuote

> Une application full-stack moderne pour scraper, stocker et explorer des citations.

[![Nuxt 4](https://img.shields.io/badge/Nuxt-4.2.2-00DC82?logo=nuxt.js)](https://nuxt.com/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115.0-009688?logo=fastapi)](https://fastapi.tiangolo.com/)
[![Playwright](https://img.shields.io/badge/Playwright-1.57.0-45ba4b?logo=playwright)](https://playwright.dev/)
[![Supabase](https://img.shields.io/badge/Supabase-PostgreSQL-3ECF8E?logo=supabase)](https://supabase.com/)
[![TailwindCSS](https://img.shields.io/badge/TailwindCSS-3.4.0-06B6D4?logo=tailwindcss)](https://tailwindcss.com/)

---

## 📋 Présentation

Ce projet est une solution complète de web scraping permettant d'extraire des citations inspirantes depuis **BrainyQuote**, de les stocker dans une base de données temps réel (**Supabase**), et de les afficher via une interface utilisateur moderne et multilingue.

### ✨ Fonctionnalités Clés

*   **Extraction Intelligente** : Scraping automatisé avec gestion de la pagination et contournement des protections basiques.
*   **Interface Moderne** : Frontend réactif construit avec **Nuxt 4** et **Tailwind CSS**.
*   **Multilingue (i18n)** : Support complet **Français 🇫🇷** et **Anglais 🇺🇸**, avec traduction automatique des sujets.
*   **Temps Réel** : Suivi de la progression du scraping en direct (citations extraites, page en cours).
*   **Contrôle Total** : Démarrer, Pauser, Reprendre ou Arrêter le scraping à tout moment.
*   **Export de Données** : Téléchargement des résultats en **CSV** et **JSON**.
*   **Persistance** : Sauvegarde automatique dans **Supabase** (PostgreSQL) et stockage des images d'auteurs.

---

## 📚 Documentation

Ce README donne un aperçu général du projet. Pour des instructions détaillées sur chaque composant :

- **[📖 Documentation Backend](backend_scraping/README.md)** - Installation, API, déploiement Render
- **[📖 Documentation Frontend](frontend_scraping/README.md)** - Interface, i18n, déploiement Vercel


---

## 🏗️ Architecture du Projet

Le projet est divisé en deux parties distinctes :

```mermaid
graph TD
    User["Utilisateur"] -->|Interface Web| Frontend["Frontend (Nuxt 4)"]
    Frontend -->|API REST| Backend["Backend (FastAPI)"]
    Backend -->|Automatisation| Playwright["Playwright Browser"]
    Playwright -->|Scrape| Target["BrainyQuote.com"]
    Backend -->|Persistance| DB[("Supabase DB")]
    Backend -->|Images| Storage["Supabase Storage"]
```

*   **`frontend_scraping/`** : L'interface utilisateur (Vue.js/Nuxt).
*   **`backend_scraping/`** : L'API et le moteur de scraping (Python/FastAPI).

---

## 🚀 Installation et Démarrage Rapide

### Prérequis

*   **Node.js** (v18+)
*   **Python** (v3.10+)
*   **Compte Supabase** (pour la base de données)

### 1. Configuration du Backend

```bash
cd backend_scraping

# 1. Créer un environnement virtuel
python3 -m venv venv
source venv/bin/activate  # ou venv\Scripts\activate sur Windows

# 2. Installer les dépendances
pip install -r requirements.txt

# 3. Installer les navigateurs Playwright
playwright install chromium

# 4. Configurer les variables d'environnement
cp .env.example .env
# Editez .env avec vos clés Supabase (URL, KEY, SECRET)

# 5. Démarrer le serveur API
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```
> Le backend sera accessible sur `http://localhost:8000`. Documentation API : `/docs`.

### 2. Configuration du Frontend

```bash
cd frontend_scraping

# 1. Installer les dépendances
npm install

# 2. Démarrer le serveur de développement
npm run dev
```
> Le frontend sera accessible sur `http://localhost:3000`.

---

## 🛠️ Guide d'Utilisation

1.  **Lancement** : Ouvrez `http://localhost:3000` dans votre navigateur.
2.  **Recherche** : Entrez un sujet (ex: "succès", "amour", "motivation") ou une URL BrainyQuote.
3.  **Scraping** : Cliquez sur "Démarrer le scraping". Le système traduira automatiquement le sujet si nécessaire.
4.  **Suivi** : Observez la barre de progression et les logs en temps réel.
    *   Vous pouvez **Arrêter** le processus à tout moment.
    *   Vous pouvez **Reprendre** un scraping interrompu là où il s'est arrêté.
5.  **Résultats** : Une fois terminé (ou arrêté), cliquez sur "Voir les résultats" pour explorer les citations.
6.  **Export** : Téléchargez vos données en CSV ou JSON depuis la page de résultats.

---

## 🌍 Internationalisation (i18n)

L'application est nativement bilingue.
*   **Langue par défaut** : Français.
*   **Changement de langue** : Utilisez le sélecteur (drapeau) dans l'en-tête.
*   **Traduction de contenu** : Le scraping cherche les citations en anglais (BrainyQuote est en anglais), mais l'interface traduit automatiquement les sujets de recherche (ex: "Amour" -> "Love").

---

## 🔧 Dépannage Courant

*   **Port 3000 occupé** : Si Nuxt ne démarre pas sur le port 3000, il choisira automatiquement le prochain port libre (3001, 3002...). Vérifiez la console.
*   **Erreur CORS** : Assurez-vous que le backend autorise l'origine du frontend dans `main.py`.
*   **Base de données** : Si le scraping échoue au démarrage, vérifiez que votre table `quotes` existe bien dans Supabase (voir `backend_scraping/README.md` pour le schéma SQL).

---

## ☁️ Déploiement en Production

Le projet est configuré pour un déploiement sur **Render** (backend) et **Vercel** (frontend).

### 🔗 URLs de Production

| Service | URL |
|---------|-----|
| **Frontend** | https://projettestscraping.vercel.app |
| **Backend API** | https://projet-test-scraping-2.onrender.com |

---

### 🐳 Backend sur Render (Docker)

Le backend utilise Docker pour le déploiement avec Playwright pré-installé.

#### Fichiers de configuration
- `render.yaml` - Configuration du service Render
- `backend_scraping/Dockerfile` - Image Docker avec Playwright

#### Étapes de déploiement

1. **Connecter le repo GitHub à Render**
   - Créez un compte sur [render.com](https://render.com)
   - Cliquez sur "New" → "Web Service"
   - Connectez votre dépôt GitHub

2. **Configurer les variables d'environnement**
   
   Dans **Render Dashboard → Environment**, ajoutez :
   
   | Variable | Valeur |
   |----------|--------|
   | `SUPABASE_URL` | `https://votre-projet.supabase.co` |
   | `SUPABASE_KEY` | Votre clé service role |
   | `SUPABASE_SERVICE_ROLE_KEY` | Votre clé service role |
   | `PLAYWRIGHT_BROWSERS_PATH` | `/home/app/ms-playwright` |
   | `PLAYWRIGHT_SKIP_VALIDATE_HOST_REQUIREMENTS` | `true` |

   > ⚠️ **Important** : Le chemin Playwright doit être exactement `/home/app/ms-playwright`

3. **Déployer**
   - Render détectera automatiquement le `render.yaml`
   - Le build Docker prend ~2-3 minutes

---

### 🔺 Frontend sur Vercel

Le frontend Nuxt est déployé sur Vercel avec le preset `vercel`.

#### Fichiers de configuration
- `vercel.json` (racine) - Configuration Vercel pour le sous-dossier
- `frontend_scraping/nuxt.config.ts` - Preset Nitro `vercel`

#### Étapes de déploiement

1. **Connecter le repo GitHub à Vercel**
   - Créez un compte sur [vercel.com](https://vercel.com)
   - Importez votre projet depuis GitHub

2. **Configuration automatique**
   
   Le fichier `vercel.json` à la racine gère automatiquement :
   - Le build dans le sous-dossier `frontend_scraping/`
   - La variable d'environnement `NUXT_PUBLIC_API_URL`

3. **Vérifier le déploiement**
   - Vercel déploie automatiquement à chaque push sur `main`

---

### 🔄 Redéploiement

- **Backend (Render)** : Push sur GitHub → Redéploiement automatique (~3 min)
- **Frontend (Vercel)** : Push sur GitHub → Redéploiement automatique (~1 min)

---

*Développé par Prince KANGBODE*
