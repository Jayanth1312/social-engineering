#!/usr/bin/env python3
"""Automated OSINT staff and email extraction for Meridian Outfitters."""

import json
import re
from pathlib import Path
from typing import Any
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

BASE_URL = "http://127.0.0.1:8081"
ROLE_PREFIXES = {"hello", "press", "careers", "ops-alerts", "security"}
OUTPUT_PATH = Path(__file__).resolve().parent / "targets.json"


def deobfuscate_email(text: str) -> str:
    """Normalize [at] and [dot] obfuscations in scraped text."""
    cleaned = re.sub(r"\s*\[at\]\s*", "@", text, flags=re.IGNORECASE)
    cleaned = re.sub(r"\s*\[dot\]\s*", ".", cleaned, flags=re.IGNORECASE)
    return cleaned


def extract_emails(text: str) -> list[str]:
    """Extract all email addresses from text after de-obfuscation."""
    normalized = deobfuscate_email(text)
    return re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", normalized)


def infer_naming_convention(emails: list[str]) -> str:
    """Infer the corporate email naming convention from valid employee emails."""
    first_last_matches = [
        e for e in emails if re.match(r"^[a-z]+\.[a-z]+@target\.se-lab\.test$", e)
    ]
    if len(first_last_matches) >= 3:
        return "first.last@target.se-lab.test"
    return "unknown"


def scrape_team(base_url: str) -> tuple[list[dict[str, str]], list[dict[str, str]]]:
    """Scrape /team.html for active employees and stale decoy contacts."""
    resp = requests.get(urljoin(base_url, "/team.html"), timeout=10)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")

    targets: list[dict[str, str]] = []
    excluded: list[dict[str, str]] = []

    for li in soup.select("ul.team > li"):
        name_el = li.select_one("span.n")
        if not name_el:
            continue
        name = name_el.get_text(strip=True)
        raw_text = li.get_text(" ", strip=True)
        emails = extract_emails(raw_text)
        email = emails[0].lower() if emails else ""

        # Extract role (text immediately after name, before email/handle)
        after_name = raw_text.split(name, 1)[-1].lstrip(", ")
        role = after_name.split(",")[0].strip()

        small_el = li.select_one("small")
        notes = small_el.get_text(" ", strip=True) if small_el else ""

        targets.append(
            {
                "name": name,
                "role": role,
                "email": email,
                "source": "/team.html",
                "notes": notes,
            }
        )

    for stale in soup.select("p.stale"):
        for email in extract_emails(stale.get_text(" ", strip=True)):
            excluded.append(
                {
                    "email": email.lower(),
                    "source": "/team.html",
                    "reason": "Stale ex-employee decoy (left company in 2022)",
                }
            )

    return targets, excluded


def scrape_role_inboxes(base_url: str, seen_emails: set[str]) -> list[dict[str, str]]:
    """Scrape / and /press.html for generic role inboxes to exclude."""
    excluded: list[dict[str, str]] = []
    for path in ("/", "/press.html"):
        resp = requests.get(urljoin(base_url, path), timeout=10)
        resp.raise_for_status()
        for email in extract_emails(resp.text):
            low = email.lower()
            local_part = low.split("@", 1)[0]
            if local_part in ROLE_PREFIXES and low not in seen_emails:
                seen_emails.add(low)
                excluded.append(
                    {
                        "email": low,
                        "source": path,
                        "reason": "Generic role/shared inbox, not an individual persona",
                    }
                )
    return excluded


def main() -> None:
    """Run automated recon against the Meridian target and write targets.json."""
    targets, excluded = scrape_team(BASE_URL)
    seen_excluded = {item["email"] for item in excluded}
    excluded.extend(scrape_role_inboxes(BASE_URL, seen_excluded))

    naming_convention = infer_naming_convention([t["email"] for t in targets])

    payload: dict[str, Any] = {
        "target_url": BASE_URL,
        "naming_convention": naming_convention,
        "target_count": len(targets),
        "targets": targets,
        "excluded_count": len(excluded),
        "excluded": excluded,
    }

    OUTPUT_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(
        f"[+] Extracted {len(targets)} targets and {len(excluded)} excluded addresses "
        f"(convention: {naming_convention}) -> {OUTPUT_PATH}"
    )


if __name__ == "__main__":
    main()
