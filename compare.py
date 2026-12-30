"""Compare one installed parser's page tables with the reference CSVs."""
import argparse
from importlib.metadata import version
from pathlib import Path

from check import differences, read_csv


def page_tables(parser, path):
    if parser == "pdfplumber":
        import pdfplumber

        with pdfplumber.open(path) as doc:
            for page in doc.pages:
                yield from page.extract_tables()
    elif parser == "pymupdf":
        import pymupdf

        with pymupdf.open(path) as doc:
            for page in doc:
                for table in page.find_tables().tables:
                    yield table.extract()
    else:
        import camelot

        for table in camelot.read_pdf(str(path), pages="all", flavor="lattice"):
            yield table.df.values.tolist()


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("parser", choices=["pdfplumber", "pymupdf", "camelot"])
    args = cli.parse_args()
    package = "camelot-py" if args.parser == "camelot" else args.parser
    print(package, version(package))
    for case in sorted((Path(__file__).parent / "cases").iterdir()):
        tables = list(page_tables(args.parser, case / "sample.pdf"))
        actual = [tuple("" if cell is None else cell for cell in row)
                  for table in tables for row in table]
        diff = list(differences(read_csv(case / "expected.csv"), actual))
        print(f"{case.name}: {len(tables)} table(s);", " | ".join(diff) or "exact CSV match")
