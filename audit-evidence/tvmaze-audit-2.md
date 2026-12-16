# Audit 2 (re-check): TVmaze API

- **Date:** 2026-12-16
- **Run by:** Claude Code (Claude Opus 5.5), from the project folder `tvmaze/`
- **Prompt:** the same audit prompt as in Audit 1 (unchanged)
- **Mode:** read-only. No files modified, no project code executed, no commit or push.

## What was checked

The same checks as in Audit 1: Git status and tracked files, secrets (files and folder history), personal data, ignore rules, dependencies vs. README, and README sections. In addition, each finding from Audit 1 was checked again.

## Findings from Audit 1

| # | Finding (Audit 1) | Status | Evidence |
|---|-------------------|--------|----------|
| 1 | README claimed Python 3.10, but pandas and Streamlit need 3.11 | Fixed | `README.md` line 44 now says "Requires Python 3.11 or newer" (commit `5605b36`) |
| R1 | TVmaze's CC BY-SA licence not mentioned | Fixed | New "Licence" line under Data collection (commit `5605b36`) |
| R2 | Committed example favourites not mentioned | Fixed | Data persistence now explains the two example favourites (commit `5605b36`) |
| R3 | No retry on HTTP 429 not documented | Fixed | New line under Limitations (commit `5605b36`) |
| R4 | Poster images in the screenshot | Accepted, not changed | Low risk. The owner decided not to add a note. |

## 1. Issues to resolve before publishing

None confirmed.

## 2. Recommended improvements

- Add `tvmaze/AUDIT.md` (planned right after this audit).

## 3. Could not verify

- Setup on a clean machine or on Windows (no project code executed).
- Whether the API endpoints still answer as documented (not called during the audit).

## Result

- **Confirmed issues:** 0. **Possible concerns:** 1 accepted (posters in the screenshot).
- **Secrets found:** none (0 matches in tracked files, 0 in the folder's history).
- **Uncommitted or untracked files:** none. Only `.venv/` and `__pycache__/` exist locally, and both are ignored.
- **README:** all 7 required sections present, no TODOs left.

Finding no issues does not prove the project is safe.
