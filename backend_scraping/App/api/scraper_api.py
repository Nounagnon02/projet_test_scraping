from fastapi import APIRouter, BackgroundTasks, HTTPException
from pydantic import BaseModel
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
    "should_stop": False  # Flag pour arrêter le scraping
}

# Tâche en cours
current_task = None

class ScrapingRequest(BaseModel):
    topic: str

@router.post("/start")
async def start_scraping(request: ScrapingRequest, background_tasks: BackgroundTasks):
    global current_task
    
    if scraping_state["is_running"]:
        raise HTTPException(status_code=400, detail="Scraping déjà en cours")
    
    scraping_state.update({
        "is_running": True,
        "topic": request.topic,
        "progress": 0,
        "total": 0,
        "status": "running",
        "should_stop": False
    })
    
    # Créer et stocker la tâche asyncio
    current_task = asyncio.create_task(run_scraping(request.topic))
    return {"message": f"Scraping démarré pour le sujet: {request.topic}"}

@router.post("/stop")
async def stop_scraping():
    global current_task
    
    if not scraping_state["is_running"]:
        raise HTTPException(status_code=400, detail="Aucun scraping en cours")
    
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
    
    return {"message": "Scraping arrêté avec succès"}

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

async def run_scraping(topic: str):
    """Exécute le scraping de manière asynchrone"""
    try:
        # Appeler la fonction de scraping en mode async
        await asyncio.to_thread(scrape_and_store, topic, scraping_state)
        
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