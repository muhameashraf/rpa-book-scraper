"""
RPA Book Scraper Bot
====================

A simple Robotic Process Automation (RPA) bot.

What it does, step by step (just like a human would):
  1. Opens a web browser.
  2. Goes to an online book catalog (a free practice website).
  3. Reads each book's title, price, rating, and stock status.
  4. Moves to the next page and repeats.
  5. Saves everything into an Excel file and a CSV file.

This is a great first RPA project: it touches the three core skills
of automation -> controlling a browser, extracting data, and exporting it.

Run it with:   python bot.py
"""

import csv
import logging
from pathlib import Path

from openpyxl import Workbook
from playwright.sync_api import sync_playwright


# ---------------------------------------------------------------------------
# CONFIG  -- change these values to control the bot
# ---------------------------------------------------------------------------
START_URL = "https://books.toscrape.com/catalogue/page-1.html"
PAGES_TO_SCRAPE = 3          # how many catalog pages to read
HEADLESS = False             # False = watch the browser work, True = run hidden
OUTPUT_DIR = Path("output")  # where the result files are saved


# ---------------------------------------------------------------------------
# LOGGING  -- prints clear messages so you can follow what the bot is doing
# ---------------------------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger("bot")


def scrape_books():
    """Open a browser, walk through the pages, and collect book records."""
    books = []

    # sync_playwright() starts the automation engine.
    with sync_playwright() as p:
        log.info("Launching browser...")
        browser = p.chromium.launch(headless=HEADLESS)
        page = browser.new_page()

        log.info("Opening %s", START_URL)
        page.goto(START_URL)

        for page_number in range(1, PAGES_TO_SCRAPE + 1):
            log.info("Reading page %d ...", page_number)

            # Each book on the page is one <article class="product_pod">.
            cards = page.locator("article.product_pod")
            count = cards.count()

            for i in range(count):
                card = cards.nth(i)
                book = {
                    # The title is stored in the link's "title" attribute.
                    "title": card.locator("h3 a").get_attribute("title"),
                    "price": card.locator("p.price_color").inner_text().strip(),
                    # The rating is a CSS class, e.g. "star-rating Three".
                    "rating": card.locator("p.star-rating").get_attribute("class")
                    .replace("star-rating", "").strip(),
                    "availability": card.locator("p.instock.availability")
                    .inner_text().strip(),
                }
                books.append(book)

            log.info("  -> found %d books on this page", count)

            # Find the "next" button. If it is gone, we have reached the end.
            next_button = page.locator("li.next a")
            if next_button.count() == 0:
                log.info("No more pages. Stopping.")
                break
            next_button.click()

        log.info("Closing browser.")
        browser.close()

    return books


def save_to_csv(books, path):
    """Write the collected books to a CSV file."""
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["title", "price", "rating", "availability"])
        writer.writeheader()
        writer.writerows(books)
    log.info("Saved CSV  -> %s", path)


def save_to_excel(books, path):
    """Write the collected books to an Excel (.xlsx) file."""
    wb = Workbook()
    ws = wb.active
    ws.title = "Books"
    ws.append(["Title", "Price", "Rating", "Availability"])  # header row
    for book in books:
        ws.append([book["title"], book["price"], book["rating"], book["availability"]])
    wb.save(path)
    log.info("Saved Excel -> %s", path)


def main():
    OUTPUT_DIR.mkdir(exist_ok=True)

    books = scrape_books()
    log.info("Total books collected: %d", len(books))

    save_to_csv(books, OUTPUT_DIR / "books.csv")
    save_to_excel(books, OUTPUT_DIR / "books.xlsx")

    log.info("Done! Check the 'output' folder for your files.")


if __name__ == "__main__":
    main()
