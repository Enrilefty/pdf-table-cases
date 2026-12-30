# Observed results

Windows, 2026-12-30. Compared pdfplumber 0.11.11 (extract_tables) and PyMuPDF 1.27.2.3 (find_tables followed by extract). For each parser we concatenated the page tables in order, mapped null cells to empty strings and compared with the checked-in logical CSV. Both returned the same results on these five synthetic inputs.

| Input | Result for both |
| --- | --- |
| ruled-control | Exact match |
| missing-top-rule | Missing record 3, P02 / Folded paper / 5 |
| repeated-header | Extra header at record 3 |
| split-row | Two partial records in place of P02 / Folded paper / 5 |
| legitimate-repeat | Exact match including the repeated item |

Plain page extraction does no cross-page cleanup. The repeated header and split row show where an application would need it. Five designed cases cannot estimate performance on customer documents.

Camelot 2.3.0 with `flavor="lattice"` and `pages="all"` matched the expected CSV on ruled-control, legitimate-repeat and missing-top-rule. It returned the same extra header and split item as the other two parsers on the other fixtures. On missing-top-rule, all three detected one table per page. See the README for commands and the separate pdfplumber run with an explicit horizontal line.

The MIT license covers the original scripts, synthetic documents and reference CSVs in this repository.
