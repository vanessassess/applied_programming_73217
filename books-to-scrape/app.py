"""Streamlit app to browse the books stored in books.db.

Run:  streamlit run app.py
"""

import sqlite3
from pathlib import Path

import pandas as pd
import streamlit as st

# Always use the books.db next to this script, no matter where it is started from
DB_PATH = Path(__file__).parent / "books.db"


@st.cache_data
def load_books():
    con = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT * FROM books", con)
    con.close()
    df["in_stock"] = df["in_stock"].astype(bool)
    return df


st.set_page_config(page_title="Books to Scrape", page_icon="📚", layout="wide")
st.title("📚 Books to Scrape")

if not DB_PATH.exists():
    st.error("books.db not found. Run `python scraper.py` first.")
    st.stop()

books = load_books()

# --- Filters in the sidebar ---
st.sidebar.header("Filters")
search = st.sidebar.text_input("Search title")
categories = st.sidebar.multiselect("Category", sorted(books["category"].unique()))
min_rating = st.sidebar.slider("Minimum rating", 1, 5, 1)
max_price = float(books["price"].max())
price_range = st.sidebar.slider("Price (£)", 0.0, max_price, (0.0, max_price))

filtered = books[
    books["title"].str.contains(search, case=False, regex=False)
    & (books["rating"] >= min_rating)
    & books["price"].between(*price_range)
]
if categories:
    filtered = filtered[filtered["category"].isin(categories)]

# --- Summary ---
col1, col2, col3 = st.columns(3)
col1.metric("Books", len(filtered))
col2.metric("Average price", f"£{filtered['price'].mean():.2f}" if len(filtered) else "–")
col3.metric("Average rating", f"{filtered['rating'].mean():.1f} ★" if len(filtered) else "–")

# --- Table ---
st.dataframe(
    filtered[["title", "category", "price", "rating", "in_stock", "url"]],
    hide_index=True,
    width="stretch",
    column_config={
        "price": st.column_config.NumberColumn("Price", format="£%.2f"),
        "rating": st.column_config.NumberColumn("Rating", format="%d ★"),
        "in_stock": st.column_config.CheckboxColumn("In stock"),
        "url": st.column_config.LinkColumn("Link", display_text="Open"),
    },
)

# --- Chart ---
st.subheader("Books per category")
st.bar_chart(filtered["category"].value_counts())
