import json
import time
from pathlib import Path
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://quotes.toscrape.com/page/{}/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; InternshipScraper/1.0)"
}
SELECTORS = {
    "item": "div.quote",
    "text": "span.text",
    "author": "small.author",
    "tags": "div.tags a.tag",
}


def fetch_html(url):
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        return response.text
    except requests.RequestException as exc:
        print(f"Request failed for {url}: {exc}")
        return None


def parse_quotes(html):
    soup = BeautifulSoup(html, "html.parser")
    items = soup.select(SELECTORS["item"])
    results = []

    for item in items:
        text_el = item.select_one(SELECTORS["text"])
        author_el = item.select_one(SELECTORS["author"])
        tag_els = item.select(SELECTORS["tags"])

        if not text_el or not author_el:
            continue

        quote_text = text_el.get_text(strip=True).strip("“”\"")
        author_text = author_el.get_text(strip=True)
        tags = [t.get_text(strip=True) for t in tag_els if t.get_text(strip=True)]

        results.append({
            "quote": quote_text,
            "author": author_text,
            "tags": tags,
        })

    return results


def main():
    all_quotes = []

    # Scrape first 2 pages to collect 20 quotes
    for page in range(1, 3):
        url = BASE_URL.format(page)
        print(f"Fetching {url}...")
        html = fetch_html(url)
        if not html:
            break

        all_quotes.extend(parse_quotes(html))
        time.sleep(1)  # Polite delay between requests

    first_twenty = all_quotes[:20]

    output_path = Path("quotes.json")
    with output_path.open("w", encoding="utf-8") as f:
        json.dump(first_twenty, f, indent=2, ensure_ascii=False)

    print(f"Done! Saved {len(first_twenty)} records to {output_path}")


if __name__ == "__main__":
    main()