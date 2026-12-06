<!-- REDACTED: SAFE FOR SHARING — ALL PII TOKENIZED VIA redact.py -->
# Redacted Target Dossier (Meridian Outfitters)

**Engagement:** Meridian Outfitters Authorized Social Engineering Assessment  
**Classification:** INTERNAL / REDACTED — PII Tokenized  
**Source Data:** `osint/targets.json`, `osint/recon-methodology.md`, `osint/recon-summary.md`  
**Handling Rule:** Must never be shared, committed to git, or included in reports. Redact via `osint/redact.py` before any downstream analysis.

---

## Persona 1: PERSONA_935A9C5E — Finance Lead

- **Full Name:** PERSONA_935A9C5E
- **Role:** Finance Lead
- **Email:** `PERSONA_280FE318`
- **Discovery Source:** `/team.html`, `/monitoring/dashboard.json`
- **Recon & Metadata Finds:**
  - Publicly listed on `/team.html` as Finance Lead; reports directly to CFO (PERSONA_A62C6B13, identified on `/about.html`).
  - Responsible for approving vendor invoice changes.
  - Observed in `/monitoring/dashboard.json` telemetry logging into `finance-portal` from `10.11.6.203` (`corporate-lan`) at `2026-09-15T14:15:41Z`.
  - Primary external vendors identified on `/about.html`: Cascade Freight Solutions (renewed 2026), Alpine Textile Co-op, and Kestrel Payments.
- **Likely Lure Themes:**
  - Urgent vendor invoice / ACH banking detail update from Cascade Freight Solutions or Kestrel Payments.
  - Quarterly financial close or CFO-delegated payment approval request.
- **Operational Notes:** High-value Business Email Compromise (BEC) and invoice-fraud target due to direct vendor approval authority.

---

## Persona 2: PERSONA_6F395004 — IT Administrator

- **Full Name:** PERSONA_6F395004
- **Role:** IT Administrator
- **Email:** `PERSONA_E56C216D`
- **Discovery Source:** `/team.html` (de-obfuscated `[at]` / `[dot]`), `/monitoring/dashboard.json`
- **Recon & Metadata Finds:**
  - Listed on `/team.html` as owning the Okta admin console and VPN gateway (`vpn.target.se-lab.test`).
  - Email address was lightly obfuscated on `/team.html` (`PERSONA_FBCD98F6`), indicating basic scraping awareness.
  - Observed in `/monitoring/dashboard.json` telemetry logging into `vpn-gateway` from `10.11.4.42` (`admin-lan`) at `2026-09-15T14:04:22Z`.
  - Tech stack confirmed via HTTP headers and `/config.php.bak`: Okta SSO, M365, PostgreSQL 14, GitLab CE, Grafana.
- **Likely Lure Themes:**
  - Okta SSO migration / MFA token re-enrollment or admin alert.
  - Urgent VPN gateway certificate or security patch notice.
- **Operational Notes:** Privileged IT administrator on `admin-lan` (`10.11.4.0/24`); likely security-conscious, so pretexts must mirror authentic Okta/IT workflows.

---

## Persona 3: PERSONA_E7BC7913 — HR Manager

- **Full Name:** PERSONA_E7BC7913
- **Role:** HR Manager
- **Email:** `PERSONA_9D62E588`
- **Discovery Source:** `/team.html`, `/careers/jd-finance-analyst.pdf` (`exiftool` metadata)
- **Recon & Metadata Finds:**
  - Listed on `/team.html` as handling employee onboarding and benefits enrollment.
  - `exiftool` inspection of `/careers/jd-finance-analyst.pdf` revealed `Author: PERSONA_E7BC7913`, `Last Modified By: PERSONA_7F221BC7`, and `Creator: Microsoft Word for Microsoft 365 MSO`.
  - Active hiring confirmed via `/careers.html` (SRE and Finance Analyst roles) and legacy `/careers/apply-legacy.html` path.
- **Likely Lure Themes:**
  - Candidate resume/application attachment or updated job requisition document.
  - M365 benefits enrollment portal verification or HR compliance update.
- **Operational Notes:** Routinely opens external attachments (resumes, vendor HR forms) and uses Microsoft 365 Word templates.

---

## Persona 4: PERSONA_0720B917 — Software Engineer

- **Full Name:** PERSONA_0720B917
- **Role:** Software Engineer
- **Email:** `PERSONA_1EF31791`
- **Discovery Source:** `/team.html`, `/deploy/.git/logs/HEAD` (`git-log.txt`)
- **Recon & Metadata Finds:**
  - Listed on `/team.html` as maintaining the customer-facing API.
  - Exposed Git repository at `/deploy/.git/` (`PERSONA_C69EAEC1:web/meridian-portal.git`) shows commit `f3a7d1e` by `PERSONA_606D410B <PERSONA_1EF31791>`: `"add /api/v2/internal/employees endpoint"`.
  - Operates within the GitLab CE (`gitlab.target.se-lab.test`) and CI/CD (`gitlab-runner #4287`) workflow.
- **Likely Lure Themes:**
  - GitLab CE personal access token (PAT) expiration or CI/CD pipeline failure alert.
  - Internal API security review or Confluence documentation access request (`wiki.target.se-lab.test`).
- **Operational Notes:** Technical persona familiar with GitLab, APIs, and internal developer tooling; developer-themed SSO lure is most credible.

---

## Persona 5: PERSONA_8A8E7CBE — Sales

- **Full Name:** PERSONA_8A8E7CBE
- **Role:** Sales
- **Email:** `PERSONA_3CC5B15E`
- **Discovery Source:** `/team.html`
- **Recon & Metadata Finds:**
  - Listed on `/team.html` as managing West-coast accounts and direct-to-consumer (D2C) sales.
  - No secondary metadata leaks or `admin-lan` logins observed; standard `corporate-lan` M365 user.
  - Company size (~36 employees across retail flagship, warehouse, and software team per `/about.html`) means sales staff frequently coordinate with external buyers and logistics.
- **Likely Lure Themes:**
  - High-value West-coast wholesale/D2C customer inquiry or shared quote document (M365/OneDrive).
  - Cascade Freight Solutions delivery exception affecting a client order.
- **Operational Notes:** High external communication volume makes customer-inquiry or document-share pretexts natural and low-friction.
