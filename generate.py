"""Rebuild the synthetic fixture PDFs and expected logical CSV tables."""
import csv
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas

ROOT = Path(__file__).parent / "cases"
HEADER = ("Item", "Description", "Qty")
A = ("P01", "Blue ribbon", "2")
B = ("P02", "Folded paper", "5")
C = ("P03", "Amber glass", "1")

# Each case separates physical page rows from the expected logical table.
CASES = {
    "ruled-control": ([[HEADER, A, B, C]], [HEADER, A, B, C]),
    "missing-top-rule": ([[HEADER, A], [B, C]], [HEADER, A, B, C]),
    "repeated-header": ([[HEADER, A], [HEADER, B, C]], [HEADER, A, B, C]),
    "split-row": ([[HEADER, A, ("P02", "Folded", "")], [("", "paper", "5"), C]], [HEADER, A, B, C]),
    "legitimate-repeat": ([[HEADER, A, B], [B, C]], [HEADER, A, B, B, C]),
}


def generate():
    for name, (pages, expected) in CASES.items():
        folder = ROOT / name
        folder.mkdir(parents=True, exist_ok=True)
        canvas = Canvas(str(folder / "sample.pdf"), pagesize=(360, 220), invariant=1)
        canvas.setTitle(name)
        canvas.setAuthor("PDF Table Cases")
        for number, rows in enumerate(pages, 1):
            xs = [24, 104, 246, 320]
            top, height = 172, 25
            canvas.drawString(24, 194, f"Paper goods / sheet {number}")
            for x in xs:
                canvas.line(x, top, x, top - len(rows) * height)
            for i in range(len(rows) + 1):
                if name == "missing-top-rule" and number == 2 and i == 0:
                    continue
                y = top - i * height
                canvas.line(xs[0], y, xs[-1], y)
            for i, row in enumerate(rows):
                for x, value in zip(xs, row):
                    canvas.drawString(x + 5, top - i * height - 17, value)
            canvas.showPage()
        canvas.save()
        with (folder / "expected.csv").open("w", newline="", encoding="utf-8") as out:
            csv.writer(out, lineterminator="\n").writerows(expected)


if __name__ == "__main__":
    generate()
