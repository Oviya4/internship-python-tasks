# Web Scraper for Headlines & Quotes

A Python web scraper built with `requests` and `BeautifulSoup` that extracts public quotes, authors, and tags, cleans the text, and exports the first 20 records to `quotes.json`.

## Features
- Polite scraping with custom User-Agent, request timeout, and delay between pages
- Safe HTML parsing with `None` checks for missing elements
- Centralized CSS selectors for easy updates
- Clean JSON export (`quotes.json`)

## Setup
Install the required libraries:
```bash
pip install requests beautifulsoup4