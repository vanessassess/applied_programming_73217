"""Small wrapper around the public TVmaze API (https://www.tvmaze.com/api).

No API key is needed for these endpoints.
"""

import re

import requests

BASE_URL = "https://api.tvmaze.com"


def _get(path, params=None):
    response = requests.get(BASE_URL + path, params=params, timeout=20)
    response.raise_for_status()
    return response.json()


def strip_html(text):
    """TVmaze summaries contain HTML tags like <p> and <b>; remove them."""
    return re.sub(r"<[^>]+>", "", text or "").strip()


def search_shows(query):
    """Return a list of shows matching the query (max. 10, chosen by TVmaze)."""
    return [result["show"] for result in _get("/search/shows", {"q": query})]


def get_show(show_id):
    """Return the details of one show."""
    return _get(f"/shows/{show_id}")


def get_episodes(show_id):
    """Return all episodes of one show."""
    return _get(f"/shows/{show_id}/episodes")


def get_show_index(pages=3):
    """Return the shows from the first pages of the TVmaze show index.

    The index is ordered by show ID (about 250 shows per page). It is used
    for the "popular shows" preview because TVmaze has no popularity endpoint.
    """
    shows = []
    for page in range(pages):
        shows.extend(_get("/shows", {"page": page}))
    return shows


def popular_shows(shows, genre=None, limit=12):
    """Sort shows by TVmaze's weight field, then rating; optionally filter by genre."""
    if genre:
        shows = [s for s in shows if genre in s["genres"]]

    def sort_key(show):
        rating = (show.get("rating") or {}).get("average") or 0
        return (show.get("weight") or 0, rating)

    return sorted(shows, key=sort_key, reverse=True)[:limit]
