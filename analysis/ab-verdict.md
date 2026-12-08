# A/B Verdict — Conversion Funnel & Susceptibility Analysis (Day 8)

## 1. Experiment Overview & Cohort Summary
- **Engagement:** Meridian Outfitters Authorized Social Engineering Assessment
- **Data Source:** `campaign/modeled-events-A.csv` and `campaign/modeled-events-B.csv` ($N = 60$ recipients per arm; $N_{\text{total}} = 120$).
  *(Note: Live Day 7 telemetry in `live-A.csv` and `live-B.csv` covers 5 personas per arm, which is too small for inferential testing; statistical analysis is performed on the modeled cohort as specified.)*
- **Arms Tested:**
  - **Lure A:** Okta SSO & VPN Gateway MFA Re-Enrollment Notice (`P1` — internal IT/security authority + urgency)
  - **Lure B:** Cascade Freight Solutions Q4 Remittance & Invoice Portal Update (`P2` — external vendor BEC authority + urgency)

## 2. Conversion Funnel & Susceptibility Gap Results

| Metric | Lure A (Okta SSO & VPN MFA) | Lure B (Cascade Freight Invoice) | Difference (A − B) |
|---|---:|---:|---:|
| **Sent ($N$)** | 60 | 60 | 0 |
| **Opened** | 51 (**85.00%**) | 44 (**73.33%**) | +11.67 pp |
| **Clicked** | 22 (**36.67%**) | 17 (**28.33%**) | +8.34 pp |
| **Submitted** | 7 (**11.67%**) | 8 (**13.33%**) | −1.67 pp |
| **Susceptibility Gap** *(Click % − Submit %)* | **25.00 pp** | **15.00 pp** | +10.00 pp |

- **Funnel Observations:** Lure A generated higher top-of-funnel engagement (85.00% open, 36.67% click) than Lure B (73.33% open, 28.33% click), but exhibited a larger drop-off between click and credential submission (25.00 pp susceptibility gap vs. 15.00 pp for Lure B). At the final conversion stage (credential submission), Lure B recorded 8/60 (13.33%) compared to Lure A's 7/60 (11.67%) — a difference of only 1 recipient.

## 3. Two-Proportion Z-Test (Submit Rate)
- **Null Hypothesis ($H_0$):** $p_A = p_B$ (no difference in credential submission rate between Lure A and Lure B).
- **Alternative Hypothesis ($H_1$):** $p_A \neq p_B$ (two-sided test at $\alpha = 0.05$, critical threshold $|z| \ge 1.96$).
- **Calculations:**
  - $p_A = 7 / 60 = 0.116667$ (11.67%)
  - $p_B = 8 / 60 = 0.133333$ (13.33%)
  - Pooled proportion: $\hat{p} = (7 + 8) / (60 + 60) = 15 / 120 = 0.125000$
  - Standard error: $SE = \sqrt{\hat{p}(1 - \hat{p})(1/60 + 1/60)} = 0.060381$
  - **Test Statistic:** $z = (p_A - p_B) / SE = \mathbf{-0.2760}$ ($|z| = \mathbf{0.2760}$)
  - **Two-Sided $p$-value:** $p = \mathbf{0.7825}$

## 4. Statistical Significance Verdict
- **Result: NOT STATISTICALLY SIGNIFICANT ($|z| = 0.2760 < 1.96$, $p = 0.7825 \ge 0.05$).**
- **No Winner Declared:** Because $|z| = 0.2760$ is far below the 1.96 threshold required for 95% confidence, we **fail to reject $H_0$** and **cannot declare either Lure A or Lure B the winner**. The observed 1.67 percentage-point difference in submit rate (7 vs. 8 submissions out of 60) is indistinguishable from random sampling noise.
- **Power & Required Sample Size:** To reliably detect a 1.67 percentage-point difference around a 12.5% baseline at $\alpha = 0.05$ and 80% statistical power, an engagement would require **$N = 6,181$ recipients per arm** ($12,362$ total). At $N = 60$ per arm, only large effect sizes ($\gtrsim 18$–$20$ pp) can be separated from noise.

## 5. Practical Takeaways & Recommendations
1. **Both Pretext Families Carry Material Risk:** Even without a statistically significant difference between arms, an overall **12.5% credential submission rate** (15/120 across both lures) demonstrates that both internal IT/SSO lures and external vendor/invoice lures pose credible risk to Meridian Outfitters.
2. **Prioritize Phishing-Resistant Controls Over Lure-Specific Training:** Because neither lure category can be safely deprioritized based on this sample, remediation should target the shared failure mode: enforce FIDO2/WebAuthn phishing-resistant MFA on Okta/VPN and implement out-of-band invoice verification for external vendor requests.
3. **Report Uncertainty Honestly:** In executive reporting (Day 10), present the 11.67% vs. 13.33% submit rates as descriptive cohort observations alongside $z = -0.2760$ ($p = 0.7825$), explicitly noting that the sample size ($N = 60$ per arm) does not support ranking one lure above the other.
