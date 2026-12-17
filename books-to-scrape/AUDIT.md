# Publication audit: Books to Scrape

The project was audited twice with the audit prompt from the assignment, using Claude Code from this folder. Both runs were read-only. Full reports: [Audit 1](../audit-evidence/books-to-scrape-audit-1.md), [Audit 2](../audit-evidence/books-to-scrape-audit-2.md).

## What was checked

- Git status, tracked, untracked and ignored files
- Secrets and credentials in tracked files and in this folder's Git history
- Personal or sensitive data in code, the database (`books.db`) and the screenshot (including metadata)
- `.gitignore` rules for local files (virtual environment, caches, `.env`, Streamlit secrets)
- Dependencies in `requirements.txt` against the imports and the Python version stated in the README
- README coverage of purpose, data collection, persistence, user interaction, setup, learning and limitations

## Issues found and decisions

| Finding | Type | Action needed? | Why | Fix |
|---------|------|----------------|-----|-----|
| README said Python 3.10, but pandas 3.1.2 and Streamlit 1.68.0 need 3.11 | Confirmed | Yes | The install would fail for anyone on Python 3.10, so the setup was not reproducible | README now says 3.11 or newer (`6c130c7`) |
| Learning section was a placeholder | Confirmed | Yes | Required by the assignment | Written by the owner (`a282b72`) |
| Assistance did not list other sources | Confirmed | Yes | Required by the assignment | Completed (`a282b72`) |
| `.streamlit/secrets.toml` not ignored | Possible concern | Yes | Not used today, but it is Streamlit's standard place for secrets. Ignoring it costs nothing and prevents a future leak | Added `**/.streamlit/secrets.toml` to `.gitignore` (`6c130c7`) |
| `books.db` is tracked | Checked | No | Committed on purpose, so the app can be tried without scraping first. It only contains public book data | None |

## Re-check (Audit 2)

All fixes were confirmed. No secrets or personal data were found, no files are tracked that should be ignored, and the README has all required sections without TODOs.

## Remaining limitations

- Setup was not tested on a clean machine or on Windows, because the audit does not run project code.
- The website's terms for scraping were not re-checked. books.toscrape.com describes itself as a site for practising scraping.
- An audit that finds nothing does not prove the project is safe.
