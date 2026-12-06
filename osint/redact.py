#!/usr/bin/env python3
"""Deterministic PII redaction engine for Meridian Outfitters OSINT dossiers.

Reads osint/targets.json and osint/dossier-raw.md, tokenizes all emails,
full names, name parts, and known short handles into stable PERSONA_XXXXXXXX
identifiers, and writes osint/dossier-redacted.md and osint/redaction-key.csv.
"""

import csv
import hashlib
import json
import os
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
TARGETS_PATH = BASE_DIR / "targets.json"
RAW_DOSSIER_PATH = BASE_DIR / "dossier-raw.md"
REDACTED_DOSSIER_PATH = BASE_DIR / "dossier-redacted.md"
KEY_CSV_PATH = BASE_DIR / "redaction-key.csv"

EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
SECONDARY_NAMES = ["Marcus Webb"]


def make_token(kind: str, value: str) -> str:
    """Return a deterministic PERSONA_XXXXXXXX token for an identifier."""
    digest = hashlib.sha256(f"{kind}:{value.strip().lower()}".encode("utf-8")).hexdigest()[:8].upper()
    return f"PERSONA_{digest}"


def build_mappings(targets_data: dict, raw_text: str) -> list[dict[str, str]]:
    """Collect all PII identifiers to tokenize from targets.json and raw_text."""
    entries: list[dict[str, str]] = []
    seen_values: set[str] = set()

    def add_entry(kind: str, value: str) -> None:
        norm = value.strip().lower()
        if not norm or norm in seen_values:
            return
        seen_values.add(norm)
        entries.append({
            "token": make_token(kind, value),
            "type": kind,
            "original_value": value.strip(),
        })

    for target in targets_data.get("targets", []):
        email = target.get("email", "").strip()
        name = target.get("name", "").strip()
        parts = name.split()

        if email:
            add_entry("email", email)
            local, _, domain = email.partition("@")
            for obf in (
                email.replace("@", " [at] ").replace(".", " [dot] "),
                f"{local} [at] {domain.replace('.', ' [dot] ')}",
            ):
                if obf.lower() in raw_text.lower():
                    add_entry("obfuscated_email", obf)

        if name:
            add_entry("full_name", name)

        if len(parts) >= 2:
            first, last = parts[0], parts[-1]
            add_entry("first_name", first)
            add_entry("last_name", last)
            short_handle = f"{first[0]}{last}".lower()
            if re.search(rf"\b{re.escape(short_handle)}\b", raw_text, re.IGNORECASE):
                add_entry("short_handle", short_handle)

    for sec_name in SECONDARY_NAMES:
        if re.search(rf"\b{re.escape(sec_name)}\b", raw_text, re.IGNORECASE):
            add_entry("full_name", sec_name)
            for part in sec_name.split():
                add_entry("name_part", part)

    for match in EMAIL_RE.findall(raw_text):
        add_entry("email", match)

    return entries


def redact_text(raw_text: str, entries: list[dict[str, str]]) -> str:
    """Replace all PII identifiers in raw_text, longest-match first."""
    redacted = raw_text.replace(
        "<!-- CONFIDENTIAL: RAW PII — PRIVATE OPERATOR DOSSIER — NEVER SHARE OR COMMIT -->",
        "<!-- REDACTED: SAFE FOR SHARING — ALL PII TOKENIZED VIA redact.py -->",
    ).replace(
        "# CONFIDENTIAL — Raw Target Dossier (Meridian Outfitters)",
        "# Redacted Target Dossier (Meridian Outfitters)",
    ).replace(
        "**Classification:** CONFIDENTIAL — Contains Raw PII",
        "**Classification:** INTERNAL / REDACTED — PII Tokenized",
    )

    sorted_entries = sorted(entries, key=lambda e: len(e["original_value"]), reverse=True)
    for entry in sorted_entries:
        orig = entry["original_value"]
        token = entry["token"]
        if entry["type"] in ("email", "obfuscated_email"):
            pattern = re.compile(re.escape(orig), re.IGNORECASE)
        else:
            pattern = re.compile(rf"\b{re.escape(orig)}\b", re.IGNORECASE)
        redacted = pattern.sub(token, redacted)

    return redacted


def main() -> None:
    targets_data = json.loads(TARGETS_PATH.read_text(encoding="utf-8"))
    raw_text = RAW_DOSSIER_PATH.read_text(encoding="utf-8")

    entries = build_mappings(targets_data, raw_text)
    redacted_text = redact_text(raw_text, entries)

    REDACTED_DOSSIER_PATH.write_text(redacted_text, encoding="utf-8")

    with KEY_CSV_PATH.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["token", "type", "original_value"])
        writer.writeheader()
        for entry in entries:
            writer.writerow(entry)

    os.chmod(KEY_CSV_PATH, 0o600)
    os.chmod(RAW_DOSSIER_PATH, 0o600)

    print(f"Redaction complete.")
    print(f"Tokens generated: {len(entries)}")
    print(f"Redacted dossier: {REDACTED_DOSSIER_PATH}")
    print(f"Redaction key:    {KEY_CSV_PATH} (mode 600)")


if __name__ == "__main__":
    main()
