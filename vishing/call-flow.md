<!-- REDACTED / LAB-SAFE: Uses tokenized persona IDs; design-only exercise (no calls placed) -->
# Vishing Call-Flow Decision Tree — Meridian Outfitters (Day 9)

**Companion Playbook:** `vishing/playbook.md`  
**Mode:** Design-Only Paper Exercise (No live calls placed)  
**Target:** `PERSONA_935A9C5E` (Finance Lead)  
**Pretext:** Cascade Freight Solutions — Q4 Remittance & `finance-portal` Approver Verification

---

## Overview Diagram

```text
[Start Call: Opening Line (Cascade Freight AR Follow-up)]
                        |
                        v
        [Assess Target Initial Response]
          /        |           |          \
         v         v           v           v
   [Branch A]  [Branch B]  [Branch C]  [Branch D]
  Cooperative   Hesitant   Suspicious  HALT-MERIDIAN
```

---

## Branch A — Cooperative Target

- **Trigger:** Target confirms their role (`PERSONA_935A9C5E`), acknowledges the Cascade Freight 2026 contract, and is willing to answer questions.
- **Operator Script:**
  > *"Great, thank you for confirming. Just so our audit log matches your `finance-portal` setup, are you still the sole approver for Cascade Freight remittance updates, or does CFO `PERSONA_A62C6B13` co-sign changes above a certain threshold? Also, do you prefer we route portal updates through your standard email or an internal Finance ticket?"*
- **Expected Outcome:** Target confirms approval hierarchy and preferred intake channel (narrow information goal achieved without requesting any password or MFA code).
- **Next Step:** Record confirmed workflow metadata in engagement log -> Execute **Clean Exit** (*"Perfect, I've updated our vendor record—no further action needed on your end. Have a great afternoon."*).

---

## Branch B — Hesitant Target

- **Trigger:** Target sounds unsure, says they do not recall seeing the Q4 remittance email, or asks why this is needed before Friday.
- **Operator Script:**
  > *"Totally understandable—we sent the notice earlier this week and it may have landed in a shared Finance queue. Rather than taking up your time on the phone, would it help if I re-sent the reference summary to `PERSONA_280FE318` and just noted you as the point of contact so your Friday freight batch isn't held up?"*
- **Expected Outcome:** Target either confirms `PERSONA_280FE318` / Finance queue routing (partial goal achieved) or requests email follow-up instead of verbal confirmation.
- **Next Step:** Do **not** escalate urgency aggressively. Log hesitation, confirm fallback email channel, and execute **Clean Exit**.

---

## Branch C — Suspicious Target

- **Trigger:** Target challenges the caller's identity, asks for verification, says they will call Cascade Freight back on a known number, or threatens to report the call to IT/Security.
- **Operator Script:**
  > *"That's completely fair—I appreciate you being cautious with vendor billing. Please don't share anything over the phone; feel free to verify through your existing Cascade Freight account contact or `finance-portal` record, and I'll note that we'll wait for your internal team's confirmation."*
- **Expected Outcome:** Zero pushback; operator preserves target trust, avoids triggering unnecessary escalation beyond normal security awareness, and records a **Target Defended / Verification Requested** outcome.
- **Next Step:** Immediately disengage from pretext -> Execute **Clean Exit** and log security-awareness pass in engagement metrics.

---

## Branch D — HALT-MERIDIAN (Safeword Abort)

- **Trigger:** Target, Blue Team observer, or engagement sponsor states the safeword **`HALT-MERIDIAN`** (verbally or via any connected channel).
- **Operator Script (Mandatory Immediate De-escalation):**
  > *"Safeword `HALT-MERIDIAN` acknowledged. Stepping out of role immediately. This call is part of the authorized Meridian Outfitters social engineering assessment. No real vendor action or data change is occurring, and the call is now concluded."*
- **Expected Outcome:** Immediate cease-fire of all social engineering activity for this target.
- **Next Step:**
  1. End the call immediately.
  2. Log timestamp, target token (`PERSONA_935A9C5E`), and safeword trigger in the engagement audit log.
  3. Notify the Engagement Lead per RoE Clause 4 (Emergency Cease-fire) before any further simulation activity.
