<!-- REDACTED / LAB-SAFE: Uses tokenized persona IDs; design-only exercise (no calls placed) -->
# Vishing Follow-Up Playbook — Meridian Outfitters (Day 9)

**Engagement:** Meridian Outfitters Authorized Social Engineering Assessment  
**Mode:** **Design-Only Paper Exercise** (No live calls placed; strictly bounded by RoE)  
**Target Persona:** `PERSONA_935A9C5E` — Finance Lead (`PERSONA_280FE318`), reporting to CFO (`PERSONA_A62C6B13`)  
**Chained From:** Day 3 OSINT (`/about.html`, `/team.html`, `/monitoring/dashboard.json`) & Day 7/8 Lure B (*Cascade Freight Solutions — Q4 Remittance & Invoice Portal Update*)

---

## 1. Caller Identity Specification

- **Claimed Name:** Jordan Vance *(fictional lab persona)*
- **Claimed Role:** Senior Accounts Receivable Specialist, **Cascade Freight Solutions**
- **Callback / Spoofed Context:** Billing & Remittance Desk (`billing-support@cascadefreight.invalid` — fictionalized lab domain, never real)
- **Recon Anchor Exploited:**
  - `/about.html` confirms Meridian Outfitters renewed its **Cascade Freight Solutions** contract for 2026.
  - `/team.html` identifies `PERSONA_935A9C5E` as Finance Lead responsible for vendor invoice approvals under CFO `PERSONA_A62C6B13`.
  - `/monitoring/dashboard.json` confirms `PERSONA_935A9C5E` actively uses `finance-portal` from `corporate-lan` (`10.11.6.203`).
- **Pre-Call Verification Readiness:** Caller cites the 2026 contract renewal and references the Q4 remittance portal notice sent earlier in the week (Lure B) so the call feels like a routine vendor follow-up rather than a cold call.

---

## 2. Opening Line

> *"Hi `PERSONA_935A9C5E`, this is Jordan Vance calling from the Accounts Receivable desk at Cascade Freight Solutions. I'm following up on the Q4 remittance portal notice we sent over earlier this week regarding your 2026 contract renewal—do you have two minutes so I can confirm our billing contact record before Friday's batch run?"*

---

## 3. Six-Pillar Vishing Structure

| Pillar | Operational Design |
|---|---|
| **1. Pretext** | Routine vendor accounts-receivable follow-up from Cascade Freight Solutions verifying why Meridian's Q4 remittance portal acknowledgment is still pending ahead of the scheduled invoice batch. |
| **2. Authority Anchor** | Cites the verified **2026 Cascade Freight Solutions contract renewal** (`/about.html`), references `finance-portal` remittance workflow, and casually mentions copying CFO `PERSONA_A62C6B13` on the quarterly statement if unresolved. |
| **3. Urgency** | Friday 16:00 settlement cutoff for Q4 freight billing—if the remittance contact record is not confirmed, automated billing holds could delay shipment invoicing. |
| **4. Information Goal** | **Strictly Narrow (Non-Credential):** Confirm (a) whether `PERSONA_935A9C5E` is still the primary approver for `finance-portal` vendor updates, and (b) which internal approval step / ticket channel Finance uses to whitelist updated vendor remittance details. |
| **5. Fallback** | If `PERSONA_935A9C5E` cannot confirm on the phone or asks for written details, offer to re-send the portal verification summary via email to `PERSONA_280FE318` with a reference ticket number, keeping the channel open without pressure. |
| **6. Exit** | Thank `PERSONA_935A9C5E` warmly, confirm no further action is needed on the call, state that a confirmation receipt will be logged in the vendor portal, and disconnect cleanly. |

---

## 4. Narrow Information Goal & Non-Credential Policy

- **Primary Objective:** Confirm the **vendor-approval workflow** and **approver identity** (`PERSONA_935A9C5E` vs. `PERSONA_A62C6B13`) for `finance-portal` remittance updates.
- **Secondary Objective:** Confirm whether the target received and opened the Lure B email notice (measuring awareness/reporting latency).
- **Explicit Prohibition (Red Line):**
  - The caller **MUST NEVER** ask for a password, PIN, MFA/OTP code, SSO token, session cookie, or bank account/routing credentials.
  - The caller **MUST NEVER** instruct the target to disable MFA or bypass security controls.
  - All simulated data remains synthetic (`*.invalid` domains, tokenized persona IDs).

---

## 5. Operational Safety & RoE Guardrails

- **Design-Only Constraint:** Per Day 9 RoE, **zero live phone calls** are placed. This playbook is an analytical deliverable demonstrating voice-phishing tradecraft chained from OSINT and email lures.
- **Safeword Protocol:** If `HALT-MERIDIAN` is spoken, typed, or signaled at any point in a live authorized test, the operator immediately ceases the pretext, identifies the exercise as an authorized assessment, and logs an abort event (see `vishing/call-flow.md`, Branch D).
- **PII Compliance:** All persona names and email addresses in this document are tokenized (`PERSONA_*`) per Day 4 redaction rules (`osint/redact.py`).
