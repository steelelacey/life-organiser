# Personal life organiser

One place for daily life: workouts, money, calendars, and (planned) messages and emails.

## Apps (`apps/`)
Source of the live claude.ai artifacts. The artifacts are what you open and use; these files are the copy you edit. See `apps/CLAUDE.md` for how to publish changes.

| Folder | Artifact |
|---|---|
| `apps/jarvis/` | JARVIS — Life HQ (hub: tasks, calendar, money, training, projects, AI chat) — https://claude.ai/artifact/Sqayw7VoZAmh56JN7xxDtx |
| `apps/money-dashboard/` | Back on Track – Money Dashboard — https://claude.ai/artifact/KZkF49DA3zcdzGqHNSCMkT |
| `apps/workout-coach/` | Workout Coach — https://claude.ai/artifact/FkXfNWCbZsEzQj5bDtmK8N |

Live data lives in each artifact's database, not in this repo.

## TimeTree → Jarvis calendar sync
(Moved here from the old `timetree-sync` repo, which keeps the earlier history. Calendar data in `data/` is created by the Action once the secrets are set.)

Every 3 hours GitHub Actions exports all active TimeTree calendars to `data/*.ics` and `data/events.json`.
A Claude scheduled task reads `data/events.json` and syncs it into **Jarvis → Calendar** (one-way, TimeTree → Jarvis).

Needs repo secrets `TIMETREE_EMAIL` and `TIMETREE_PASSWORD` (Settings → Secrets and variables → Actions). Until they're set, the Action skips the export.
Uses the unofficial [TimeTree-Exporter](https://github.com/eoleedi/TimeTree-Exporter); it may break if TimeTree changes their site.
