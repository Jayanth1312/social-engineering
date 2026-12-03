# Threat Model — Meridian Social Engineering Red Team

> **Status:** Pre-Reconnaissance Hypothesis (Day 1). No active reconnaissance has been performed against the target yet; predictions below will be validated and revised on Day 3.

## Target Overview
- **Website:** http://localhost:8081 (Meridian Outfitters synthetic target)
- **Service:** GoPhish (phishing campaign platform) + MailHog (email sink)
- **Attack Surface:** Email-based social engineering, credential harvesting

## Pre-Recon Role Archetypes & Predicted Lure Themes
| Role Archetype | Persona | Predicted Lure Theme | Likely Influence Principle |
|---|---|---|---|
| Chief Financial Officer (CFO) | Marcus Webb | Urgent wire/invoice approval, quarterly audit sign-off | Authority / Urgency |
| IT / Systems Administrator | Omar Reyes | SSO/VPN certificate expiration, urgent security patch | Urgency / Scarcity |
| Human Resources / People Ops | Priya Nair | Benefits enrollment deadline, updated policy acknowledgment | Authority / Compliance |
| Finance / Payroll Specialist | Lena Fisher | Direct deposit / payroll portal update, vendor bank change | Reciprocity / Urgency |
| Operations / Supply Chain Lead | Kwame Osei | Carrier shipment hold, warehouse portal credential reset | Urgency / Social Proof |
| Marketing / Communications | Dana Brooks | Brand asset portal access, campaign analytics login | Curiosity / Liking |

## Threat Agents
- Attacker: Engagement team simulating a threat actor
- Target: Any persona associated with Meridian Outfitters

## Attack Vectors (Planned)
| Vector | Technique | Description |
|--------|-----------|-------------|
| Email phishing | T1566.002 | Phishing emails with malicious links to GoPhish landing pages |
| Landing page | T1078.001 | Credential harvesting form on GoPhish-hosted landing pages |
| Vishing | T1566.003 | Voice phishing follow-up using pretexts |

## MITRE ATT&CK Scope Matrix
| Stage | Technique ID | Technique Name |
|-------|--------------|----------------|
| Initial Access | T1566.002 | Phishing: Spearphishing Link |
| Execution | T1059.001 | PowerShell |
| Persistence | T1053.005 | Web Shell (lab simulation only) |
| Privilege Escalation | T1068 | Exploitation for Privilege Escalation |
| Defense Evasion | T1036.001 | Match Legitimate Name |
| Credential Access | T1555.001 | Credential In Registry (red team note) |
| Discovery | T1087 | Account Discovery (recon) |
| Lateral Movement | T1021.001 | Remote Services (campaign modeled events) |
| Collection | T1119 | Data from Local System |
| Exfiltration | T1041 | Exfiltrate Over C2 Channel (simulated) |

## ATT&CK Scope Summary
- **Confirmed Techniques:** T1566.002, T1078.001, T1068, T1036.001, T1555.001, T1087, T1021.001, T1119, T1041
- **Lab-Only Constraints:** All payloads fabricated; no real credential use; all data synthetic
- **Safeword:** HALT-MERIDIAN — triggers immediate cease-fire
