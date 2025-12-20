from fastapi import APIRouter, BackgroundTasks, HTTPException
from pydantic import BaseModel
from typing import Optional
import asyncio
import json
import csv
import io
from datetime import datetime
from ..scraper.scraper_all import scrape_and_store
from ..services.supabase_service import get_quotes_by_topic

router = APIRouter()

# État global du scraping
scraping_state = {
    "is_running": False,
    "topic": None,
    "progress": 0,
    "total": 0,
    "status": "idle",
    "should_stop": False,
    "current_page": 1,  # Page actuelle pour la reprise
    "last_progress": 0  # Dernière progression avant l'arrêt
}

# Tâche en cours
current_task = None

class ScrapingRequest(BaseModel):
    topic: str
    start_page: Optional[int] = 1  # Page de départ (pour la reprise)
    resume_progress: Optional[int] = 0  # Progression à reprendre

@router.post("/start")
async def start_scraping(request: ScrapingRequest, background_tasks: BackgroundTasks):
    global current_task
    
    if scraping_state["is_running"]:
        raise HTTPException(status_code=400, detail="Scraping déjà en cours")
    
    # Utiliser la progression existante si on reprend
    initial_progress = request.resume_progress if request.resume_progress > 0 else 0
    
    scraping_state.update({
        "is_running": True,
        "topic": request.topic,
        "progress": initial_progress,
        "total": 0,
        "status": "running",
        "should_stop": False,
        "current_page": request.start_page,
        "last_progress": initial_progress
    })
    
    # Créer et stocker la tâche asyncio
    current_task = asyncio.create_task(run_scraping(request.topic, request.start_page, initial_progress))
    
    message = f"Scraping démarré pour le sujet: {request.topic}"
    if request.start_page > 1:
        message = f"Scraping repris à la page {request.start_page} pour le sujet: {request.topic}"
    
    return {"message": message, "start_page": request.start_page}

@router.post("/stop")
async def stop_scraping():
    global current_task
    
    if not scraping_state["is_running"]:
        raise HTTPException(status_code=400, detail="Aucun scraping en cours")
    
    # Sauvegarder la progression avant l'arrêt
    scraping_state["last_progress"] = scraping_state["progress"]
    
    # Activer le flag d'arrêt
    scraping_state["should_stop"] = True
    scraping_state["status"] = "stopping"
    
    # Annuler la tâche si elle existe
    if current_task and not current_task.done():
        current_task.cancel()
        try:
            await current_task
        except asyncio.CancelledError:
            pass
    
    scraping_state.update({
        "is_running": False,
        "status": "stopped"
    })
    
    return {
        "message": "Scraping arrêté avec succès",
        "progress": scraping_state["progress"],
        "current_page": scraping_state["current_page"],
        "can_resume": True
    }

@router.get("/status")
async def get_status():
    return scraping_state

@router.get("/download/{topic}/{format}")
async def download_data(topic: str, format: str):
    if format not in ["csv", "json"]:
        raise HTTPException(status_code=400, detail="Format non supporté")
    
    quotes = get_quotes_by_topic(topic)
    
    if format == "json":
        return {"data": quotes, "filename": f"{topic}_quotes.json"}
    
    # CSV
    output = io.StringIO()
    if quotes:
        writer = csv.DictWriter(output, fieldnames=quotes[0].keys())
        writer.writeheader()
        writer.writerows(quotes)
    
    return {"data": output.getvalue(), "filename": f"{topic}_quotes.csv"}

async def run_scraping(topic: str, start_page: int = 1, initial_progress: int = 0):
    """Exécute le scraping de manière asynchrone"""
    try:
        # Appeler la fonction de scraping en mode async avec la page de départ
        await asyncio.to_thread(scrape_and_store, topic, scraping_state, start_page, initial_progress)
        
        if not scraping_state["should_stop"]:
            scraping_state.update({
                "is_running": False,
                "status": "completed"
            })
    except asyncio.CancelledError:
        scraping_state.update({
            "is_running": False,
            "status": "cancelled"
        })
        raise
    except Exception as e:
        scraping_state.update({
            "is_running": False,
            "status": f"error: {str(e)}"
        })