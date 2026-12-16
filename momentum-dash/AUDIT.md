# Publication audit: Momentum Dash replica

The project was audited twice with the audit prompt from the assignment, using Claude Code from this folder. Both runs were read-only. Full reports: [Audit 1](../audit-evidence/momentum-dash-audit-1.md), [Audit 2](../audit-evidence/momentum-dash-audit-2.md).

## What was checked

- Git status, tracked and untracked files, and files ever added to this folder's history
- Secrets and credentials in tracked files and in this folder's Git history
- Personal or sensitive data in code, both images (including metadata) and the screenshot's content
- Unsafe code patterns (`innerHTML`, `eval`, `document.write`) and external URLs
- `manifest.json` (valid JSON, permissions) and whether all referenced files exist
- README coverage of the required sections

## Issues found and decisions

| Finding | Type | Action needed? | Why | Fix |
|---------|------|----------------|-----|-----|
| Screenshot shows my first name and a personal daily focus (also in an older screenshot in the Git history) | Possible concern | No (my decision) | Not sensitive, and my name is already in the repository's licence. Rewriting already-pushed Git history was not worth the risk | Kept on purpose |
| Outdated description in `manifest.json` | Improvement | Yes | Chrome shows it on the extensions page, and it did not mention notes, links and the timer | Updated (`ab3fef2`) |
| No extension icon | Improvement | No | Cosmetic only | None |
| Background photo licence | Checked | Already handled | CC BY-SA 4.0 requires credit | Credit on the page and in the README |

## Re-check (Audit 2)

The manifest fix was confirmed and the manifest is valid JSON. No secrets were found, the extension asks for no browser permissions, user input is only inserted as text, and the README has all required sections without TODOs.

## Remaining limitations

- Only tested in Chrome. Other browsers were not tested.
- The photo's licence on Wikimedia Commons was not re-checked during the audit.
- An audit that finds nothing does not prove the project is safe.
