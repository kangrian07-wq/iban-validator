#!/usr/bin/env python3
"""Validate IBANs offline (ISO 13616).

Checks structure, the country-specific length for common countries, and
the mod-97 checksum — the check that catches typos before a transfer
bounces. No network, no account lookup. Standard library only.
"""
import argparse, re, sys

LENGTHS = {"AL":28,"AT":20,"BE":16,"CH":21,"CZ":24,"DE":22,"DK":18,"ES":24,
"FI":18,"FR":27,"GB":22,"GR":27,"HU":28,"IE":22,"IT":27,"LU":20,"NL":18,
"NO":15,"PL":28,"PT":25,"RO":24,"SE":24,"SK":24,"TR":26}

def normalize(iban):
    return re.sub(r"\s+", "", iban).upper()

def format_iban(iban):
    s = normalize(iban)
    return " ".join(s[i:i+4] for i in range(0, len(s), 4))

def validate(iban):
    """Return (ok, reason)."""
    s = normalize(iban)
    if not re.fullmatch(r"[A-Z]{2}\d{2}[A-Z0-9]+", s):
        return False, "bad structure (want CC + 2 check digits + account)"
    country = s[:2]
    if country in LENGTHS and len(s) != LENGTHS[country]:
        return False, f"wrong length for {country} (want {LENGTHS[country]}, got {len(s)})"
    if not 15 <= len(s) <= 34:
        return False, "length outside 15-34"
    rearranged = s[4:] + s[:4]
    digits = "".join(str(int(c, 36)) if c.isalpha() else c for c in rearranged)
    if int(digits) % 97 != 1:
        return False, "mod-97 checksum failed"
    return True, "valid"

def main(argv=None):
    p = argparse.ArgumentParser(description="Validate IBANs offline.")
    p.add_argument("ibans", nargs="*", help="IBANs to check (default: read lines from stdin)")
    a = p.parse_args(argv)
    items = a.ibans or [l.strip() for l in sys.stdin if l.strip()]
    all_ok = True
    for iban in items:
        ok, reason = validate(iban)
        all_ok = all_ok and ok
        print(f"{format_iban(iban)}\t{'OK' if ok else 'INVALID: ' + reason}")
    return 0 if all_ok else 1

if __name__ == "__main__":
    raise SystemExit(main())
