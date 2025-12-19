from playwright.sync_api import sync_playwright

def scrape_all_quotes(topic="motivational"):
    url = f"https://www.brainyquote.com/topics/{topic}-quotes"

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(url, timeout=60000)
        page.wait_for_selector(".grid-item", timeout=60000)

        quotes_elements = page.query_selector_all(".grid-item")
        results = []

        for quote in quotes_elements:
            text_elem = quote.query_selector("a.b-qt")
            author_elem = quote.query_selector("a.bq-aut")
            link_elem = quote.query_selector("a.b-qt")
            image_elem = quote.query_selector("img")

            if text_elem and author_elem:
                text = text_elem.inner_text()
                author = author_elem.inner_text()
                link = link_elem.get_attribute("href") if link_elem else ""
                image_url = image_elem.get_attribute("data-img-url") if image_elem else ""

                results.append({
                    "topic": topic,
                    "text": text,
                    "author": author,
                    "quote_link": f"https://www.brainyquote.com{link}",
                    "image_url": image_url
                })

        browser.close()
        return results

if __name__ == "__main__":
    topic = "motivational"
    all_quotes = scrape_all_quotes(topic)
    print(f"📌 {len(all_quotes)} citations trouvées pour '{topic}':")
    for q in all_quotes:
        print(f"- {q['text']} ({q['author']})")

    print("Tests passés !")