# Native-speaker review (required before v1.0 / Hugging Face release)

All 140 items were drafted for this kit and are `review_status: draft`. Before publishing:

- One native reviewer per variety: Tunisian (Omar), Egyptian, Levantine, Gulf. MSA can be checked by any reviewer.
- For each item, check: (1) sounds like a real customer from that region, (2) meaning matches the MSA item, (3) slot values unchanged, (4) Arabizi uses common spelling (3, 7, 9, 5, 2), (5) code-switch mixes the way people really do (French in Maghreb/Lebanon, English in Gulf/Egypt).
- Fix text in `arabeval/source.py`, set reviewed items to `"review_status": "reviewed:<initials>"` (field is set in `build_items`), rerun `python -m arabeval export` and `pytest`.
- Known weak spots to check first: Gulf Arabizi items, Levantine "معاش" for salary (Lebanese usage, Syrian may say راتب), Tunisian "عبد" in speak_to_human.

## Hard split (arabeval/source_hard.py)

70 draft items. Besides the checks above, confirm that each message still reads naturally with its trap (negation, number in words, French weekday) and that the gold intent is the only sensible reading. Mark reviewed rows the same way.

## Review sheets

`python scripts/review_sheet.py <dialect> review/<dialect>-review.xlsx` builds a spreadsheet for one reviewer with every unreviewed item of that dialect (v0.1 and hard split), the MSA version for reference, the gold answer, and an OK / FIX / REJECT column. Needs `pip install openpyxl`.
