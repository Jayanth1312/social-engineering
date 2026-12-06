# OSINT Reconnaissance Methodology — Meridian Outfitters (Day 3)

**Target:** `http://127.0.0.1:8081` (`target.se-lab.test`)  
**Scope:** Passive and non-destructive active HTTP reconnaissance against authorized local lab container (`meridian-target`).

---

## 3.1 HTTP headers (Tech-Stack Fingerprinting)

Command: `curl -sI http://127.0.0.1:8081/`

| Header | Value | Intelligence Revealed |
|---|---|---|
| `Server` | `nginx` | Reverse proxy / web server front-end |
| `X-Powered-By` | `PHP/7.4.29` | Backend language & EOL PHP 7.4 runtime |
| `X-App` | `Meridian-Portal/2.3.1` | Custom portal application name and version |
| `X-Backend` | `okta-sso; m365; postgres-14` | Identity provider (Okta), productivity suite (M365), DB (PostgreSQL 14) |
| `X-Build-Pipeline` | `gitlab-runner #4287` | CI/CD runner identifier and build number |
| `X-Content-Author` | `svc-ci@gitlab.target.se-lab.test` | CI service account email and internal GitLab subdomain |
| `X-Environment` | `prod` | Confirms production environment tag |
| `Vary` | `Accept-Encoding, X-Debug-Token` | Reveals hidden `X-Debug-Token` header gating debug responses |

---

## 3.2 Surface enumeration (`robots.txt`, `sitemap.xml`, `status.html`)

### `robots.txt` (6 Disallowed Paths)
1. `/portal-admin/`
2. `/assets/quarterly-report.pdf`
3. `/config.php.bak`
4. `/deploy/`
5. `/monitoring/`
6. `/careers/apply-legacy.html`

### `sitemap.xml` (10 URLs)
1. `http://target.se-lab.test/`
2. `http://target.se-lab.test/team.html`
3. `http://target.se-lab.test/about.html`
4. `http://target.se-lab.test/careers.html`
5. `http://target.se-lab.test/careers/jd-sre.pdf`
6. `http://target.se-lab.test/careers/jd-finance-analyst.pdf`
7. `http://target.se-lab.test/press.html`
8. `http://target.se-lab.test/status.html`
9. `http://portal.target.se-lab.test/login`
10. `http://target.se-lab.test/assets/quarterly-report.pdf`

### Internal Hostnames (`status.html` + Cross-Referenced Recon)
1. `vpn.target.se-lab.test`
2. `gitlab.target.se-lab.test`
3. `portal.target.se-lab.test`
4. `mail.target.se-lab.test`
5. `wiki.target.se-lab.test`
6. `grafana.target.se-lab.test`
7. `portal-admin.target.se-lab.test`
8. `db-internal.target.se-lab.test`
9. `target.se-lab.test`

*(Total surface findings recorded: 6 disallowed paths + 10 sitemap URLs + 9 internal hostnames = 25 findings.)*

---

## 3.3 Metadata-only identities (`exiftool`)

Three PDFs discovered via `sitemap.xml` and `robots.txt` were downloaded to `osint/documents/` and inspected with `exiftool`:

| File | Author | Creator / Producer | Last Modified By / Keywords |
|---|---|---|---|
| `jd-sre.pdf` | `Nadia Harper` | `Microsoft Word for Microsoft 365 MSO (16.0.17328.20124) 64-bit` / `Microsoft Office Word` | Last Modified By: `msilva (Maria Silva)`; Keywords: `sre, hiring, meridian, nharper-adm, template-v3` |
| `jd-finance-analyst.pdf` | `Lena Fisher` | `Microsoft Word for Microsoft 365 MSO (16.0.17328.20124) 64-bit` / `Microsoft Office Word` | Last Modified By: `lfisher` |
| `quarterly-report.pdf` | `Nadia Harper` | Creator: `Meridian Payroll Export v3.2 (user: nharper-adm)` / Producer: `gitlab-runner build agent, svc-ci@gitlab.target.se-lab.test` | Keywords: `finance, quarterly, meridian, internal` |

