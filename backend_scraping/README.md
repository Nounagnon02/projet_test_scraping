# Backend - Web Scraping API avec Playwright et Supabase

API FastAPI pour scraper les citations de BrainyQuote avec automatisation de navigateur (Playwright) et stockage dans Supabase.

Ce backend est conçu pour fonctionner avec l'interface **Nuxt.js** située dans le dossier `../frontend_scraping`.

---

## 📋 Fonctionnalités

- ✅ **Scraping automatisé** : Extraction de citations depuis brainyquote.com avec Playwright
- ✅ **Contrôle temps réel** : Démarrage, arrêt et suivi de progression du scraping
- ✅ **Stockage Supabase** : Sauvegarde automatique des citations dans la base de données
- ✅ **Upload d'images** : Téléchargement et stockage des images dans Supabase Storage
- ✅ **Export de données** : Téléchargement des résultats en CSV ou JSON
- ✅ **Logging complet** : Journalisation détaillée de toutes les opérations
- ✅ **API RESTful** : Endpoints bien structurés avec FastAPI

---

## 🚀 Installation

### Prérequis

- Python 3.8+
- Compte Supabase (gratuit sur [supabase.com](https://supabase.com))

### Étapes d'installation

1. **Cloner le dépôt**
```bash
git clone <votre-repo>
cd backend_scraping
```

2. **Créer et activer l'environnement virtuel**
```bash
python3 -m venv venv
source venv/bin/activate  # Sur Windows: venv\Scripts\activate
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

4. **Installer les navigateurs Playwright**
```bash
playwright install chromium
```

5. **Configurer les variables d'environnement**

Créez un fichier `.env` à la racine du projet :

```bash
# URL de votre projet Supabase
SUPABASE_URL=https://votre-projet.supabase.co

# Clé API publique (anon key)
SUPABASE_ANON_KEY=votre_anon_key

# Clé service role (pour accès complet)
SUPABASE_KEY=votre_service_role_key
SUPABASE_SERVICE_ROLE_KEY=votre_service_role_key
```

> [!CAUTION]
> **Ne JAMAIS commiter le fichier `.env` dans Git !** Assurez-vous qu'il est dans `.gitignore`.

6. **Créer la table dans Supabase**

Exécutez ce SQL dans l'éditeur SQL de Supabase :

```sql
CREATE TABLE quotes (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    topic TEXT NOT NULL,
    text TEXT NOT NULL,
    author TEXT NOT NULL,
    quote_link TEXT,
    image_url TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Index pour améliorer les performances
CREATE INDEX idx_quotes_topic ON quotes(topic);
```

7. **Créer le bucket de stockage dans Supabase**

- Allez dans **Storage** dans le tableau de bord Supabase
- Créez un bucket nommé `quote-images`
- Configurez-le comme **public** ou ajustez les politiques RLS selon vos besoins

---

## 🎯 Utilisation

### Démarrer le serveur

```bash
# Assurez-vous que l'environnement virtuel est activé
source venv/bin/activate

# Démarrer le serveur
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

Le serveur démarrera sur `http://localhost:8000`

### Documentation API interactive

Une fois le serveur démarré, accédez à :
- **Swagger UI** : http://localhost:8000/docs
- **ReDoc** : http://localhost:8000/redoc

---

## 📡 Endpoints API

### 1. **Démarrer le scraping**

```http
POST /api/scraper/start
Content-Type: application/json

{
  "topic": "motivational"
}
```

**Réponse :**
```json
{
  "message": "Scraping démarré pour le sujet: motivational"
}
```

### 2. **Arrêter le scraping**

```http
POST /api/scraper/stop
```

**Réponse :**
```json
{
  "message": "Scraping arrêté avec succès"
}
```

### 3. **Obtenir le statut**

```http
GET /api/scraper/status
```

**Réponse :**
```json
{
  "is_running": true,
  "topic": "motivational",
  "progress": 15,
  "total": 50,
  "status": "running",
  "should_stop": false
}
```

### 4. **Télécharger les données**

```http
GET /api/scraper/download/{topic}/{format}
```

Paramètres :
- `topic` : Le sujet des citations (ex: "motivational")
- `format` : Format du fichier (`csv` ou `json`)

**Exemple :**
```bash
curl http://localhost:8000/api/scraper/download/motivational/csv
```

### 5. **Health Check**

```http
GET /health
```

**Réponse :**
```json
{
  "status": "healthy"
}
```

---

## 📁 Structure du Projet

```
backend_scraping/
├── App/
│   ├── api/
│   │   └── scraper_api.py       # Endpoints FastAPI
│   ├── scraper/
│   │   ├── scraper_all.py       # Logique de scraping Playwright
│   │   └── test_scraper.py      # Tests du scraper
│   ├── services/
│   │   ├── supabase_service.py  # Service Supabase DB
│   │   └── storage_service.py   # Service Supabase Storage
│   └── logger/
│       └── logger.py            # Configuration du logging
├── logs/                        # Logs générés (gitignored)
├── venv/                        # Environnement virtuel (gitignored)
├── .env                         # Variables d'environnement (gitignored)
├── main.py                      # Point d'entrée FastAPI
├── requirements.txt             # Dépendances Python
└── README.md                    # Ce fichier
```

---

## 🔧 Configuration Avancée

### CORS

Par défaut, le backend accepte les requêtes depuis `http://localhost:3000` (frontend Nuxt).

Pour modifier cela, éditez `main.py` :

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "https://votre-domaine.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### Headless Mode

Le scraper fonctionne en mode headless par défaut. Pour voir le navigateur :

Dans `App/scraper/scraper_all.py`, ligne 25 :
```python
browser = p.chromium.launch(headless=False)  # Changer True à False
```

### Logging

Les logs sont sauvegardés dans le dossier `logs/` avec un fichier par jour :
- Format : `scraper_YYYYMMDD.log`
- Niveau de log configurable dans `App/logger/logger.py`

---

## 🧪 Tests

### Test manuel du scraper

```bash
# Activer l'environnement virtuel
source venv/bin/activate

# Lancer le test
python -m App.scraper.scraper_all
```

### Test de l'API

```bash
# Démarrer le serveur
uvicorn main:app --reload

# Dans un autre terminal
curl -X POST http://localhost:8000/api/scraper/start \
  -H "Content-Type: application/json" \
  -d '{"topic": "happiness"}'

# Vérifier le statut
curl http://localhost:8000/api/scraper/status
```

---

## ⚠️ Problèmes Courants

### 1. **Erreur : "relation 'quotes' does not exist"**

**Solution :** Assurez-vous d'avoir créé la table dans Supabase (voir étape 6 de l'installation).

### 2. **Erreur : "bucket 'quote-images' not found"**

**Solution :** Créez le bucket dans Supabase Storage (voir étape 7 de l'installation).

### 3. **Erreur : Cloudflare detection**

BrainyQuote utilise Cloudflare. Si vous obtenez cette erreur :
- Ajoutez des délais entre les requêtes
- Utilisez un User-Agent valide (déjà configuré)
- Évitez de faire trop de requêtes rapides

### 4. **Le scraping ne s'arrête pas**

Le système d'arrêt fonctionne maintenant avec :
- Flag `should_stop` vérifié à chaque itération
- Annulation de la tâche asyncio via `task.cancel()`

---

## 📦 Dépendances

| Package | Version | Usage |
|---------|---------|-------|
| fastapi | 0.125.0 | Framework web API |
| uvicorn | 0.38.0 | Serveur ASGI |
| playwright | 1.57.0 | Automatisation navigateur |
| supabase | 2.27.0 | Client Supabase |
| python-dotenv | 1.2.1 | Gestion variables d'env |
| requests | 2.32.5 | Requêtes HTTP |

---


## ☁️ Déploiement sur Render

Le backend est déployé sur Render avec Docker pour supporter Playwright.

### Configuration Docker

Le `Dockerfile` inclut :
- Python 3.11 slim
- Toutes les dépendances système pour Chromium
- Installation automatique de Playwright et Chromium

### Fichiers de configuration

- `Dockerfile` - Image Docker optimisée pour Render
- `render.yaml` (racine du projet) - Configuration du service

### Étapes de déploiement

1. **Créer un service sur Render**
   - Allez sur [render.com](https://render.com)
   - Créez un "New Web Service"
   - Connectez votre repo GitHub

2. **Configurer les variables d'environnement**

   Dans **Render Dashboard → Environment**, ajoutez :

   | Variable | Valeur | Description |
   |----------|--------|-------------|
   | `SUPABASE_URL` | `https://xxx.supabase.co` | URL de votre projet Supabase |
   | `SUPABASE_KEY` | `eyJhbG...` | Clé service role Supabase |
   | `SUPABASE_SERVICE_ROLE_KEY` | `eyJhbG...` | Même clé que ci-dessus |
   | `PLAYWRIGHT_BROWSERS_PATH` | `/home/app/ms-playwright` | ⚠️ Chemin exact requis |
   | `PLAYWRIGHT_SKIP_VALIDATE_HOST_REQUIREMENTS` | `true` | Désactive la validation |

   > [!WARNING]
   > Le chemin Playwright **DOIT** être `/home/app/ms-playwright` sinon le navigateur ne sera pas trouvé !

3. **Vérifier le déploiement**
   - Le build Docker prend ~3-4 minutes
   - Vérifiez les logs pour `Your service is live 🎉`

### URL de production

- **API** : https://projet-test-scraping-2.onrender.com
- **Docs Swagger** : https://projet-test-scraping-2.onrender.com/docs
- **Health Check** : https://projet-test-scraping-2.onrender.com/health

### Dépannage Render

#### Erreur "Executable doesn't exist at /ms-playwright"

**Cause** : Variable `PLAYWRIGHT_BROWSERS_PATH` incorrecte.

**Solution** : Changez la valeur en `/home/app/ms-playwright` dans le dashboard Render.

#### Le service redémarre continuellement

**Cause** : Mémoire insuffisante ou erreur au démarrage.

**Solution** :
- Vérifiez les logs dans Render Dashboard
- Assurez-vous que toutes les variables d'environnement sont configurées

---

### Variables d'environnement (Sécurité)

- Utilisez des secrets managers (AWS Secrets Manager, Google Secret Manager, etc.)
- Ne stockez JAMAIS les clés dans le code
- Utilisez des variables d'environnement système

---



## 🤝 Contribution

Les contributions sont les bienvenues ! Ouvrez une issue ou soumettez une pull request.

---

## 📞 Support

Pour toute question ou problème :
1. Vérifiez d'abord la section "Problèmes Courants"
2. Consultez les logs dans le dossier `logs/`
3. Ouvrez une issue sur GitHub

---