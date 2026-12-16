# TVmaze API

![Screenshot of the Streamlit app](screenshot.png)

## Purpose

A Streamlit web app that connects to the public [TVmaze API](https://www.tvmaze.com/api). The landing page shows a preview of popular shows that can be filtered by genre. You can search for TV shows, see details about a show (genres, status, network, rating, summary) and browse its episodes season by season. Shows can be saved as favourites, which are stored in a local SQLite database.

## Data collection

- **Source:** the public TVmaze REST API at `https://api.tvmaze.com`. These endpoints need no account or API key.
- **How:** `tvmaze_api.py` sends HTTP GET requests with the `requests` library and reads the JSON answers:
  - `GET /search/shows?q=<name>`: search shows by name (TVmaze returns up to 10 results),
  - `GET /shows/<id>`: details of one show,
  - `GET /shows/<id>/episodes`: all episodes of one show,
  - `GET /shows?page=<n>`: the TVmaze show index (about 250 shows per page, ordered by ID). The app loads the first 3 pages.
- **Popular shows:** TVmaze has no "most popular" endpoint. The app therefore takes the shows from the first 3 index pages and sorts them by the `weight` field that TVmaze returns for every show, and then by rating. The top 12 are shown. This is an approximation, not an official popularity ranking.
- **Genres:** the genre list is built from all genres that appear in those shows.
- Show summaries come as HTML (`<p>`, `<b>`), so the tags are removed before they are displayed.
- Answers are cached for one hour, the show index for one day (`st.cache_data`), so the app does not send the same request again on every click. This keeps the app fast and reduces the number of calls to the API, which has a rate limit (at least 20 calls every 10 seconds per IP address, according to TVmaze).
- **Licence:** according to the [TVmaze API documentation](https://www.tvmaze.com/api), use of the API is licensed under [CC BY-SA](https://creativecommons.org/licenses/by-sa/4.0/). Attribution is given by linking back to TVmaze: the app shows an **Open on TVmaze** link for every show.

## Data persistence

- **What:** the favourite shows: TVmaze show ID, name and the time it was added.
- **Where:** a SQLite file `favorites.db` in this folder. If it does not exist, it is created automatically the first time the app runs. The repository includes it with two example favourites; delete the file to start with an empty list.
- **Why:** favourites should still be there after the app is closed. SQLite is built into Python and needs no server. Only the ID and name are stored, because all other details can be loaded fresh from the API.
- All other data (search results, show details, episodes) is not stored, it is always loaded from the API.

## User interaction

Start the app (see Setup) and open the link shown in the terminal (usually http://localhost:8501).

1. The landing page shows **Popular shows**. Choose a **Genre** (e.g. Comedy) to see popular shows of that genre only, and click **Details** to open a show.
2. Or type a show name into the search box and press Enter, then pick a show from the **Results** dropdown. If a genre is selected, only results of that genre are listed.
3. Click **⭐ Add to favourites** to save it. It then appears in the sidebar, and clicking it there opens the show again. Use **Remove from favourites** to delete it.
4. Scroll down to **Episodes** and choose a season to see its episodes.
5. **Open on TVmaze** opens the show's page on tvmaze.com, **← Back to popular shows** returns to the landing page.

If the API cannot be reached (e.g. no internet), the app shows an error message.

## Setup

Requires Python 3.11 or newer (check with `python3 --version`) and an internet connection.

```bash
cd tvmaze
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

No configuration or API keys are needed.

## Learning

In this project I learned how to use a REST API with JSON answers. When deciding on the features to be included in my application I wanted to add an overview of most popular shows on my landing page. But the API has no "popular shows" endpoint, so popularity had to be approximated with the weight field and ratings. Clicking a favourite was also at risk of being overwritten by the search dropdown (solved with on_change). I identified and overcame those obstacles and could finalize my webpage with all features originally planned.

## Limitations and assistance

- The search only shows the top 10 results that TVmaze returns.
- "Popular" is based only on the first 3 pages of the show index (mostly older shows with low IDs) and on TVmaze's `weight` field, whose exact calculation is not documented in the app. Newer shows can be missing from the preview.
- Favourites are stored locally per computer; there are no user accounts.
- Only a few show fields are displayed (no cast, crew or images of episodes).
- If TVmaze's rate limit is reached (HTTP 429), the app shows an error message instead of retrying automatically. Because answers are cached, this is unlikely in normal use.
- **Assistance:** the code and this README were written with help from Claude Code (Anthropic's AI coding assistant).
