from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from App.api.scraper_api import router as scraper_router
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

app = FastAPI(title="Quote Scraper API", version="1.0.0")

# Configuration CORS pour le frontend Nuxt
# Utilisation de allow_origin_regex pour supporter les wildcards Vercel/Render
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000", 
        "http://localhost:3001",
        "https://projettestscraping.vercel.app",
        "https://projet-test-scraping-2.onrender.com",
    ],
    allow_origin_regex=r"https://.*\.(vercel\.app|onrender\.com)",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routes
app.include_router(scraper_router, prefix="/api/scraper", tags=["scraper"])

@app.get("/")
def read_root():
    return {"status": "Quote Scraper API is running", "version": "1.0.0"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
