# Frontend - Quote Scraper Interface Nuxt.js

Interface utilisateur moderne et responsive pour contrôler le scraper de citations BrainyQuote avec visualisation en temps réel.

---

## 📋 Fonctionnalités

- ✅ **Multilingue** : Support complet Français 🇫🇷 et Anglais 🇺🇸
- ✅ **Traduction Auto** : Traduction automatique des sujets de recherche
- ✅ **Interface intuitive** : Design moderne avec gradients et animations
- ✅ **Formulaire de saisie** : Recherche par sujet avec suggestions trending
- ✅ **Contrôle temps réel** : Démarrage et arrêt du scraping
- ✅ **Indicateur de progression** : Barre de progression et statistiques en direct
- ✅ **Logs système** : Affichage des logs en temps réel
- ✅ **Téléchargement de données** : Export CSV et JSON des résultats
- ✅ **Responsive** : Optimisé mobile, tablette et desktop
- ✅ **Visualisation des résultats** : Cartes de citations avec images

---

## 🚀 Installation

### Prérequis

- Node.js 18+
- npm ou yarn
- Backend FastAPI démarré sur `http://localhost:8000`

### Étapes d'installation

1. **Naviguer vers le dossier frontend**
```bash
cd frontend_scraping
```

2. **Installer les dépendances**
```bash
npm install
```

3. **Démarrer le serveur de développement**
```bash
npm run dev
```

Le frontend démarrera sur `http://localhost:3001` (ou 3000 si disponible)

---

## 🎯 Utilisation

### 1. Page d'accueil (`/`)

**Fonctionnalités :**
- Champ de recherche pour entrer un sujet (ex: "success", "motivation")
- Boutons de sujets tendance pour démarrage rapide
- Design attractif avec aperçu de code

**Utilisation :**
1. Entrez un sujet dans le champ de recherche
2. OU cliquez sur un sujet trending
3. Cliquez sur "Démarrer →"

### 2. Page de scraping (`/scraping`)

**Fonctionnalités :**
- Affichage de l'URL cible
- Barre de progression en temps réel
- Compteur de citations extraites
- Logs système avec horodatage
- Bouton d'arrêt d'urgence
- Statistiques (vitesse, erreurs, stockage)

**Mise à jour automatique :**
- Le statut se rafraîchit toutes les 2 secondes
- Redirection automatique vers `/results` à la fin

**Actions :**
- **Arrêter** : Stoppe le scraping immédiatement
-**Reprendre** : Reprend  le scraping immédiatement depuis là où ça a été stoppé
- Les logs s'affichent automatiquement

### 3. Page de résultats (`/results`)

**Fonctionnalités :**
- Résumé de la progression (100%)
- Statistiques : nombre de citations, auteurs uniques, images
- Aperçu des 6 premières citations
- Boutons de téléchargement CSV et JSON
- Bouton "Nouveau scraping"
- Bouton "Arreter"
- Bouton "Reprendre"

**Actions :**
- **Télécharger CSV** : Export des données en format CSV
- **Télécharger JSON** : Export des données en format JSON
- **Copier citation** : Copie le texte d'une citation
- **Voir la citation** : Ouvre le lien vers BrainyQuote
- **Nouveau scraping** : Retour à l'accueil

---

## 📡 API Integration

### Composable `useScrapingAPI`

Le frontend utilise un composable Vue pour communiquer avec le backend.

**Endpoints utilisés :**

```typescript
// Démarrer le scraping
await api.startScraping('motivational')

// Arrêter le scraping
await api.stopScraping()

// Récupérer le statut
const status = await api.getStatus()
// Retourne: { is_running, topic, progress, total, status, should_stop }

// Télécharger les données
const data = await api.downloadData('motivational', 'csv') // ou 'json'
```

---

## 🌍 Internationalisation (i18n)

L'application utilise `@nuxtjs/i18n` pour le support multilingue.

**Fonctionnement :**
1.  **Changement de langue** : Via le composant `LanguageSwitcher` (Drapeau dans le header).
2.  **Traduction des sujets** : Si l'utilisateur cherche "Amour" en Français, l'API traduit automatiquement en "Love" pour chercher sur BrainyQuote (qui est en anglais).
3.  **Traduction des citations** : Les 20 premières citations sont automatiquement traduites en Français si l'interface est en Français (via l'API MyMemory).

---

## 📁 Structure du Projet

```
frontend_scraping/
├── app/
│   ├── components/
│   │   └── LanguageSwitcher.vue # Sélecteur de langue
│   ├── composables/
│   │   ├── useScrapingAPI.ts    # API client pour le backend
│   │   └── useTranslation.ts    # Service de traduction externe
│   ├── pages/
│   │   ├── index.vue            # Page d'accueil (recherche)
│   │   ├── scraping.vue         # Page de scraping en cours
│   │   └── results.vue          # Page des résultats
│   └── app.vue                  # Layout principal
├── locales/
│   ├── en.json                  # Traductions Anglaises
│   └── fr.json                  # Traductions Françaises
├── public/                      # Fichiers statiques
├── node_modules/                # Dépendances (gitignored)
├── .nuxt/                       # Build Nuxt (gitignored)
├── nuxt.config.ts               # Configuration Nuxt
├── tailwind.config.js           # Configuration Tailwind CSS
├── package.json                 # Dépendances et scripts
└── README.md                    # Ce fichier
```

---

## 🎨 Design System

### Couleurs

- **Fond principal** : Gradient `gray-900` → `green-900` → `gray-900`
- **Cartes** : `bg-gray-800`
- **Accent** : `green-400`, `green-500`, `green-600`
- **Texte** : `white`, `gray-300`, `gray-400`

