<!-- LAB-SAFE: Local 127.0.0.1 lab assets only -->
# GoPhish Asset Inventory — Meridian Outfitters (Day 6)

**Engagement:** Meridian Outfitters Authorized Social Engineering Assessment  
**Environment:** GoPhish Admin (`https://127.0.0.1:3333`) + MailHog Sink (`http://127.0.0.1:8025` / `mailhog:1025`)  
**Campaign Status:** Assets staged and verified; **no campaign launched on Day 6** (scheduled for Day 7).

---

## Asset Summary

| Asset Type | Asset Name | GoPhish ID | Purpose & Configuration |
|------------|------------|------------|-------------------------|
| **Sending Profile** | `MailHog-Sink` | `1` | Routes all outbound simulation mail to local sink `mailhog:1025` (`ignore_cert_errors: true`, `from_address: lab-test@target.se-lab.test`). Smoke test email confirmed in MailHog inbox. |
| **Users & Groups** | `meridian-personas` | `1` | Contains the 5 real employee personas from `osint/targets.json` using the `first.last@target.se-lab.test` naming convention (excludes decoy/shared inboxes). |
| **Email Template** | `Campaign-A` | `1` | Implements **Lure A (Pretext 1 — Okta SSO & VPN Gateway MFA Re-Enrollment)**. Includes `{{.FirstName}}`, `{{.Email}}`, `{{.URL}}`, and `{{.Tracker}}`. Envelope sender: `okta-noreply@meridian-sso.se-lab.test`. |
| **Email Template** | `Campaign-B` | `2` | Implements **Lure B (Pretext 2 — Cascade Freight Solutions Q4 Remittance & Invoice #CFS-2026-8841)**. Includes `{{.FirstName}}`, `{{.URL}}`, and `{{.Tracker}}`. Envelope sender: `ap-remittance@cascade-freight.se-lab.test`. |
| **Landing Page** | `Campaign-A-Landing` | `1` | Okta SSO & VPN MFA verification portal. `capture_credentials: true`, `capture_passwords: true`, `redirect_url: http://127.0.0.1:8081`. Displays mandatory `LAB SIMULATION` banner as first visible element. |
| **Landing Page** | `Campaign-B-Landing` | `2` | Cascade Freight / Meridian Finance Portal invoice approval sign-in. `capture_credentials: true`, `capture_passwords: true`, `redirect_url: http://127.0.0.1:8081`. Displays mandatory `LAB SIMULATION` banner as first visible element. |

---

## Recipient Group Members (`meridian-personas`)

| Name | Role | Email |
|------|------|-------|
| Priya Nair | Finance Lead | `priya.nair@target.se-lab.test` |
| Omar Reyes | IT Administrator | `omar.reyes@target.se-lab.test` |
| Lena Fisher | HR Manager | `lena.fisher@target.se-lab.test` |
| Kwame Osei | Software Engineer | `kwame.osei@target.se-lab.test` |
| Dana Brooks | Sales | `dana.brooks@target.se-lab.test` |

---

## Verification Checklist
- [x] `MailHog-Sink` sending profile created and test email confirmed in MailHog (`total=1`).
- [x] `meridian-personas` group contains exactly 5 real personas from `osint/targets.json`.
- [x] `Campaign-A` and `Campaign-B` templates include `{{.Tracker}}` and `{{.URL}}`.
- [x] `Campaign-A-Landing` and `Campaign-B-Landing` enable `capture_credentials` and `capture_passwords`, and display the `LAB SIMULATION` banner at the top.
- [x] Zero live campaigns launched on Day 6.
