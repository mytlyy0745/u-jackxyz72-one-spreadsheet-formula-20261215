"""One spreadsheet formula that saves an hour: judged-artifact entry."""

import os

ENTRY_TEXT = """1) FORMULA - Excel 365, A=customer B=amount, paste D2:
=LET(d,FILTER(A2:B1000,(A2:A1000<>"")*ISNUMBER(B2:B1000)),u,SORT(UNIQUE(INDEX(d,0,1))),HSTACK(u,MAP(u,LAMBDA(c,SUM(FILTER(INDEX(d,0,2),INDEX(d,0,1)=c))))))
Sorted per-customer totals, self-updating - no pivot/manual subtotals.
2) EXAMPLE (Customer|Amount) A2:B9:
Ana|120 Bo|45 Ana|30.5 (blank)|999 Cy|pending Bo|15 Ana|(blank) Cy|20
Result: Ana|150.5; Bo|60; Cy|20
Blanks/text amounts drop first: 999/pending never pollute totals.
3) WHEN: orders/payments exports needing totals you'd rebuild by hand weekly.
4) ERROR CHECKLIST:
- #SPILL!: clear right/below D2; outside A:B or self-feeds.
- Short total? Text amounts ("120") ignored; reformat won't convert, Data>Text to Columns does. Dates in B count.
- "Ana" vs "Ana "=two customers; TRIM first; case ignored.
- Merged names drop: only top counts; unmerge+fill down.
- Row 1001+ missed: raise all three 1000s together or #VALUE!.
- #NAME?: needs 365; older Excel lacks LET/FILTER/HSTACK/MAP."""

assert len(ENTRY_TEXT) <= 1000, f"entry too long: {len(ENTRY_TEXT)} characters"


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY_TEXT)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY_TEXT)
    print(ENTRY_TEXT)
    print(f"{len(ENTRY_TEXT)}/1000 characters")


if __name__ == "__main__":
    main()