### Composants

- **Boutons** : Arrondis avec transitions smooth
- **Cartes** : Padding généreux, ombres subtiles
- **Barres de progression** : Animées avec `transition-all duration-500`
- **Badges** : Pills arrondis avec couleurs sémantiques

---

## 🔧 Configuration

### Backend URL

Par défaut, le frontend se connecte à `http://localhost:8000/api/scraper`.

Pour modifier, éditez `composables/useScrapingAPI.ts` :

```typescript
const baseURL = 'http://votre-backend-url/api/scraper'
```

### Interval de polling

Le status est récupéré toutes les 2 secondes. Pour modifier :

Dans `pages/scraping.vue` :
```javascript
statusInterval = setInterval(fetchStatus, 2000) // Changer 2000 en ms
```

---

## 📦 Dépendances Principales

```json
{
  "nuxt": "^4.2.2",
  "vue": "^3.5.26",
  "@nuxtjs/tailwindcss": "^6.12.2"
}
```

---

## 🐛 Dépannage

### 1. **Page blanche / "Create a Vue component in pages/"**

**Cause :** Les composants pages ne sont pas détectés.

**Solution :**
```bash
rm -rf .nuxt
npm run dev
```

### 2. **Erreur CORS**

**Cause :** Backend ne permet pas l'origine frontend.

**Solution :**
- Vérifier que le backend est démarré
- Vérifier `main.py` backend : `allow_origins=["http://localhost:3001"]`

### 3. **API Error 404**

**Cause :** Backend non démarré ou endpoints incorrects.

**Solution :**
```bash
# Démarrer le backend
cd ../backend_scraping
source venv/bin/activate
uvicorn main:app --reload
```

### 4. **Port 3000 déjà utilisé**

Nuxt démarre automatiquement sur le port 3001 si 3000 est occupé. Ceci est normal.

### 5. **Données ne se chargent pas sur /results**

**Cause :** Aucune donnée dans Supabase pour ce sujet.

**Solution :**
- Lancer d'abord un scraping complet
- Vérifier dans Supabase que des données existent
- Vérifier les logs backend

---

## ✨ Fonctionnalités Avancées

### Auto-refresh du statut

La page `/scraping` interroge automatiquement le backend toutes les 2 secondes pour :
- Mettre à jour la barre de progression
- Afficher le nombre de citations extraites
- Ajouter des logs système
- Rediriger automatiquement à la fin

### Téléchargement de données

Les boutons de téléchargement créent des fichiers locaux :
- **CSV** : Format tabulaire pour Excel/Google Sheets
- **JSON** : Format structuré pour analyse programmatique

Format des fichiers :
```csv
id,topic,text,author,quote_link,image_url,created_at
uuid,motivational,"Quote text","Author Name",https://...,https://...,2024-12-20...
```

---

## 🚀 Build pour Production

### Génération du build

```bash
npm run build
```

### Preview du build

```bash
npm run preview
```

### Déploiement sur Vercel

Le frontend est configuré pour un déploiement sur Vercel.

#### Configuration

Le fichier `vercel.json` à la racine du projet parent gère le déploiement :

```json
{
  "framework": "nuxtjs",
  "buildCommand": "cd frontend_scraping && npm install && npm run build",
  "outputDirectory": "frontend_scraping/.output",
  "env": {
    "NUXT_PUBLIC_API_URL": "https://projet-test-scraping-2.onrender.com/api/scraper"
  }
}
```

#### Étapes de déploiement

1. **Connecter à Vercel**
   - Allez sur [vercel.com](https://vercel.com)
   - Importez votre repo GitHub
   - Vercel détectera automatiquement la configuration

2. **Variables d'environnement** (optionnel)
   
   Si vous voulez personnaliser l'URL de l'API :
   - Allez dans **Settings → Environment Variables**
   - Ajoutez `NUXT_PUBLIC_API_URL` avec l'URL de votre backend

3. **Déployer**
   - Chaque push sur `main` déclenche un déploiement automatique
   - Le build prend environ 1-2 minutes

#### URL de production

- **Frontend** : https://projettestscraping.vercel.app
- **Backend API** : https://projet-test-scraping-2.onrender.com

**Variables d'environnement en production :**

Créez un fichier `.env` :
```bash
NUXT_PUBLIC_API_URL=https://votre-api.com/api/scraper
```

Puis utilisez dans le code :
```typescript
const baseURL = useRuntimeConfig().public.apiUrl
```

---

## 📱 Responsive Design

Le frontend est entièrement responsive :

- **Mobile** (< 640px) : Layout vertical, stack des cartes
- **Tablet** (640px - 1024px) : Grid 2 colonnes
- **Desktop** (> 1024px) : Grid 3 colonnes, layout complet

---

## 🎭 Animations

- **Pulse** : Indicateur de connexion backend
- **Spin** : Loader sur la page results
- **Transitions** : Hover sur boutons (200ms duration)
- **Progress bar** : Smooth animation (500ms duration)

---

## 💡 Conseils d'utilisation

1. **Testez avec un petit sujet** : Commencez avec "success" ou "life"
2. **Surveillez les logs** : Ils indiquent la progression réelle
3. **Utilisez l'arrêt** : Vous pouvez stopper à tout moment
4. **Téléchargez en JSON** : Plus facile à manipuler programmatiquement

---

## 📝 Licence

Ce projet est sous licence MIT.

---

## 👨‍💻 Auteur

Développé pour le projet de web scraping avec backend Python FastAPI.

---

**Happy Scraping! 🚀💬**
