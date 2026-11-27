# apps/ — Steele's personal claude.ai artifacts, as source

The ABLE, TEIR ONE and Family Unit Bookings artifacts live in their own repos (`able-performance`, `tier-one`, `family-unit-bookings`).

Each folder is the source of one live claude.ai artifact. The artifact is still what people open and use. These files are the copy you edit.

| Folder | Artifact | Uses |
|---|---|---|
| `jarvis/` | JARVIS — Life HQ (personal life dashboard) | db, user, sample (AI), tts, dictation |
| `money-dashboard/` | Back on Track – Money Dashboard | db, user |
| `workout-coach/` | Workout Coach | db, user |

`artifact.json` in each folder holds the artifact's `url`, `title`, the `capabilities` it declares and its runtime `contract` version.

## Rules
- **Publishing needs Claude's `Artifact` tool**, which claude.ai/code cloud sessions have. If it's missing, edit and commit only, and tell Steele the change still has to be published.
- **Always update the existing URL** from `artifact.json`, so the link and its data are kept. Never publish without `url`: that creates a new, empty artifact.
- **Before publishing, `read` the live artifact** (action `read` with the `url`). If the live version differs from the repo copy (it may have been edited on claude.ai, or the page may have saved itself), merge those changes into the repo first.
- Publish `index.html` as `file_path`.
- Leave `capabilities` and `contract` out of the publish call, so the stored ones are kept. Only pass them when the page's runtime needs actually change, and update `artifact.json` to match.
- The page's data lives in the artifact database (`window.claude.use("db")`), not in this repo. Don't change collection names or document shapes unless the existing data is migrated too. Jarvis's `events` docs with `src:"timetree"` are written by the TimeTree sync (see the root `CLAUDE.md`).
- Some `index.html` files start with a `<!doctype html><html><head><meta charset=utf8>…` skeleton that the platform added when they were published. Leave it as it is.
- Don't commit data exports or anything personal from the database.
- The pages load scripts only from approved CDNs (cdnjs, jsdelivr, unpkg) and fonts from Google Fonts. Keep it that way.
