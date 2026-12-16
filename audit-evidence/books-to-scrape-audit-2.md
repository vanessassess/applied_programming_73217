# Audit 2 (re-check): Books to Scrape

- **Date:** 2026-12-16
- **Run by:** Claude Code (Claude Opus 5.5), from the project folder `books-to-scrape/`
- **Prompt:** the same audit prompt as in Audit 1 (unchanged)
- **Mode:** read-only. No files modified, no project code executed, no commit or push.

## What was checked

The same checks as in Audit 1: Git status and tracked files, secrets (files and folder history), personal data, ignore rules, dependencies vs. README, and README sections. In addition, each finding from Audit 1 was checked again.

## Findings from Audit 1

| # | Finding (Audit 1) | Status | Evidence |
|---|-------------------|--------|----------|
| 1 | README claimed Python 3.10, but pandas and Streamlit need 3.11 | Fixed | `README.md` line 39 now says "Requires Python 3.11 or newer" (commit `6c130c7`) |
| 2 | Learning section was a TODO | Fixed | Written by the owner (commit `a282b72`) |
| 3 | Assistance had a TODO for other sources | Fixed | Completed by the owner (commit `a282b72`) |
| R1 | `.streamlit/secrets.toml` not ignored | Fixed | `.gitignore` contains `**/.streamlit/secrets.toml`, and `git check-ignore` confirms it in every folder (commit `6c130c7`) |
| R3 | Root README mentions an `AUDIT.md` that does not exist yet | Open → resolved by adding `AUDIT.md` after this audit | |

## 1. Issues to resolve before publishing

None confirmed.

## 2. Recommended improvements

- Add `books-to-scrape/AUDIT.md` (planned right after this audit).

## 3. Could not verify

- Setup on a clean machine or on Windows (no project code executed).
- The website's terms of use for scraping (not re-checked).

## Result

- **Confirmed issues:** 0. **Possible concerns:** 0.
- **Secrets found:** none (0 matches in tracked files, 0 in the folder's history).
- **Uncommitted or untracked files:** none. Only `.venv/` exists locally, and it is ignored.
- **README:** all 7 required sections present, no TODOs left.

Finding no issues does not prove the project is safe.
