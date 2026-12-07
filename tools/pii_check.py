#!/usr/bin/env python3
"""Personal-data check for documents meant for sharing (SPEC 8.1). Flags, never edits.

A heuristic, not a guarantee: regular expressions catch common formats (UK postcodes and
phone numbers, international +<country code> phone numbers, email addresses, street
addresses, dates of birth). Names, unusual formats and personal facts in prose are not
detected, so a human still reads the document before it is shared.

Usage: pii_check.py <file>
"""
import re, sys

PATTERNS = {
    "uk_postcode": r"\b[A-Z]{1,2}\d[A-Z\d]? ?\d[A-Z]{2}\b",
    "phone": r"(?<!\d)(?:\+44\s?7\d{3}|07\d{3})\s?\d{3}\s?\d{3}(?!\d)",  # UK mobile
    "phone_international": r"(?<![\w+])\+\d{1,3}[\s.-]?(?:\(\d{1,4}\)[\s.-]?)?\d{1,4}(?:[\s.-]?\d{2,4}){2,4}(?!\d)",
    "email": r"\b[\w.+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}\b",
    "street_address": r"\b\d{1,4}\s+[A-Z][a-z]+\s+(Road|Street|Avenue|Lane|Close|Gardens|Way|Place)\b",
    "date_of_birth": r"\b(DOB|date of birth)\b",
}
if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
    sys.exit(__doc__)
text = open(sys.argv[1], errors="ignore").read()
for n, line in enumerate(text.splitlines(), 1):
    for kind, pat in PATTERNS.items():
        if re.search(pat, line, re.I if kind == "date_of_birth" else 0):
            print(f"line {n}: {kind}")
