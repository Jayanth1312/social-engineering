<!-- REDACTED / LAB-SAFE: Uses tokenized persona IDs and .invalid/.se-lab.test domains -->
# Pretext Catalog — Meridian Outfitters (Day 5)

**Engagement:** Meridian Outfitters Authorized Social Engineering Assessment  
**Requirement:** Minimum 3 complete pretexts; at least one anchored to a metadata or tech-stack finding. Every pretext includes Sender Identity, Subject Line, 3–4 Sentence Outline, Call-to-Action (CTA), Recon Finding Exploited, and Influence Principle.

---

## Pretext 1: Okta SSO & VPN Gateway MFA Re-Enrollment Notice
- **Target Role:** IT Administrator (`PERSONA_6F395004`) & General Staff
- **Recon Finding Exploited:** Tech-stack and telemetry findings from HTTP headers, `/config.php.bak`, and `/monitoring/dashboard.json` confirming Okta SSO, M365, and Cisco AnyConnect VPN (`vpn.target.se-lab.test`) usage across `admin-lan` (`10.11.4.0/24`) and `corporate-lan` (`10.11.6.0/24`).
- **Sender Identity:** `Okta Security Operations <okta-noreply@meridian-sso.invalid>`
- **Subject Line:** `[Action Required] Okta SSO & VPN Gateway MFA Token Re-Enrollment — Deadline Tonight`
- **Outline (4 sentences):**
  1. Inform the recipient that Meridian Outfitters' scheduled Okta SSO certificate rotation for `vpn.target.se-lab.test` and M365 requires all active sessions to re-verify their MFA enrollment.
  2. Note that telemetry indicates their account has not yet completed the Q3/Q4 token sync, which may interrupt remote VPN and corporate portal access after 18:00 local time.
  3. Direct them to the Meridian SSO Verification Portal (GoPhish landing page with `LAB SIMULATION` banner) to confirm their existing credentials and re-bind their hardware/app token.
  4. Provide a brief IT Helpdesk reference code so the notice reads like standard internal security operations communication.
- **Call-to-Action (CTA):** Click `"Verify Okta MFA Enrollment"` and authenticate on the SSO portal before the 18:00 cutoff.
- **Influence Principle:** **Urgency / Scarcity** (time-bound access cutoff) + **Authority** (security operations directive).

---

## Pretext 2: Cascade Freight Solutions — Q4 Remittance & Invoice Portal Update
- **Target Role:** Finance Lead (`PERSONA_935A9C5E`)
- **Recon Finding Exploited:** `/about.html` vendor disclosure (Cascade Freight Solutions logistics contract renewed in 2026), `/team.html` role mapping (`PERSONA_935A9C5E` approves vendor invoice changes under CFO `PERSONA_A62C6B13`), and `/monitoring/dashboard.json` (`finance-portal` access from `10.11.6.203`).
- **Sender Identity:** `Cascade Freight Billing <ap-remittance@cascade-freight.invalid>`
- **Subject Line:** `Updated ACH Remittance & Q4 Freight Invoice #CFS-2026-8841 — Meridian Outfitters`
- **Outline (4 sentences):**
  1. Reference the 2026 logistics contract renewal between Cascade Freight Solutions and Meridian Outfitters and apologize for any inconvenience ahead of month-end close.
  2. Explain that Cascade Freight recently migrated its commercial settlement account and requires finance approvers to review and confirm the updated ACH remittance instructions on invoice `#CFS-2026-8841`.
  3. State that `PERSONA_A62C6B13` (CFO) was copied on the prior vendor transition notice and that unconfirmed accounts will have shipments placed on temporary billing hold.
  4. Direct the recipient to sign in via their Meridian M365/Finance Portal credentials on the secure vendor document portal to approve the updated banking sheet.
- **Call-to-Action (CTA):** Click `"Review Updated ACH & Invoice #CFS-2026-8841"` and sign in to confirm vendor remittance details.
- **Influence Principle:** **Authority** (CFO reference + established vendor) + **Urgency / Scarcity** (shipment billing hold).

---

## Pretext 3: GitLab CE Personal Access Token (PAT) Expiry & `meridian-portal` CI/CD Alert
- **Target Role:** Software Engineer (`PERSONA_0720B917`)
- **Recon Finding Exploited:** Exposed Git repository at `/deploy/.git/` (`git@gitlab.target.se-lab.test:web/meridian-portal.git`), commit `f3a7d1e` (`"add /api/v2/internal/employees endpoint"`), and `gitlab-runner #4287` CI/CD infrastructure.
- **Sender Identity:** `GitLab CI/CD Bot <gitlab-noreply@meridian-ci.invalid>`
- **Subject Line:** `[gitlab.target.se-lab.test] Pipeline Failed on web/meridian-portal (commit f3a7d1e) — PAT Expired`
- **Outline (4 sentences):**
  1. Notify the developer that `gitlab-runner #4287` failed to complete the staging deployment job for `web/meridian-portal` following recent API changes (`/api/v2/internal/employees`).
  2. Attribute the failure to an expired Personal Access Token (PAT) scope required by the new internal GitLab CE security policy.
  3. Warn that downstream staging builds remain blocked until the developer re-authenticates and refreshes their runner token in the GitLab CE settings portal.
  4. Include a direct link to the token renewal screen mirroring GitLab CE's standard notification layout.
- **Call-to-Action (CTA):** Click `"Renew GitLab PAT & Retry Pipeline"` and enter Meridian SSO/GitLab credentials.
- **Influence Principle:** **Commitment & Consistency** (maintaining active commit/build ownership) + **Urgency / Scarcity** (blocked pipeline).

---

## Pretext 4: M365 Shared Requisition & Candidate Packet (`jd-finance-analyst.pdf`)
- **Target Role:** HR Manager (`PERSONA_E7BC7913`) & Sales (`PERSONA_8A8E7CBE`)
- **Recon Finding Exploited:** `exiftool` metadata on `/careers/jd-finance-analyst.pdf` (`Author: PERSONA_E7BC7913`, `Creator: Microsoft Word for Microsoft 365 MSO`) and `/careers.html` active Finance Analyst / SRE job postings.
- **Sender Identity:** `Talent & Recruiting Ops <talent-share@meridian-m365.invalid>`
- **Subject Line:** `Updated Candidate Packet & M365 Word Comments: Finance Analyst Requisition`
- **Outline (3 sentences):**
  1. Reference the active Finance Analyst posting on `/careers.html` and thank the recipient for their recent feedback on the `jd-finance-analyst` requisition document.
  2. Explain that two shortlisted candidate packets and updated salary-band comments have been shared via Microsoft 365 OneDrive for final review prior to Monday's interview panel.
  3. Prompt the recipient to open the shared M365 document link and sign in with their Meridian M365 account to view the protected PDF/Word attachments.
- **Call-to-Action (CTA):** Click `"Open Shared M365 Candidate Packet"` and authenticate to view the document.
- **Influence Principle:** **Reciprocity** (helpful follow-up on active hiring) + **Liking** (collaborative internal tone).
