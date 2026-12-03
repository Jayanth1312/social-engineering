# Meridian Social Engineering Red Team Engagement (`se-prod`)

Authorized 10-day offline social engineering red team engagement against the synthetic Meridian Outfitters lab target (`http://127.0.0.1:8081`).

## Directory Structure

- `roe/` — Rules of Engagement, threat model, and MITRE ATT&CK scope
- `infra/` — Loopback-only Docker Compose stack (`se-mailhog`, `se-gophish`)
- `osint/` — Recon scripts, target lists, and PII-redacted dossiers
- `pretexts/` — Cialdini influence mapping, pretext catalog, and selection
- `campaign/` — Live and modeled campaign event exports
- `analysis/` — Funnel metrics, z-test calculations, and A/B verdict
- `vishing/` — Vishing playbook, call flow, and kill chain diagram
- `report/` — Executive report, remediation matrix, and data destruction proof
- `evidence/` — Daily verification screenshots (`day-1/`, `day-2/`, ...)

## Safety Rules

- **Loopback Only:** All lab services bind strictly to `127.0.0.1`.
- **No Real PII / Credentials Committed:** `infra/credentials.local.md` and `osint/dossier-raw.md` are excluded via `.gitignore`.
- **Safeword:** `HALT-MERIDIAN` triggers immediate cease-fire.
