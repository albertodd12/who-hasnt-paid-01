"""Write the one-formula entry text to the output directory."""

import os

ENTRY = 'Who hasn\'t paid? (Google Sheets)\n\nPaste in D1:\n=IFERROR(SORT(UNIQUE(FILTER(A2:A,(A2:A<>"")*ISNA(MATCH(A2:A,B2:B,0))))),"All paid")\n\nExample (A Orders, B Paid):\nAna    | Budi\nBudi   | Dedi\nAna    |\nCitra  |\nDedi   |\nResult in D1:D2: Ana, then Citra.\n\nWhen to use: any "who is missing from list B?" chase — orders vs payments, RSVPs vs check-ins, stock vs counts. Replaces an hour of ticking names off by eye: no helper column, nothing dragged down 500 rows. Add rows and the missing list rebuilds itself, deduped, A-Z.\n\nError checklist:\n- #REF! = cells below D1 not empty; clear them so the result can spill.\n- Nobody missing is fine: FILTER finds nothing, IFERROR shows "All paid".\n- Listed though they paid: trailing space or spelling differs ("Ana S." vs "Ana"). MATCH ignores case, not spaces — standardise both lists.\n- IDs stored as text never match real numbers: format both columns alike, re-enter odd ones.\n- Header listed as unpaid: keep ranges from row 2 (A2:A, B2:B) as written.\n'


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    for name in os.listdir(out):
        path = os.path.join(out, name)
        if os.path.isfile(path):
            os.remove(path)
    target = os.path.join(out, "entry.txt")
    with open(target, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
