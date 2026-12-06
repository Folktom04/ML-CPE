---
name: print-lessons-pdf
description: Build, check and publish the print-ready A4 PDF books of the Network-Roadmap lessons (Network-Roadmap/print/*.pdf) with scripts/build_print.py — cover, TOC with page numbers, answer key at the back, glossary appendix, no boxes/tables/headings cut across pages. Use for "ปริ้น", "PDF", "จัดหน้ากระดาษ", rebuilding books after lesson changes, or a custom Level range.
---

# Print PDFs of the lessons

Script: `Network-Roadmap/scripts/build_print.py`
Needs: Python `markdown`, `pypdf`, `beautifulsoup4`, `pdfplumber` (+ `pyyaml` for glossary.py); Node + Playwright Chromium (pre-installed in cloud sessions — don't `playwright install`); fonts Noto Sans Thai, DejaVu Sans Mono, an emoji font.

```bash
cd Network-Roadmap
python3 scripts/build_print.py --from 1 --to 6                    # → print/Lessons-L01-L06.pdf
python3 scripts/build_print.py --from 11 --to 20 --out /path/x.pdf
python3 scripts/build_print.py --from 1 --to 100 --no-name-line
```

Output last lines must say `check: no code box, note box or table is split across pages` and no "page numbers shifted" warning.

## Standard book set (print/README.md lists them with page counts)
`L01-L06`, `L07-L10`, then one per Tier `L11-L20` … `L91-L100`, plus combined `L01-L100`.

## How it works (keep when modifying)
- Two passes: pass 1 renders; `find_pages` reads hidden 6pt white markers `@@L05@@`, `@@A05@@` (answers), `@@ANS@@`, `@@GLS@@` from the PDF text; pass 2 fills TOC page numbers and "เฉลยท้ายเล่ม หน้า X".
- `prepare()`: title from H1, `<details>` → answer key, trailing ➡️ nav removed, relative links → plain text, glossary block → 2-column term list.
- `keep_together()` (bs4): drops top-level `<hr>`, wraps tables in `.tablewrap`, groups heading + short lead-in + next block in `.keep`; CSS `break-inside: avoid` on pre/blockquote/tablewrap/keep/li/tr, `break-after: avoid` on headings. `em` with "(…)" text → class `gl` (gray gloss).
- `.lesson`/`.answers` have `padding-top` — otherwise Thai tone marks of the H1 overflow and print a stray mark at the bottom of the previous page.
- Footer via Playwright headerTemplate/footerTemplate (book name + หน้า x / y).
- Multi-tier books: TOC and answer key grouped by Tier (read from Tier file headings "(Level a–b)"); >12 lessons → cover lists Tiers.
- `audit_cuts()` (pdfplumber): a split = filled rect touching the bottom margin on page n AND the top margin on page n+1, or a table whose vertical-border x positions continue across pages. Call `page.close()` per page (the 650-page book otherwise runs out of memory). Don't give a container that may span pages a background fill — it will be reported as a cut.

## Workflow for rebuilding everything
1. Build into the scratchpad, not `print/` (a half-written PDF must never be committed). Run the whole set in **one background command** (`run_in_background`), sequentially; the combined book takes ~25 min (rendering + audit).
2. Watch the log for `wrote|warning|split|Error|Traceback|Killed` lines.
3. When all done: copy into `print/`, verify page counts with pypdf, update `print/README.md` (per-book pages, total, combined size MB).
4. Look at a few pages yourself: `pdftoppm -r 70 -png -f 3 -l 4 book.pdf p` then view the PNGs (cover/TOC, a lesson start, glossary appendix).
5. Commit + push; send the user the main PDFs (SendUserFile).

If an item is reported split: it is usually taller than a page (huge table/code block) — split the content in the lesson, or relax the grouping for that case; re-run and confirm 0.