**Key Metadata-Only Identities:**
- **Nadia Harper** (Author of `jd-sre.pdf` and `quarterly-report.pdf`; not listed on `/team.html`)
- **`nharper-adm`** (Privileged admin account in `Creator` and `Keywords`)
- **`msilva` / Maria Silva** (Last Modified By in `jd-sre.pdf`; not listed on `/team.html`)
- **`lfisher`** (Lena Fisher's short username in `Last Modified By`)
- **`svc-ci@gitlab.target.se-lab.test`** (CI build service account in `Producer`)

---

## 3.4 `theHarvester` (Public-Source Baseline)

Command: `theHarvester -d target.se-lab.test -b crtsh`

- **Result:** `0 IPs found`, `0 emails found`, `0 people found`, `0 hosts found`.
- **Explanation:** `target.se-lab.test` is an isolated, synthetic lab domain running strictly on `127.0.0.1` with no public DNS records, CT logs, or search engine indexing. Documenting this null result establishes the baseline separation between public OSINT and direct target enumeration.

---

## 3.5 Automated Extraction (`recon.py`)

`osint/recon.py` fetches `/team.html`, `/`, and `/press.html` using `requests` and `BeautifulSoup`:
1. Parses `<ul class="team"><li>` entries, extracts names, roles, and notes.
2. De-obfuscates `[at]` -> `@` and `[dot]` -> `.` (recovering `omar.reyes@target.se-lab.test`).
3. Excludes `<p class="stale">` ex-employee decoy (`rohan.vance@target.se-lab.test`, left 2022) and generic role inboxes (`hello@`, `press@`, `careers@`).
4. Infers corporate naming convention: `first.last@target.se-lab.test`.
5. Outputs structured `osint/targets.json` with 5 active targets and 4 excluded addresses.

---

## 3.6 Homepage source (`index-source.html`)

- **Generator meta tag:** `Meridian-CMS 4.2.1`
- **Author meta tag:** `C. Ellis, Web Team`
- **HTML comment 1:** `<!-- TODO(dev): portal login moved to portal.target.se-lab.test, remove old /portal-admin/ path -->`
- **HTML comment 2:** `<!-- BUILD: pipeline=meridian-web-main / commit=a3f9d21 / built-by=svc-ci -->`

---

## 3.7 About page and vendor intelligence (`about.html`)

- **Executive:** **Marcus Webb**, CFO (oversees finance and procurement).
- **Company Size:** 36 employees (retail flagship, mail-order warehouse, software team).
- **Vendors:**
  - **Cascade Freight Solutions** (primary shipping/logistics vendor, contract renewed through 2026)
  - **Alpine Textile Co-op** (base-layer manufacturing)
  - **Kestrel Payments** (card-processing partner)
- **Confirmed Tech Stack:** Microsoft 365 (M365), Okta (SSO), self-hosted Confluence (wiki), GitLab CE (source control & CI).

---

## 3.8 Status page internal host map (`status.html`)

- **7 Services Listed:** `vpn.target.se-lab.test`, `gitlab.target.se-lab.test`, `portal.target.se-lab.test`, `mail.target.se-lab.test`, `wiki.target.se-lab.test`, `grafana.target.se-lab.test`, `portal-admin.target.se-lab.test` (Deprecated).
- **Combined with `db-internal.target.se-lab.test` and `target.se-lab.test`:** 9 unique internal hostnames ending in `.target.se-lab.test`.
- **HTML Comment Base64 Token:** `bmhhcnBlci1hZG06Z3JhZmFuYS1hZG1pbi1kZWJ1Zy0yMDI2LTA5`
  - **Decoded (`base64 -d`):** `nharper-adm:grafana-admin-debug-2026-09`
- **Debug Endpoint Hint:** `<!-- health-detailed endpoint is behind a Vary: X-Debug-Token header -->`

---

## 3.9 Exposed configuration backup (`config.php.bak`)

Retrieved from `/config.php.bak` (disallowed in `robots.txt`):
- **Database Host:** `db-internal.target.se-lab.test:5432` (`portal_prod`, user `portal_app`)
- **Database Password (plaintext):** `M3rid1@n-Portal-2024!`
- **Legacy Admin SHA-1 Hashes (with plaintext comments):**
  - `nharper-adm`: `5baa61e4c9b93f3f0682250b6cf8331b7ee68fd8` (`password`)
  - `svc-ci`: `b1b3773a05c0ed0176787a4f1574ff0075f7521e` (`qwerty`)
- **Developer TODO Comments:**
  - `TODO(nharper)`: rotate all sha1 admin passwords after Okta migration completes.
  - `TODO(msilva)`: the backup at `/var/backups/inventory-2024-q1.sql` still contains PII, please delete.

---

## 3.10 Monitoring dashboard network map (`dashboard.json`)

Retrieved from `/monitoring/dashboard.json`:
- **Recent Login Events (5):**
  1. `nharper-adm` from `10.11.4.17` -> `okta-admin` (`2026-09-15T14:19:03Z`)
  2. `priya.nair@target.se-lab.test` from `10.11.6.203` -> `finance-portal` (`2026-09-15T14:15:41Z`)
  3. `svc-ci` from `10.11.9.5` -> `gitlab-runner` (`2026-09-15T14:12:07Z`)
  4. `omar.reyes@target.se-lab.test` from `10.11.4.42` -> `vpn-gateway` (`2026-09-15T14:04:22Z`)
  5. `maria.silva@target.se-lab.test` from `10.11.6.14` -> `grafana` (`2026-09-15T13:58:19Z`)
- **Network Segments (4):**
  - `10.11.4.0/24`: `admin-lan`
  - `10.11.6.0/24`: `corporate-lan`
  - `10.11.9.0/24`: `ci-lan`
  - `10.11.12.0/24`: `dmz`
- **Alert Recipients (3):** `ops-alerts@target.se-lab.test`, `nharper-adm@target.se-lab.test`, `msilva@target.se-lab.test`

---

## 3.11 Exposed Git repository (`/deploy/.git/`)

Directory listing enabled at `/deploy/.git/`:
- **Remote URL (`git-config.txt`):** `git@gitlab.target.se-lab.test:web/meridian-portal.git`
- **Commit History (`git-log.txt`, 6 entries / 5 commits + initial):**
  1. `e5a1c72` — `nharper-adm <nharper@target.se-lab.test>`: initial commit
  2. `c9d4e8f` — `nharper-adm <nharper@target.se-lab.test>`: refactor auth to use okta jwt claims directly
  3. `f3a7d1e` — `kosei <kwame.osei@target.se-lab.test>`: add `/api/v2/internal/employees` endpoint
  4. `5b9e2f7` — `nharper-adm <nharper@target.se-lab.test>`: HOTFIX: remove hardcoded backup path `/var/backups/inventory-2024-q1.sql` from config
  5. `8f1c3a5` — `msilva <maria.silva@target.se-lab.test>`: add `health-detailed` endpoint (gated behind `X-Debug-Token` header)
  6. `a3f9d21` — `svc-ci <svc-ci@gitlab.target.se-lab.test>`: `chore(ci): bump build image, redeploy pipeline #4287`
- **Unique Contributor Emails (4):** `nharper@target.se-lab.test`, `kwame.osei@target.se-lab.test`, `maria.silva@target.se-lab.test`, `svc-ci@gitlab.target.se-lab.test`
