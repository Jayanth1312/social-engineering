<!-- REDACTED / LAB-SAFE: Uses tokenized persona IDs from osint/dossier-redacted.md -->
# Cialdini Influence Mapping — Meridian Outfitters (Day 5)

**Engagement:** Meridian Outfitters Authorized Social Engineering Assessment  
**Input:** `osint/dossier-redacted.md`, `osint/recon-summary.md`  
**Framework:** Cialdini's Six Principles of Influence (Authority, Urgency/Scarcity, Social Proof, Liking, Reciprocity, Commitment & Consistency)

---

## 1. PERSONA_935A9C5E — Finance Lead
- **Primary Influence Principle:** **Authority** (paired with **Urgency/Scarcity**)
- **Justification:** `/team.html` and `/about.html` show `PERSONA_935A9C5E` reports directly to the CFO (`PERSONA_A62C6B13`) and holds direct approval authority over vendor invoice changes for Cascade Freight Solutions (renewed 2026) and Kestrel Payments; an executive-delegated or established-vendor billing directive leverages institutional authority and month-end payment deadlines.

## 2. PERSONA_6F395004 — IT Administrator
- **Primary Influence Principle:** **Urgency / Scarcity** (paired with **Authority**)
- **Justification:** `/monitoring/dashboard.json` confirms `PERSONA_6F395004` logs into `vpn-gateway` from `admin-lan` (`10.11.4.42`), and `/team.html` + `/config.php.bak` confirm ownership of Okta SSO and the Cisco AnyConnect VPN gateway (`vpn.target.se-lab.test`); a time-bound Okta SSO/VPN certificate or MFA token expiration notice triggers immediate operational urgency to prevent an outage.

## 3. PERSONA_E7BC7913 — HR Manager
- **Primary Influence Principle:** **Reciprocity** (paired with **Commitment & Consistency**)
- **Justification:** `/careers.html` shows active hiring for SRE and Finance Analyst roles, and `exiftool` metadata on `/careers/jd-finance-analyst.pdf` reveals `PERSONA_E7BC7913` authors M365 Word job requisitions; a candidate or recruiting-partner follow-up referencing an active role and offering pre-screened documentation invites a helpful, routine response.

## 4. PERSONA_0720B917 — Software Engineer
- **Primary Influence Principle:** **Commitment & Consistency** (paired with **Urgency/Scarcity**)
- **Justification:** Exposed Git history at `/deploy/.git/` shows commit `f3a7d1e` by `PERSONA_606D410B <PERSONA_1EF31791>` adding `/api/v2/internal/employees` within the GitLab CE (`gitlab.target.se-lab.test`) and `gitlab-runner #4287` CI/CD workflow; a CI/CD pipeline failure or Personal Access Token (PAT) rotation alert tied to their active commit aligns with their ongoing developer workflow and commitment to keeping builds green.

## 5. PERSONA_8A8E7CBE — Sales (West-Coast & D2C)
- **Primary Influence Principle:** **Liking** (paired with **Social Proof**)
- **Justification:** `/team.html` and `/about.html` identify `PERSONA_8A8E7CBE` as managing West-coast and D2C accounts at a ~36-person company where sales staff routinely coordinate with external buyers and logistics (Cascade Freight Solutions); a warm, rapport-driven wholesale buyer inquiry or shared M365/OneDrive quote request mirrors everyday sales interactions.
