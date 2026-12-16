# Books to Scrape

![Screenshot of the Streamlit app](screenshot.png)

## Purpose

A small Python project that collects data on all books from the practice website [books.toscrape.com](https://books.toscrape.com), stores it in a SQLite database and lets you browse and filter the books in a Streamlit web app.

## Data collection

- **Source:** [books.toscrape.com](https://books.toscrape.com), a website built for practising web scraping. It needs no login or API key.
- **How:** `scraper.py` uses `requests` to download the HTML pages and `BeautifulSoup` to read them.
  1. Read the list of 50 categories from the sidebar on the home page.
  2. For each category, go through every page (following the "next" button) and read each book card.
  3. For each book, store title, category, price, star rating, availability, link and image link.
- The scraper waits 0.2 seconds between requests so it does not overload the site.
- Going through categories (instead of the main catalogue) means each book gets its category without having to open every single book page.

## Data persistence

- **What:** one table `books` with the columns `id, title, category, price, rating, in_stock, url, image_url`.
- **Where:** a SQLite file `books.db` in this folder.
- **Why SQLite:** it is built into Python, needs no server and is a single file. The file is committed to the repository so the app can be tried without running the scraper first.
- Each scraper run drops and recreates the table, so the data is always a fresh copy and there are no duplicates.

## User interaction

Start the app (see Setup) and open the link shown in the terminal (usually http://localhost:8501). In the sidebar you can:

- search for a title,
- select one or more categories,
- set a minimum star rating,
- set a price range.

The page shows the number of matching books, average price and rating, a table of the books (with a link to each book page) and a bar chart of books per category.

## Setup

Requires Python 3.11 or newer (check with `python3 --version`).

```bash
cd books-to-scrape
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Optional, to refresh the data (takes about a minute):

```bash
python scraper.py
```

Start the app:

```bash
streamlit run app.py
```

No configuration or API keys are needed.

## Learning

In this project I learned how to scrape data and organise the output in a structured database. A challenge I faced during the testing was that the streamlit run app.py didn't work at first. The database path depended on the folder the app was started from, and the virtual environment had to be activated first. Also, my README file claimed the wrong Python version, which had to be corrected. To solve these challenges the app now looks for the database next to the script and the README explains how to activate the virtual environment.

## Limitations and assistance

- Only the information on the category pages is stored. Details such as the description, UPC or exact stock count (only on each book's own page) are not collected.
- The scraper depends on the current HTML structure of the website. If the site changes, the CSS selectors need to be updated.
- There is no incremental update: each run replaces all data.
- **Assistance:** the code and this README were written with help from Claude Code (Anthropic's AI coding assistant).
