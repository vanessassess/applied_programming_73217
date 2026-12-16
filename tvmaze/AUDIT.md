# Publication audit: TVmaze API

The project was audited twice with the audit prompt from the assignment, using Claude Code from this folder. Both runs were read-only. Full reports: [Audit 1](../audit-evidence/tvmaze-audit-1.md), [Audit 2](../audit-evidence/tvmaze-audit-2.md).

## What was checked

- Git status, tracked, untracked and ignored files
- Secrets and credentials in tracked files and in this folder's Git history
- Personal or sensitive data in code, `favorites.db` and the screenshot (including metadata)
- `.gitignore` rules for local files (virtual environment, `__pycache__`, `.env`, Streamlit secrets)
- Dependencies in `requirements.txt` against the imports and the Python version stated in the README
- README coverage of the required sections
- The terms of the data source (TVmaze API documentation: licensing and rate limits)

## Issues found and decisions

| Finding | Type | Action needed? | Why | Fix |
|---------|------|----------------|-----|-----|
| README said Python 3.10, but pandas and Streamlit need 3.11 | Confirmed | Yes | The install would fail on 3.10 | README now says 3.11 or newer (`5605b36`) |
| TVmaze's CC BY-SA licence not mentioned | Improvement | Yes | Using the data requires attribution. The app already links back, but the README should say why | Licence line added (`5605b36`) |
| Committed example favourites not mentioned | Improvement | Yes | The README said the database is created automatically, which did not match the repository | Explained in Data persistence (`5605b36`) |
| No automatic retry when the rate limit is hit (HTTP 429) | Possible concern | Documented only | Unlikely thanks to caching, so a code change was not worth the extra complexity | Added to Limitations (`5605b36`) |
| Poster images visible in the screenshot | Possible concern | No | Low risk and common for documenting such an app | None |
| `favorites.db` contains two show names | Checked | No | Committed on purpose as example data, not sensitive | None |

## Re-check (Audit 2)

All fixes were confirmed. No secrets were found, the local `.venv/` and `__pycache__/` folders are ignored, and the README has all required sections without TODOs.

## Remaining limitations

- Setup was not tested on a clean machine or on Windows, and the API was not called during the audit.
- An audit that finds nothing does not prove the project is safe.
