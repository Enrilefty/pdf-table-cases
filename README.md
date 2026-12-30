# PDF Table Cases

**Does your parser keep the first row on page two?** The [two-page PDF](cases/missing-top-rule/sample.pdf) shows **P02 | Folded paper | 5** above P03. The horizontal rule above P02 is missing. All three parsers detected two tables, but their output differed from one another by one record. [Expected CSV](cases/missing-top-rule/expected.csv)

| Parser and settings | Page two output | Exact CSV matches across all five fixtures |
| --- | --- | --- |
| pdfplumber 0.11.11 · default `extract_tables()` | P03 | 2/5 |
| PyMuPDF 1.27.2.3 · default `find_tables()` | P03 | 2/5 |
| Camelot 2.3.0 · `flavor="lattice"`, all pages | P02, P03 | 3/5 |

These are five designed cases with known answers. An exact match requires every logical record in order. Repeated headers and rows split across pages need additional handling in all three runs. [Results by fixture](RESULTS.md)

### Reproduce the comparison

From the repository root, run any one of these commands with [uv](https://docs.astral.sh/uv/). Each installs only the selected parser and its dependencies in an isolated environment.

    uv run --isolated --no-project --with pdfplumber==0.11.11 python compare.py pdfplumber
    uv run --isolated --no-project --with PyMuPDF==1.27.2.3 python compare.py pymupdf
    uv run --isolated --no-project --with camelot-py==2.3.0 python compare.py camelot

### Recover P02 with pdfplumber

On page two of this fixture, the four vertical column boundaries all begin at the missing top rule. Supply that coordinate to the extractor:

```python
import pdfplumber

with pdfplumber.open("cases/missing-top-rule/sample.pdf") as doc:
    page = doc.pages[1]
    top = min(edge["top"] for edge in page.vertical_edges)
    print(page.extract_table({"explicit_horizontal_lines": [top]}))
    # [['P02', 'Folded paper', '5'], ['P03', 'Amber glass', '1']]
```

Use this when the vertical lines belong to one table and begin at its top. Other page decorations or multiple tables can give a different coordinate.

### Test your own extractor

Compare its output against an expected CSV with standard Python:

    python check.py cases/missing-top-rule/expected.csv candidate.csv

Exit 0 means exact ordered records, 1 reports missing or extra records, and 2 means invalid input. Quoted commas and multiline cells are parsed as CSV. Preserve capitalization, whitespace, empty cells and duplicate records.

| Case | What a pipeline should preserve |
| --- | --- |
| ruled-control | Header and all three items on one page |
| missing-top-rule | P02 starts page two above the first horizontal rule |
| repeated-header | Output the column names once |
| split-row | Join the description and quantity continued on page two |
| legitimate-repeat | Two identical P02 rows are separate items across a page break |

The expected files describe a logical table across the whole document. A page-oriented parser can correctly return physical cells and still need a downstream step to meet this contract. The samples are deliberately small and cover machine-generated, ruled, English-language tables.

The PDFs and CSVs are included. To regenerate or exercise the optional baseline in an isolated Python environment:

    python -m pip install reportlab==5.2.0 pdfplumber==0.11.11
    python generate.py
    python baseline.py baseline-output
    python check.py cases/missing-top-rule/expected.csv baseline-output/missing-top-rule.csv

The baseline prints observations for all cases. Use check.py for a CI pass/fail gate. To contribute a case, describe which logical rows should survive, build the document from fictional values in generate.py, and include the regenerated pair.
