# Day 7 Campaign Execution Log — Meridian Outfitters

**Execution Date (UTC):** 2026-12-08T15:38:09Z
**Source Plan:** `campaign/behavior-plan.csv` (generated once via `generate-behavior.py`)
**Rule:** Executed strictly per `behavior-plan.csv`; no improvising, no re-rolls.

## Phase 7.2 & 7.3 — Campaign Launches

- `2026-12-08T15:38:09Z` — Launched **Campaign-A** (ID: `1`, Template: `Campaign-A`, Landing: `Campaign-A-Landing`, Group: `meridian-personas`).
- `2026-12-08T15:38:09Z` — Verified 5 messages delivered to MailHog for **Campaign-A**.
- `2026-12-08T15:38:09Z` — Launched **Campaign-B** (ID: `2`, Template: `Campaign-B`, Landing: `Campaign-B-Landing`, Group: `meridian-personas`).
- `2026-12-08T15:38:09Z` — Verified 10 total messages delivered to MailHog (5 per campaign).

## Phase 7.4 — Behavior Plan Execution (Per Persona)

| Timestamp (UTC) | Persona Email | Lure / Campaign | Plan (O/C/S) | Actions Executed |
|---|---|---|---|---|
| `2026-12-08T15:38:09Z` | `priya.nair@target.se-lab.test` | `finance` (`Campaign-A`) | `1/1/0` | Opened email (`GET /track`); Clicked link (`GET ?rid=...`, `LAB SIMULATION` banner verified) |
| `2026-12-08T15:38:09Z` | `lena.fisher@target.se-lab.test` | `finance` (`Campaign-A`) | `1/1/1` | Opened email (`GET /track`); Clicked link (`GET ?rid=...`, `LAB SIMULATION` banner verified); Submitted fake lab values (`POST ?rid=...`) |
| `2026-12-08T15:38:09Z` | `dana.brooks@target.se-lab.test` | `finance` (`Campaign-A`) | `1/1/0` | Opened email (`GET /track`); Clicked link (`GET ?rid=...`, `LAB SIMULATION` banner verified) |
| `2026-12-08T15:38:10Z` | `omar.reyes@target.se-lab.test` | `gitlab` (`Campaign-B`) | `1/1/1` | Opened email (`GET /track`); Clicked link (`GET ?rid=...`, `LAB SIMULATION` banner verified); Submitted fake lab values (`POST ?rid=...`) |
| `2026-12-08T15:38:10Z` | `kwame.osei@target.se-lab.test` | `gitlab` (`Campaign-B`) | `1/0/0` | Opened email (`GET /track`) |

## Phase 7.5 — Live Telemetry Export

- `2026-12-08T15:38:11Z` — Exported `campaign/live-A.csv` (13 events from Campaign-A ID `1`).
- `2026-12-08T15:38:11Z` — Exported `campaign/live-B.csv` (10 events from Campaign-B ID `2`).
