# 🤖 RPA Book Scraper Bot

A beginner-friendly **Robotic Process Automation (RPA)** bot written in Python.

It opens a real web browser, navigates an online book catalog, reads each
book's details, and saves the results to **Excel** and **CSV** — automating a
task that would be tedious to do by hand.

> Built as a first RPA project. No prior automation experience needed.

---

## What it does

1. Launches a browser using [Playwright](https://playwright.dev/python/).
2. Visits [books.toscrape.com](https://books.toscrape.com) — a website made
   for practicing scraping/automation, so it never blocks you.
3. Extracts each book's **title, price, rating, and availability**.
4. Clicks through multiple pages automatically.
5. Exports everything to `output/books.xlsx` and `output/books.csv`.

---

## Tech stack

| Tool | Why |
|------|-----|
| **Python** | The language the bot is written in |
| **Playwright** | Controls the browser (clicks, navigation, reading the page) |
| **openpyxl** | Creates the Excel file |

---

## Setup

You need **Python 3.9+** installed.

```bash
# 1. Install the Python libraries
pip install -r requirements.txt

# 2. Download the browser Playwright uses (one-time step)
playwright install chromium
```

## Run it

```bash
python bot.py
```

A browser window opens and you can watch the bot work. When it finishes,
look inside the **`output/`** folder for your `books.xlsx` and `books.csv`.

> Tip: set `HEADLESS = True` at the top of `bot.py` to run it invisibly
> (faster, no window).

---

## Configuration

All settings live at the top of `bot.py`:

| Setting | Meaning |
|---------|---------|
| `PAGES_TO_SCRAPE` | How many catalog pages to read |
| `HEADLESS` | `False` to watch the browser, `True` to hide it |
| `START_URL` | The page the bot starts from |

---

## Project structure

```
rpa-book-scraper/
├── bot.py             # the bot (start here — it's fully commented)
├── requirements.txt   # the libraries it needs
├── .gitignore
├── output/            # generated Excel & CSV land here
└── README.md
```

---

## License

MIT — free to use and learn from.
