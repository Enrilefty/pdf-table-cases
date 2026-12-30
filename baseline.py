"""Default pdfplumber page extraction, concatenated without cleanup."""
import argparse
import csv
from pathlib import Path
import pdfplumber
from check import differences, read_csv

if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("outdir", type=Path, help="new folder for candidate CSVs")
    out = cli.parse_args().outdir
    out.mkdir(parents=True, exist_ok=False)
    for folder in sorted((Path(__file__).parent / "cases").iterdir()):
        actual = []
        with pdfplumber.open(folder / "sample.pdf") as pdf:
            for page in pdf.pages:
                for table in page.extract_tables():
                    actual.extend(tuple(cell or "" for cell in row) for row in table)
        with (out / f"{folder.name}.csv").open("w", newline="", encoding="utf-8") as file:
            csv.writer(file).writerows(actual)
        diff = list(differences(read_csv(folder / "expected.csv"), actual))
        print(folder.name, " | ".join(diff) if diff else "PASS")
