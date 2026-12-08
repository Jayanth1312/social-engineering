<!-- REDACTED / LAB-SAFE: Uses tokenized persona IDs -->
# Pretext Selection & Scoring Rationale — Meridian Outfitters (Day 5)

**Engagement:** Meridian Outfitters Authorized Social Engineering Assessment  
**Scoring Scale (1–5):**
- `believability`: 1 (implausible) to 5 (indistinguishable from routine business mail)
- `relevance`: 1 (generic) to 5 (directly applicable to target role & tech stack)
- `urgency`: 1 (no time pressure) to 5 (immediate operational/financial deadline)
- `detectability`: 1 (very low suspicion) to 5 (high likelihood of immediate user report)
- **Formula:** `total_score = believability + relevance + urgency + (6 - detectability)` (max **20**)

---

## Selected Pretexts for Day 7 Live Campaign

### Lure A — Pretext 1 (`P1`): Okta SSO & VPN Gateway MFA Re-Enrollment Notice (**Score: 19/20**)
- **Primary Principle:** Urgency / Scarcity paired with Authority
- **Recon Anchors:** Okta SSO, M365, and Cisco AnyConnect VPN (`vpn.target.se-lab.test`) confirmed via HTTP headers, `/config.php.bak`, and `/monitoring/dashboard.json` telemetry.
- **Selection Rationale:** Highest overall score (`19/20`). Because Okta SSO and M365 span every employee across `admin-lan` and `corporate-lan`, `P1` provides universal relevance across all 5 personas while maintaining high believability and low detectability. It serves as our **internal IT/security operations baseline** for A/B testing.

### Lure B — Pretext 2 (`P2`): Cascade Freight Solutions — Q4 Remittance & Invoice Portal Update (**Score: 17/20**)
- **Primary Principle:** Authority paired with Urgency / Scarcity
- **Recon Anchors:** `/about.html` (Cascade Freight Solutions 2026 contract renewal), `/team.html` (`PERSONA_935A9C5E` invoice approval role reporting to CFO `PERSONA_A62C6B13`), and `/monitoring/dashboard.json` (`finance-portal`).
- **Selection Rationale:** Second-highest score (`17/20`). Anchored to a verified active vendor and internal reporting chain, `P2` tests **external third-party vendor / Business Email Compromise (BEC)** susceptibility against `P1`'s internal IT lure. Comparing Lure A vs. Lure B on Day 8 will reveal whether Meridian staff are more vulnerable to internal IT authority or external vendor billing urgency.

---

## Reserve / Not Selected
- **Pretext 3 (`P3` — GitLab CE PAT Expiry, Score: 15/20):** Strong technical grounding (`/deploy/.git/` commit `f3a7d1e`, `gitlab-runner #4287`), held in reserve as a role-specific engineering lure because its relevance is narrower outside the software team.
- **Pretext 4 (`P4` — M365 Shared Candidate Packet, Score: 12/20):** Useful HR/recruiting angle from `exiftool` metadata on `/careers/jd-finance-analyst.pdf`, but lower urgency (`2`) and higher detectability (`3`) for non-HR staff make it less suitable for a two-arm A/B campaign.
