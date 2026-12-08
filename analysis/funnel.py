#!/usr/bin/env python3
"""Day 8 Conversion Funnel & A/B Susceptibility Analyzer for Meridian Outfitters."""

import json
import math
import os
from pathlib import Path

os.environ.setdefault("MPLCONFIGDIR", "/tmp/matplotlib-cache")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
CAMPAIGN_DIR = BASE_DIR / "campaign"
ANALYSIS_DIR = Path(__file__).resolve().parent

LURES = {
    "lure_a": {
        "label": "Lure A (Okta SSO & VPN MFA)",
        "short_label": "Lure A: Okta/VPN",
        "csv": CAMPAIGN_DIR / "modeled-events-A.csv",
    },
    "lure_b": {
        "label": "Lure B (Cascade Freight Invoice)",
        "short_label": "Lure B: Cascade",
        "csv": CAMPAIGN_DIR / "modeled-events-B.csv",
    },
}


def compute_funnel(csv_path: Path) -> dict:
    """Compute unique-recipient funnel counts, rates, and susceptibility gap."""
    df = pd.read_csv(csv_path)
    sent = int(df[df["message"] == "Email Sent"]["email"].nunique())
    opened = int(df[df["message"] == "Email Opened"]["email"].nunique())
    clicked = int(df[df["message"] == "Clicked Link"]["email"].nunique())
    submitted = int(df[df["message"] == "Submitted Data"]["email"].nunique())

    if sent == 0:
        raise ValueError(f"No 'Email Sent' events found in {csv_path}")

    open_rate = round((opened / sent) * 100.0, 2)
    click_rate = round((clicked / sent) * 100.0, 2)
    submit_rate = round((submitted / sent) * 100.0, 2)
    susceptibility_gap = round(click_rate - submit_rate, 2)

    return {
        "sent": sent,
        "opened": opened,
        "clicked": clicked,
        "submitted": submitted,
        "open_rate_pct": open_rate,
        "click_rate_pct": click_rate,
        "submit_rate_pct": submit_rate,
        "susceptibility_gap_pct": susceptibility_gap,
    }


def two_proportion_z_test(x1: int, n1: int, x2: int, n2: int) -> dict:
    """Run two-sided two-proportion z-test on submit rates (Lure A vs Lure B)."""
    p1 = x1 / n1
    p2 = x2 / n2
    p_pool = (x1 + x2) / (n1 + n2)
    se = math.sqrt(p_pool * (1.0 - p_pool) * (1.0 / n1 + 1.0 / n2))
    z_score = (p1 - p2) / se if se > 0 else 0.0
    p_value = math.erfc(abs(z_score) / math.sqrt(2.0))
    significant = abs(z_score) >= 1.96

    # Sample size per arm required to detect observed delta at alpha=0.05, power=0.80
    delta = abs(p1 - p2)
    if delta > 0:
        z_alpha = 1.959963984540054
        z_beta = 0.8416212335729143
        required_n = math.ceil(2.0 * p_pool * (1.0 - p_pool) * ((z_alpha + z_beta) ** 2) / (delta ** 2))
    else:
        required_n = None

    return {
        "metric": "submit_rate",
        "alpha": 0.05,
        "critical_z": 1.96,
        "lure_a_rate_pct": round(p1 * 100.0, 2),
        "lure_b_rate_pct": round(p2 * 100.0, 2),
        "difference_pct_points": round((p1 - p2) * 100.0, 2),
        "pooled_proportion": round(p_pool, 6),
        "standard_error": round(se, 6),
        "z_score": round(z_score, 4),
        "abs_z_score": round(abs(z_score), 4),
        "p_value": round(p_value, 4),
        "significant_at_5pct": significant,
        "required_n_per_arm_80pct_power": required_n,
    }


def render_chart(results: dict, out_path: Path) -> None:
    """Render side-by-side bar chart comparing Open, Click, and Submit rates."""
    stages = ["Open Rate (%)", "Click Rate (%)", "Submit Rate (%)"]
    a_vals = [
        results["lure_a"]["open_rate_pct"],
        results["lure_a"]["click_rate_pct"],
        results["lure_a"]["submit_rate_pct"],
    ]
    b_vals = [
        results["lure_b"]["open_rate_pct"],
        results["lure_b"]["click_rate_pct"],
        results["lure_b"]["submit_rate_pct"],
    ]

    x = list(range(len(stages)))
    width = 0.35

    fig, ax = plt.subplots(figsize=(9, 5.5), dpi=150)
    bars_a = ax.bar(
        [i - width / 2 for i in x],
        a_vals,
        width,
        label=LURES["lure_a"]["label"] + f" (N={results['lure_a']['sent']})",
        color="#2563eb",
        edgecolor="#1e3a8a",
    )
    bars_b = ax.bar(
        [i + width / 2 for i in x],
        b_vals,
        width,
        label=LURES["lure_b"]["label"] + f" (N={results['lure_b']['sent']})",
        color="#ea580c",
        edgecolor="#9a3412",
    )

    for bar in list(bars_a) + list(bars_b):
        h = bar.get_height()
        ax.annotate(
            f"{h:.1f}%",
            xy=(bar.get_x() + bar.get_width() / 2, h),
            xytext=(0, 4),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=9,
            fontweight="bold",
        )

    ab = results["ab_test"]
    sig_text = "Significant (|z| >= 1.96)" if ab["significant_at_5pct"] else "Not Significant (|z| < 1.96)"
    ax.set_title(
        "Meridian Outfitters — Modeled Conversion Funnel Comparison (Day 8)\n"
        f"Submit Rate A/B Test: z = {ab['z_score']:+.4f}, p = {ab['p_value']:.4f} ({sig_text})",
        fontsize=11.5,
        fontweight="bold",
        pad=14,
    )
    ax.set_ylabel("Percentage of Sent Cohort (%)", fontsize=10)
    ax.set_xticks(x)
    ax.set_xticklabels(stages, fontsize=10)
    ax.set_ylim(0, 102)
    ax.grid(axis="y", linestyle="--", alpha=0.45)
    ax.set_axisbelow(True)
    ax.legend(loc="upper right", frameon=True, fontsize=9)

    fig.tight_layout()
    fig.savefig(out_path, dpi=150)
    plt.close(fig)


def main() -> None:
    lure_a = compute_funnel(LURES["lure_a"]["csv"])
    lure_b = compute_funnel(LURES["lure_b"]["csv"])
    ab_test = two_proportion_z_test(
        lure_a["submitted"],
        lure_a["sent"],
        lure_b["submitted"],
        lure_b["sent"],
    )

    output = {
        "cohort_source": "modeled-events-A.csv & modeled-events-B.csv",
        "lure_a": {"name": LURES["lure_a"]["label"], **lure_a},
        "lure_b": {"name": LURES["lure_b"]["label"], **lure_b},
        "ab_test": ab_test,
    }

    json_path = ANALYSIS_DIR / "funnel.json"
    json_path.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")

    chart_path = ANALYSIS_DIR / "funnel.png"
    render_chart(output, chart_path)

    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
