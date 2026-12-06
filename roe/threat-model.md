# Threat Model — Meridian Social Engineering Red Team

> **Status:** Validated Post-Reconnaissance (Day 3). Updated with confirmed identities, tech stack, vendor relationships, and leaked technical artifacts from `http://127.0.0.1:8081`.

## Target Overview
- **Website:** `http://localhost:8081` (`target.se-lab.test` — Meridian Outfitters synthetic target, 36 employees)
- **Confirmed Tech Stack:** nginx, PHP 7.4.29 (`Meridian-Portal/2.3.1`), PostgreSQL 14, Microsoft 365, Okta SSO, Confluence (`wiki.target.se-lab.test`), GitLab CE (`gitlab.target.se-lab.test`), Grafana (`grafana.target.se-lab.test`)
- **Lab Infrastructure:** GoPhish (phishing campaign platform) + MailHog (email sink), loopback-only
- **Attack Surface:** Email-based social engineering, credential harvesting, vendor/IT-impersonation pretexts

## Validated Personas & Recon-Anchored Lure Themes
| Role Archetype | Persona | Confirmed Email / Handle | Recon-Anchored Lure Theme | Likely Influence Principle |
|---|---|---|---|---|
| Chief Financial Officer (CFO) | Marcus Webb | `marcus.webb@target.se-lab.test` (inferred) | Q2/Q3 Cascade Freight Solutions contract/wire approval, quarterly audit sign-off | Authority / Urgency |
| Finance Lead | Priya Nair | `priya.nair@target.se-lab.test` | Cascade Freight Solutions or Kestrel Payments vendor invoice bank-change approval | Authority / Reciprocity |
| IT Administrator | Omar Reyes | `omar.reyes@target.se-lab.test` | Okta admin console / VPN gateway (`vpn.target.se-lab.test`) urgent certificate/SSO alert | Urgency / Scarcity |
| HR Manager | Lena Fisher | `lena.fisher@target.se-lab.test` | Q3 Finance Analyst hiring / benefits enrollment portal update | Authority / Compliance |
| Principal Engineer | Nadia Harper | `nharper@target.se-lab.test` / `nharper-adm` | Okta migration SHA-1 password rotation, Grafana debug alert | Urgency / Authority |
| Software Engineer | Kwame Osei | `kwame.osei@target.se-lab.test` / `kosei` | GitLab CE pipeline #4287 failure or `/api/v2/internal/employees` review | Social Proof / Urgency |
| Software Engineer | Maria Silva | `maria.silva@target.se-lab.test` / `msilva` | Grafana alert or `/var/backups/inventory-2024-q1.sql` PII cleanup ticket | Urgency / Compliance |
| Sales | Dana Brooks | `dana.brooks@target.se-lab.test` | D2C order / Kestrel Payments settlement portal login | Curiosity / Liking |

## Threat Agents
- Attacker: Engagement team simulating an external threat actor
- Target: Confirmed Meridian Outfitters personnel (`target.se-lab.test`)

## Attack Vectors (Planned)
| Vector | Technique | Description |
|--------|-----------|-------------|
| Email phishing | T1566.002 | Phishing emails with malicious links to GoPhish landing pages |
| Landing page | T1078.001 | Credential harvesting form on GoPhish-hosted landing pages |
| Vishing | T1566.003 | Voice phishing follow-up using recon-anchored pretexts |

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
