"""Build a native-review sheet (.xlsx) for one dialect, covering every
unreviewed item whose base dialect it is (v0.1 and the hard split).

  pip install openpyxl
  python scripts/review_sheet.py egyptian review/egyptian-review.xlsx
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

from arabeval.source import INTENTS, build_items
from arabeval.source_hard import build_hard_items

KIND = {"arabizi": "Arabizi (Latin letters)", "codeswitch": "mixed with French/English"}
HOWTO = ("How: read each message as a customer from your region would write it to a company's support chat. "
         "In column H pick OK, FIX or REJECT. If FIX, write your version in column I: keep the same meaning and "
         "numbers, and keep the trap if column G names one. Column E shows the same request in formal Arabic (MSA).")


def main(dialect, out):
    rows = []
    for split, items in (("v0.1", build_items()), ("hard", build_hard_items())):
        msa = {r["id"].rsplit("__", 1)[0]: r["text"] for r in items if r["variety"] == "msa"}
        for r in items:
            if r["base_dialect"] == dialect and r["review_status"] == "draft":
                rows.append((split, r, msa[r["id"].rsplit("__", 1)[0]]))
    if not rows:
        print(f"{dialect}: nothing left to review")
        return
    wb = Workbook()
    ws = wb.active
    ws.title = "Review"
    ws.append([HOWTO])
    ws.merge_cells("A1:J1")
    ws["A1"].alignment = Alignment(wrap_text=True)
    ws.row_dimensions[1].height = 60
    ws.append(["#", "id", "type", "customer message", "same request in MSA", "correct answer (intent / slots)",
               "trap it tests", "natural? OK / FIX / REJECT", "your rewrite (if FIX)", "comment"])
    for c in ws[2]:
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor="1F4E79")
        c.alignment = Alignment(wrap_text=True, vertical="top")
    for i, (split, r, msa_text) in enumerate(rows, 1):
        kind = f'{dialect.title()} {KIND.get(r["variety"], "(Arabic script)")}'
        slots = ", ".join(f"{k}={v}" for k, v in r["slots"].items()) or "none"
        traps = "; ".join(t.replace("confusable_intent:", "looks like ").replace("slot_format:", "").replace("_", " ")
                          for t in r.get("traps", [])) or "-"
        ws.append([i, r["id"], f"{kind}, {split}", r["text"], msa_text,
                   f'{r["intent"]} ({INTENTS[r["intent"]]}) / {slots}', traps, "", "", ""])
    dv = DataValidation(type="list", formula1='"OK,FIX,REJECT"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"H3:H{2 + len(rows)}")
    for col, w in zip("ABCDEFGHIJ", [4, 34, 26, 55, 45, 40, 26, 14, 45, 30]):
        ws.column_dimensions[col].width = w
    for row in ws.iter_rows(min_row=3):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
        row[3].font = Font(size=13)
        row[7].fill = PatternFill("solid", fgColor="FFF2CC")
    ws.freeze_panes = "D3"
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    wb.save(out)
    print(f"{dialect}: {len(rows)} items -> {out}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
