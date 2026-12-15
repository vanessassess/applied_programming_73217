"""Streamlit app to search TV shows with the TVmaze API and keep favourites.

Run:  streamlit run app.py
"""

import pandas as pd
import requests
import streamlit as st

import favorites
import tvmaze_api


# Cache API answers so the same request is not sent again and again
@st.cache_data(ttl=3600)
def search_shows(query):
    return tvmaze_api.search_shows(query)


@st.cache_data(ttl=3600)
def get_show(show_id):
    return tvmaze_api.get_show(show_id)


@st.cache_data(ttl=3600)
def get_episodes(show_id):
    return tvmaze_api.get_episodes(show_id)


@st.cache_data(ttl=24 * 3600)  # the show index changes rarely, so cache it for a day
def get_show_index():
    return tvmaze_api.get_show_index()


def year(show):
    return (show.get("premiered") or "????")[:4]


def open_show(show_id):
    st.session_state["show_id"] = show_id


def close_show():
    st.session_state["show_id"] = None
    st.session_state["choice"] = None


def show_popular(shows, genre):
    """Landing page: a grid of popular shows (optionally of one genre)."""
    st.subheader(f"Popular {genre} shows" if genre else "Popular shows")
    columns = st.columns(4)
    for i, show in enumerate(tvmaze_api.popular_shows(shows, genre)):
        with columns[i % 4]:
            if show.get("image"):
                st.image(show["image"]["medium"], width="stretch")
            rating = (show.get("rating") or {}).get("average") or "–"
            st.markdown(f"**{show['name']}** ({year(show)})  \n⭐ {rating}")
            st.button("Details", key=f"pop-{show['id']}", on_click=open_show, args=(show["id"],))


def show_details(show_id):
    """Details page of one show, including its episodes."""
    show = get_show(show_id)
    st.button("← Back to popular shows", on_click=close_show)
    left, right = st.columns([1, 3])
    if show.get("image"):
        left.image(show["image"]["medium"])
    with right:
        st.header(f"{show['name']} ({year(show)})")
        network = (show.get("network") or show.get("webChannel") or {}).get("name", "–")
        rating = (show.get("rating") or {}).get("average") or "–"
        st.write(
            f"**Genres:** {', '.join(show['genres']) or '–'}  \n"
            f"**Status:** {show['status']}  \n"
            f"**Network:** {network}  \n"
            f"**Rating:** {rating}"
        )
        st.write(tvmaze_api.strip_html(show.get("summary")))
        st.link_button("Open on TVmaze", show["url"])

        if favorites.is_favorite(show_id):
            if st.button("Remove from favourites"):
                favorites.remove_favorite(show_id)
                st.rerun()
        elif st.button("⭐ Add to favourites"):
            favorites.add_favorite(show_id, show["name"])
            st.rerun()

    episodes = pd.DataFrame(get_episodes(show_id))
    if episodes.empty:
        st.info("No episodes listed.")
        return
    st.subheader(f"Episodes ({len(episodes)})")
    season = st.selectbox("Season", sorted(episodes["season"].unique()))
    in_season = episodes[episodes["season"] == season].copy()
    in_season["rating"] = in_season["rating"].apply(lambda r: (r or {}).get("average"))
    st.dataframe(
        in_season[["number", "name", "airdate", "runtime", "rating"]],
        hide_index=True,
        width="stretch",
    )


st.set_page_config(page_title="TVmaze Explorer", page_icon="📺", layout="wide")
st.title("📺 TVmaze Explorer")

# --- Sidebar: favourites stored in SQLite ---
st.sidebar.header("⭐ Favourites")
saved = favorites.list_favorites()
if not saved:
    st.sidebar.caption("No favourites yet.")
for show_id, name in saved:
    st.sidebar.button(name, key=f"fav-{show_id}", on_click=open_show, args=(show_id,))

try:
    index = get_show_index()
    all_genres = sorted({g for show in index for g in show["genres"]})

    # --- Search and genre filter ---
    col_search, col_genre = st.columns([3, 1])
    query = col_search.text_input("Search for a TV show", placeholder="e.g. Friends")
    genre = col_genre.selectbox("Genre", all_genres, index=None, placeholder="All genres")

    if query:
        results = search_shows(query)
        if genre:
            results = [s for s in results if genre in s["genres"]]
        if not results:
            st.info("No shows found." + (f" (Genre filter: {genre})" if genre else ""))
        else:
            labels = {s["id"]: f"{s['name']} ({year(s)})" for s in results}
            # on_change (instead of checking the value on every run) so that
            # clicking a favourite in the sidebar is not overwritten by this box
            st.selectbox(
                "Results", list(labels), format_func=labels.get, index=None,
                placeholder="Choose a show", key="choice",
                on_change=lambda: open_show(st.session_state["choice"]),
            )

    st.divider()
    if st.session_state.get("show_id"):
        show_details(st.session_state["show_id"])
    else:
        show_popular(index, genre)
except requests.RequestException as error:
    st.error(f"Could not reach the TVmaze API: {error}")
