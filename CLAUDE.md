# life-organiser — notes for Claude

Steele's personal life organiser. `apps/` holds the source of the Jarvis, Money Dashboard and Workout Coach claude.ai artifacts (see `apps/CLAUDE.md`). The TimeTree sync below was moved here from the old `timetree-sync` repo (which keeps its earlier history).

One-way sync: **TimeTree → Jarvis dashboard** (Steele's claude.ai artifact). Never write back to TimeTree.

## Pieces
- `export.py` — logs into TimeTree (unofficial `timetree-exporter==1.0.0`), writes `data/<alias>.ics` per active calendar and `data/events.json`. Timezone `Australia/Brisbane`; window = today −7 d … +120 d; recurring events expanded; `id` = first 16 hex of sha1(`UID|start-iso`), so it is stable per occurrence.
- `.github/workflows/timetree.yml` — runs `export.py` every 3 h (`17 */3 * * *`) plus manual dispatch, commits `data/` as `timetree-bot` with `[skip ci]`.
- Secrets: `TIMETREE_EMAIL`, `TIMETREE_PASSWORD` (repo → Settings → Secrets → Actions). Never print them; the script only logs the email domain and password length.
- Run locally: `pip install "timetree-exporter==1.0.0" recurring-ical-events icalendar` then `TIMETREE_EMAIL=… TIMETREE_PASSWORD=… python export.py`. Don't commit `data/` from local runs; the Action owns it.

`events.json` shape:
```json
{"updated": "ISO", "window": ["YYYY-MM-DD","YYYY-MM-DD"], "calendars": ["…"],
 "events": [{"id","calendar","title","date":"YYYY-MM-DD","time":"HH:MM"|"","endTime","location","notes"}]}
```

## Sync job (events.json → Jarvis)
Needs Claude's artifact database tool (`ArtifactData`). If that tool isn't available in this session, stop and say so; don't try to reach the database another way.

- Jarvis artifact: https://claude.ai/artifact/Sqayw7VoZAmh56JN7xxDtx (slug `d13d1bff-726e-4581-9edc-3e5d66f7eafd`), collection `events`.
1. `git pull` and read `data/events.json`. If the file is missing, stop (the Action hasn't run yet, usually because the secrets aren't set).
2. Query `events` where `src == "timetree"`. **Never touch docs without `src == "timetree"`**: those are Steele's own events.
3. For each event, doc id = `tt-<id>`, data = `{title, date, time, endTime, location, notes, calendar, src:"timetree", createdAt}`. Keep the existing `createdAt`; new docs get `Date.now()` ms. Write (`set`, pinned with `if_version` when the doc exists) only if the doc is new or one of those fields changed.
4. Delete `tt-*` docs whose id isn't in events.json **and** whose date falls inside `window`. Leave older ones alone.
5. Use batches of up to 50 ops, one call at a time, 2 s apart. Finish with one line: added / updated / removed counts.
