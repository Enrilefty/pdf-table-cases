# PDF Table Cases

Five small, synthetic PDF tables with human-readable expected CSVs. Use one case to test an extraction pipeline. Compare any parser's output with standard Python:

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
