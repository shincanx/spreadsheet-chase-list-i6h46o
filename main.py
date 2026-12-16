import os
from pathlib import Path

TEXT = """The Monday Chase List (Google Sheets)
A=task, B=due, C=status, from row 2. Paste in any empty cell:
=IFERROR(LET(rows,FILTER(A2:C,(A2:A<>"")*(B2:B<>"")*(B2:B<=TODAY()+7)*(C2:C<>"Done")),SORT(HSTACK(rows,MAP(INDEX(rows,,2),LAMBDA(d,IF(d<TODAY(),"OVERDUE "&TODAY()-d&"d",IF(d=TODAY(),"TODAY","in "&d-TODAY()&"d"))))),2,TRUE)),"Nothing due this week")
When: Monday morning, instead of hand-filtering, sorting and tagging a 200-row task sheet; rebuilds daily.
Example (today 2026-01-05), A|B|C:
Send invoice|2026-01-02|Open
Call landlord|2026-01-05|Open
Renew domain|2026-01-09|Open
Book flights|2026-01-20|Open
Pay rent|2026-01-03|Done
Water plants||Open
Returns:
Send invoice|2026-01-02|Open|OVERDUE 3d
Call landlord|2026-01-05|Open|TODAY
Renew domain|2026-01-09|Open|in 4d
Checklist: blank dues skipped on purpose (blank=1899 without B<>""); text-typed dates never match, re-enter as real dates; status must read Done ("Completed" shows); keep formula outside A:C; commas=en-US locale."""

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(TEXT, encoding="utf-8")
print(len(TEXT))
