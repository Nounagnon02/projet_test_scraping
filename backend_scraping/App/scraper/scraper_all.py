import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.supabase_service import insert_quote
from services.storage_service import upload_image
from logger.logger import setup_logger

from playwright.sync_api import sync_playwright
import uuid
import time

# Configuration du logger
logger = setup_logger("scraper")

def scrape_and_store(topic="motivational", state=None, start_page=1, initial_progress=0):
    """
    Scrape quotes from brainyquote.com and store them in Supabase
    
    Args:
        topic: The topic to scrape quotes for
        state: Optional state dictionary for progress tracking and cancellation
        start_page: Page number to start scraping from
        initial_progress: Initial progress count (from previous runs)
    """
    logger.info(f"Démarrage du scraping pour le sujet: {topic} (Page: {start_page})")
    
    current_page_num = start_page
    total_global_progress = initial_progress

    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            args=[
                '--no-sandbox',
                '--disable-setuid-sandbox',
                '--disable-dev-shm-usage',
                '--disable-gpu',
                '--no-first-run',
                '--no-zygote',
                '--single-process'
            ]
        )
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = context.new_page()
        
        while True:
            # Vérifier l'arrêt avant de commencer une nouvelle page
            if state and state.get("should_stop", False):
                logger.info("Arrêt demandé avant le chargement de la page")
                break

            # Construction de l'URL avec pagination
            if current_page_num == 1:
                url = f"https://www.brainyquote.com/topics/{topic}-quotes"
            else:
                url = f"https://www.brainyquote.com/topics/{topic}-quotes_{current_page_num}"
                
            logger.info(f"Navigation vers la page {current_page_num}: {url}")
            
            # Mise à jour de la page actuelle dans l'état
            if state:
                state["current_page"] = current_page_num
            
            try:
                page.goto(url, timeout=60000, wait_until="domcontentloaded") # domcontentloaded est plus rapide
                # Petit délai pour laisser le JS s'hydrater si nécessaire
                time.sleep(2)
            except Exception as e:
                logger.warning(f"Erreur chargement page {current_page_num}, arrêt: {e}")
                break
            
            # Check Cloudflare
            if "Just a moment" in page.title() or "Cloudflare" in page.content():
                logger.error("Défi Cloudflare détecté")
                break
            
            # Récupérer les citations
            quotes_elements = page.query_selector_all(".grid-item")
            
            # Fallback sélecteurs
            if not quotes_elements:
                quotes_elements = page.query_selector_all("div.grid > div")
            
            if not quotes_elements:
                logger.info(f"Aucune citation trouvée sur la page {current_page_num}. Fin du scraping.")
                break
                
            page_quotes_count = len(quotes_elements)
            logger.info(f"Page {current_page_num}: {page_quotes_count} citations trouvées")
            
            # Traitement des citations de la page
            for i, quote in enumerate(quotes_elements, 1):
                # Vérifier si on doit arrêter
                if state and state.get("should_stop", False):
                    logger.info(f"Arrêt demandé pendant le traitement de la page {current_page_num}")
                    break
                    
                try:
                    text_elem = quote.query_selector("a.b-qt")
                    author_elem = quote.query_selector("a.bq-aut")
                    link_elem = quote.query_selector("a.b-qt")
                    image_elem = quote.query_selector("img")

                    if text_elem and author_elem:
                        text = text_elem.inner_text()
                        author = author_elem.inner_text()
                        link = link_elem.get_attribute("href") if link_elem else ""
                        image_url = image_elem.get_attribute("src") if image_elem else ""

                        # Convert relative URLs to absolute URLs
                        if image_url and not image_url.startswith("http"):
                            image_url = f"https://www.brainyquote.com{image_url}"
                        
                        # Upload image si existe
                        public_image_url = ""
                        if image_url:
                            # Petit check pour ne pas re-télécharger si déjà fait (optimisation simple)
                            filename = f"{uuid.uuid4()}.jpg"
                            # public_image_url = upload_image(image_url, topic, filename) 
                            # Commenté pour vitesse si besoin, mais on laisse actif par défaut
                            try:
                                public_image_url = upload_image(image_url, topic, filename)
                            except Exception as e:
                                logger.warning(f"Erreur upload image: {e}")

                        # Construire dict
                        quote_dict = {
                            "topic": topic,
                            "text": text,
                            "author": author,
                            "quote_link": f"https://www.brainyquote.com{link}",
                            "image_url": public_image_url
                        }

                        # Insérer dans Supabase
                        insert_quote(quote_dict)
                        
                        # Mettre à jour la progression globale
                        total_global_progress += 1
                        if state:
                            state["progress"] = total_global_progress
                            state["total"] = total_global_progress # On met à jour le total au fur et à mesure car on ne connait pas le vrai total

                except Exception as e:
                    logger.error(f"Erreur citation: {e}")
                    continue
            
            # Fin de la boucle for (citations) - Vérifier arrêt
            if state and state.get("should_stop", False):
                break
                
            # Passer à la page suivante
            current_page_num += 1
            # Petit délai entre les pages pour être gentil
            time.sleep(1)

        context.close()
        browser.close()
        logger.info(f"Scraping terminé. Total: {total_global_progress} citations.")

if __name__ == "__main__":
    scrape_and_store("motivational")
    print("Scraping terminé !")

if __name__ == "__main__":
    scrape_and_store("motivational")
    print("Scraping et stockage terminés !")