---
name: lesson-glossary
description: Maintain the technical-term glossary of the Network-Roadmap lessons — add/fix a term or its Thai explanation, re-run the annotator that puts *(คำอธิบาย)* after the first mention of each term per ## section, the "📘 คำศัพท์ในบทนี้" table and GLOSSARY.md A–Z. Use for "อธิบายคำศัพท์", "เพิ่มศัพท์", wrong/odd gloss, or after any lesson edit.
---

# Lesson glossary (คำอธิบายศัพท์เฉพาะ)

Files (in `Network-Roadmap/`):
- `glossary.yaml` — source of truth, ~450 terms. One flow-mapping per line, **values always double-quoted** (commas/colons in Thai text break YAML otherwise):
  ```yaml
  - {term: "VLAN", full: "Virtual LAN", th: "การแบ่ง switch เป็นหลายเครือข่ายเสมือนที่แยกกัน"}
  - {term: "Trunk", ci: true, th: "ลิงก์ที่ขน traffic หลาย VLAN พร้อมกันด้วย tag"}
  - {term: "EtherChannel", ci: true, also: ["Port-channel"], th: "..."}
  ```
  `term` case-sensitive unless `ci: true`; `also` = extra spellings; `full` optional; `th` = one short Thai line.
- `scripts/glossary.py` — annotator + `GLOSSARY.md` generator.
- `GLOSSARY.md` — generated A–Z list with lessons where each term appears (first one linked).

## Run

```bash
cd Network-Roadmap
python3 scripts/glossary.py --check   # report only: terms/glosses per lesson, unused terms
python3 scripts/glossary.py           # write lessons + GLOSSARY.md
```

Idempotent: it first strips everything it added (the `<!-- glossary:start/end -->` block and every ` *(...)*`), then re-adds from the YAML. Verify after changes:
- run twice → files identical (md5sum before/after);
- `strip_glossary(file)` equals the pre-glossary text (round-trip).

## What the annotator does (rules — keep them when changing the script)
- Before the first `## ` (title/intro): no glosses; the term table goes right after the intro blockquote.
- In each `## ` section, the first mention of a term gets ` *(full: th)*` the first time in the lesson, ` *(th)*` in later sections.
- Skips: fenced code, `inline code`, links, HTML tags, URLs, headings, table rows, HTML comments, nav lines (➡️ ⬅️ 🎉).
- No gloss if already explained: `VLAN (Virtual LAN)` or `Dynamic Host … (DHCP)`.
- Bold term `**VLAN**` → gloss goes after the closing `**`.
- Word boundaries: not preceded by `[A-Za-z0-9_-/.]`, not followed by `[A-Za-z0-9_-/]` (so `PAN-OS`, `TCP/UDP` don't match `PAN`, `TCP`). Longest spelling wins (`Segment Routing` before shorter terms).
- Lessons are processed in numeric order (L100 after L99, not after L10).

## Choosing terms
- Leave out ambiguous abbreviations whose meaning depends on context — the auto gloss would be wrong: AD (Active Directory / Administrative Distance), DC, DR (Designated Router / Disaster Recovery), SAN (Storage Area Network / Subject Alternative Name), generic "Segment", "Channel", "Stack". Document exclusions in the YAML header comment.
- Before adding a generic English word with `ci: true`, grep its uses: `grep -ho '.\{30\}\bword\b \*(.\{0,10\}' lessons/L*.md` and make sure the explanation fits every context.
- Keep `th` short and context-neutral (e.g. Hash: "ใช้ตรวจความถูกต้องหรือเลือกลิงก์/เส้นทาง").

## In the PDFs
`scripts/build_print.py` reads the generated block/glosses: glosses render small gray (`em.gl`), the term table becomes a 2-column list, and an A–Z appendix (TOC entry, marker `@@GLS@@`) is added to every book. After glossary changes rebuild PDFs (skill `print-lessons-pdf`).
