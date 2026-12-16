# Audit 1: Momentum Dash replica

- **Date:** 2026-12-16
- **Run by:** Claude Code (Claude Opus 5.5), from the project folder `momentum-dash/`
- **Prompt:** the audit prompt from the assignment's submission guidelines (unchanged)
- **Mode:** read-only. No files modified, no project code executed, no commit or push.

## What was checked

| Area | How |
|------|-----|
| Git status and tracked files | `git status`, `git ls-files`, `git status --ignored`, files ever added in the folder's history |
| Secrets and credentials | Pattern search (api key, secret, token, password, bearer, private key) in all tracked text files and in the Git history of the folder |
| Personal or sensitive data | Search for e-mail addresses, local paths and names in tracked files; embedded metadata of both images; visual check of the screenshot |
| Unsafe code patterns | Search for `innerHTML`, `eval(` and `document.write` in `app.js`; list of external URLs |
| Excluded files | Files on disk vs. tracked files |
| Extension setup | `manifest.json` is valid JSON; every file referenced by `index.html` and `style.css` exists |
| README | Required sections: purpose, data collection, persistence, user interaction, setup, learning, limitations |

## 1. Issues to resolve before publishing

**Confirmed**

None.

**Possible concern (owner's decision)**

1. **Personal information in the screenshot**: `momentum-dash/screenshot.jpg` shows a first name in the greeting and a personal daily focus. The same information is in the earlier `screenshot.png`, which is no longer in the folder but still in the Git history (commits `21e93ec`, `42f2686`). The owner reviewed the screenshot before it was committed and decided to keep it. The same first name also appears in `LICENSE`.

## 2. Recommended improvements

1. **Outdated description in the manifest**: `momentum-dash/manifest.json`, line 5, still describes only "clock, daily focus, intentions and a task tracker". Quick links, focus timer and notes were added later. Chrome shows this text on the extensions page.
2. **No extension icon**: `manifest.json` has no `icons` entry, so Chrome shows a generic letter icon. *(Cosmetic, optional.)*

## 3. Steps to resolve each issue

| Issue | Steps |
|-------|-------|
| Possible concern 1 | Either keep it (owner's decision, already documented), or replace `screenshot.jpg` with one that uses a placeholder name. Removing the old PNG from history would require rewriting already-pushed commits, which is not recommended at this stage. |
| Improvement 1 | Update the description, e.g. "A calm new-tab page with a clock, daily focus, intentions, tasks, notes, quick links and a focus timer." |
| Improvement 2 | Optional: add a small PNG icon and an `icons` entry. Not needed for the assignment. |

## 4. Could not verify

- Behaviour in browsers other than Chrome, and on Windows: no project code was executed during the audit. The owner reported that it works when loaded as an unpacked extension in Chrome.
- That the background photo's licence information is still current on Wikimedia Commons. It was checked when the photo was downloaded (CC BY-SA 4.0, by Isiwal), but not re-checked during this audit.

## Result

- **Confirmed issues:** 0.
- **Possible concerns:** 1 (personal information in the screenshot, kept on purpose by the owner).
- **Recommended improvements:** 2 (manifest description, optional icon).
- **Secrets or credentials found:** none. The extension uses no API keys and asks for no browser permissions.
- **Unsafe code patterns:** none. User input is only inserted as text (`textContent`), and saved links are limited to http/https.
- **Image metadata:** no GPS, camera or author data found in `background.jpg` or `screenshot.jpg`.
- **Files that should not be tracked:** none.

Finding no secrets does not prove the project is safe.
