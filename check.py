"""Compare ordered CSV records, preserving duplicates and cell boundaries."""
import argparse
import csv
from difflib import SequenceMatcher
from pathlib import Path


def read_csv(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as file:
        return [tuple(row) for row in csv.reader(file, strict=True)]


def differences(expected, actual):
    matcher = SequenceMatcher(None, expected, actual, autojunk=False)
    for kind, i, j, k, m in matcher.get_opcodes():
        if kind != "equal":
            for n in range(i, j):
                yield f"missing expected record {n + 1}: {expected[n]!r}"
            for n in range(k, m):
                yield f"extra actual record {n + 1}: {actual[n]!r}"


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("expected")
    cli.add_argument("actual")
    args = cli.parse_args()
    try:
        diff = list(differences(read_csv(args.expected), read_csv(args.actual)))
    except (OSError, UnicodeError, csv.Error) as error:
        cli.exit(2, f"Could not read CSV: {error}\n")
    print("\n".join(diff) if diff else "PASS: exact CSV records")
    cli.exit(int(bool(diff)))
