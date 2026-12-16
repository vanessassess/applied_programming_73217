# Audit 1: TVmaze API

- **Date:** 2026-12-16
- **Run by:** Claude Code (Claude Opus 5.5), from the project folder `tvmaze/`
- **Prompt:** the audit prompt from the assignment's submission guidelines (unchanged)
- **Mode:** read-only. No files modified, no project code executed, no commit or push.

## What was checked

| Area | How |
|------|-----|
| Git status and tracked files | `git status`, `git ls-files`, `git status --ignored` |
| Secrets and credentials | Pattern search (api key, secret, token, password, bearer, private key) in all tracked text files and in the Git history of the folder; values would not have been printed |
| Personal or sensitive data | Search for e-mail addresses, local paths and user names; contents of `favorites.db`; screenshot pixels and embedded metadata |
| Excluded files | Files on disk vs. tracked files, and `git check-ignore` tests for typical local files |
| Dependencies and setup | `requirements.txt` vs. the imports; Python versions required by the pinned packages (`Requires-Python` in their metadata) vs. the README |
| README | Required sections: purpose, data collection, persistence, user interaction, setup, learning, limitations |
| Terms of the data source | TVmaze's public API documentation page (https://www.tvmaze.com/api), sections "Rate Limiting" and "Licensing" |

## 1. Issues to resolve before publishing

**Confirmed**

1. **Wrong minimum Python version in the README**: `tvmaze/README.md`, line 43, says "Requires Python 3.10 or newer", but the pinned `pandas==3.1.2` and `streamlit==1.68.0` require Python 3.11 or newer. With Python 3.10, the install would fail.

## 2. Recommended improvements

1. **Mention the TVmaze data licence**: TVmaze's API page states that use of the API is licensed under CC BY-SA, and that linking back to TVmaze satisfies the attribution. The app already links to each show's TVmaze page ("Open on TVmaze") and the README links to the API, but neither names the licence. Add one line to the README (and optionally a "Data: TVmaze" note in the app).
2. **README does not mention the committed example favourites**: `tvmaze/README.md`, line 25, says `favorites.db` "is created automatically the first time the app runs". The repository includes a `favorites.db` with two example favourites, which is not mentioned. Either say so in the README or reset the database. *(Documentation mismatch, not a security problem.)*
3. **Rate limiting**: TVmaze allows at least 20 calls every 10 seconds per IP and recommends retrying after HTTP 429 responses. The app caches answers and makes few calls, but shows an error instead of retrying. Mention this under Limitations. *(Possible concern, low risk.)*
4. **Images in the screenshot**: `tvmaze/screenshot.png` shows show posters served by TVmaze. This is common for documenting such an app, but the posters belong to their rights holders. *(Possible concern, low risk.)*

## 3. Steps to resolve each issue

| Issue | Steps |
|-------|-------|
| 1. Python version | Change line 43 to "Requires Python 3.11 or newer and an internet connection." |
| Improvement 1 | Under Data collection, add: "Data from TVmaze, licensed under CC BY-SA; the app links back to TVmaze for each show." |
| Improvement 2 | Add to Data persistence: "The repository contains two example favourites; delete `favorites.db` to start empty." |
| Improvement 3 | Add to Limitations: no automatic retry if TVmaze's rate limit is hit (HTTP 429). |
| Improvement 4 | Optional: note in the README that poster images belong to their rights holders and are provided through TVmaze. |

## 4. Could not verify

- Whether the setup works on Windows or on a clean machine: no project code was executed.
- Whether the API endpoints and their answers stay as documented. They were not called during the audit, only TVmaze's documentation page was read.
- The rest of the Git history outside this folder: only the history of `tvmaze/` was searched.

## Result

- **Confirmed issues:** 1 (wrong Python version).
- **Recommended improvements:** 4 (licence note, example favourites, rate-limit note, poster images).
- **Secrets or credentials found:** none.
- **Personal data:** `favorites.db` contains two TV show names (`Game of Thrones`, `Peaky Blinders`). The owner chose to commit them, and they are not sensitive. The screenshot's metadata only contains its size and the word "Screenshot".
- **Files that should not be tracked:** none. `.venv/` and `__pycache__/` exist locally but are ignored.

Finding no secrets does not prove the project is safe.
