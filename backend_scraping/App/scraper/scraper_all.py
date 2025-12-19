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

def scrape_and_store(topic="motivational", state=None):
    """
    Scrape quotes from brainyquote.com and store them in Supabase
    
    Args:
        topic: The topic to scrape quotes for
        state: Optional state dictionary for progress tracking and cancellation
    """
    url = f"https://www.brainyquote.com/topics/{topic}-quotes"
    logger.info(f"Démarrage du scraping pour le sujet: {topic}")
    logger.info(f"URL cible: {url}")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = context.new_page()
        
        try:
            page.goto(url, timeout=60000, wait_until="networkidle")
        except Exception as e:
            logger.warning(f"Timeout réseau, continuation: {e}")
            time.sleep(2)
        
        # Check if we're still on Cloudflare challenge page
        title = page.title()
        logger.info(f"Titre de la page: {title}")
        
        if "Just a moment" in title or "Cloudflare" in page.content():
            logger.error("Défi Cloudflare détecté")
            context.close()
            browser.close()
            return
        
        # Try to wait for grid-item, if not found try alternatives
        try:
            page.wait_for_selector(".grid-item", timeout=10000)
        except Exception:
            logger.warning("Sélecteur '.grid-item' non trouvé, essai d'alternatives...")
            try:
                page.wait_for_selector("div.grid", timeout=10000)
            except Exception:
                logger.warning("Aucun sélecteur commun trouvé")
        
        logger.info(f"URL de la page: {page.url}")

        quotes_elements = page.query_selector_all(".grid-item")
        if not quotes_elements:
            logger.warning("Aucun élément '.grid-item' trouvé, essai d'alternatives...")
            quotes_elements = page.query_selector_all("div.grid > div")
        
        total_quotes = len(quotes_elements)
        logger.info(f"Trouvé {total_quotes} éléments de citation")
        
        # Mettre à jour le total si state est fourni
        if state:
            state["total"] = total_quotes

        for i, quote in enumerate(quotes_elements, 1):
            # Vérifier si on doit arrêter
            if state and state.get("should_stop", False):
                logger.info(f"Arrêt demandé après {i-1} citations")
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

                    logger.info(f"Citation {i}/{total_quotes}: {author}")
                    
                    # Upload image si existe
                    if image_url:
                        filename = f"{uuid.uuid4()}.jpg"
                        public_image_url = upload_image(image_url, topic, filename)
                    else:
                        public_image_url = ""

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
                    logger.info(f"Citation {i} insérée avec succès")
                    
                    # Mettre à jour la progression
                    if state:
                        state["progress"] = i
                    
            except Exception as e:
                logger.error(f"Erreur lors du traitement de la citation {i}: {e}")
                continue

        context.close()
        browser.close()
        logger.info(f"Scraping terminé pour {topic}. {total_quotes} citations traitées.")

if __name__ == "__main__":
    scrape_and_store("motivational")
    print("Scraping et stockage terminés !")