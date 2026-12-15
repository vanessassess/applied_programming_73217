"""Scrape all books from https://books.toscrape.com and store them in SQLite.

Run:  python scraper.py
"""

import sqlite3
from pathlib import Path
import time
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://books.toscrape.com/index.html"
# Always use the books.db next to this script, no matter where it is started from
DB_PATH = Path(__file__).parent / "books.db"
DELAY_SECONDS = 0.2  # small pause between requests to be polite to the site

RATINGS = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def get_soup(url):
    """Download a page and return it as a BeautifulSoup object."""
    response = requests.get(url, timeout=20)
    response.raise_for_status()
    response.encoding = "utf-8"  # otherwise the £ sign is decoded wrongly
    time.sleep(DELAY_SECONDS)
    return BeautifulSoup(response.text, "html.parser")


def get_categories():
    """Return a list of (category name, category URL) from the sidebar."""
    soup = get_soup(BASE_URL)
    links = soup.select("div.side_categories ul li ul li a")
    return [(a.get_text(strip=True), urljoin(BASE_URL, a["href"])) for a in links]


def parse_book(article, page_url, category):
    """Turn one <article class="product_pod"> into a dictionary."""
    link = article.select_one("h3 a")
    rating_word = article.select_one("p.star-rating")["class"][1]
    price_text = article.select_one("p.price_color").get_text(strip=True)
    availability = article.select_one("p.availability").get_text(strip=True)
    return {
        "title": link["title"],
        "category": category,
        "price": float(price_text.replace("£", "")),
        "rating": RATINGS[rating_word],
        "in_stock": availability == "In stock",
        "url": urljoin(page_url, link["href"]),
        "image_url": urljoin(page_url, article.select_one("img")["src"]),
    }


def scrape_category(name, url):
    """Scrape every page of one category and return a list of books."""
    books = []
    while url:
        soup = get_soup(url)
        for article in soup.select("article.product_pod"):
            books.append(parse_book(article, url, name))
        next_link = soup.select_one("li.next a")
        url = urljoin(url, next_link["href"]) if next_link else None
    return books


def save_books(books):
    """Replace the books table with a fresh copy of the scraped data."""
    con = sqlite3.connect(DB_PATH)
    con.execute("DROP TABLE IF EXISTS books")
    con.execute(
        """CREATE TABLE books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            category TEXT NOT NULL,
            price REAL NOT NULL,
            rating INTEGER NOT NULL,
            in_stock INTEGER NOT NULL,
            url TEXT NOT NULL,
            image_url TEXT NOT NULL
        )"""
    )
    con.executemany(
        """INSERT INTO books (title, category, price, rating, in_stock, url, image_url)
           VALUES (:title, :category, :price, :rating, :in_stock, :url, :image_url)""",
        books,
    )
    con.commit()
    con.close()


def main():
    all_books = []
    categories = get_categories()
    for i, (name, url) in enumerate(categories, start=1):
        books = scrape_category(name, url)
        all_books.extend(books)
        print(f"[{i}/{len(categories)}] {name}: {len(books)} books")
    save_books(all_books)
    print(f"Saved {len(all_books)} books to {DB_PATH.name}")


if __name__ == "__main__":
    main()
