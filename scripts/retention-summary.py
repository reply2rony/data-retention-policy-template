#!/usr/bin/env python3
"""Starter learning template: summarise a data-retention register CSV.

Sample / Demo only. Reads the CSV given on the command line (default:
data-retention-policy-template.csv) and prints counts by owner and by
disposal method. It does not delete or change anything.
"""
import csv
import sys
from collections import Counter


def main(path):
    with open(path, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    print(f"Categories: {len(rows)}")
    print("\nBy owner:")
    for owner, count in Counter(r["owner"] for r in rows).most_common():
        print(f"  {owner}: {count}")
    print("\nBy disposal method:")
    for method, count in Counter(r["disposal_method"] for r in rows).most_common():
        print(f"  {method}: {count}")
    holds = sum(1 for r in rows if r["legal_hold_applies"].strip().lower() == "yes")
    print(f"\nCategories where legal hold can apply: {holds}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "data-retention-policy-template.csv")
