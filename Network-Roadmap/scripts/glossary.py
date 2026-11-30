#!/usr/bin/env python3
"""ใส่คำอธิบายศัพท์เฉพาะลงในบทเรียน (อ่านศัพท์จาก ../glossary.yaml)

สิ่งที่ทำกับแต่ละบท (lessons/L*.md):
  1. ครั้งแรกที่ศัพท์ปรากฏในแต่ละหัวข้อ "## ..." จะต่อท้ายด้วย *(คำอธิบายสั้น)*
     - ครั้งแรกของบท: *(ชื่อเต็ม: คำอธิบาย)*  หัวข้อถัดไป: *(คำอธิบาย)*
  2. ใส่ตาราง "📘 คำศัพท์ในบทนี้" ต่อจากกล่องสรุปต้นบท (ระหว่าง <!-- glossary:start/end -->)
  3. สร้าง GLOSSARY.md เรียง A–Z พร้อมบทที่พบ

รันซ้ำได้เสมอ (idempotent): สคริปต์ลบคำอธิบาย/ตารางเดิมที่มันใส่ไว้ก่อน แล้วใส่ใหม่ตาม glossary.yaml

ไม่แตะ: code block, `inline code`, หัวข้อ (#), แถวตาราง, ลิงก์, แท็ก HTML, ส่วนก่อนหัวข้อ ## แรก
และไม่ใส่ซ้ำถ้าศัพท์นั้นมีวงเล็บอธิบายอยู่แล้ว เช่น "VLAN (Virtual LAN)" หรือ "Dynamic Host ... (DHCP)"

ใช้:  python3 scripts/glossary.py            # เขียนไฟล์
      python3 scripts/glossary.py --check    # แค่รายงาน ไม่เขียน
"""
from __future__ import annotations

import argparse
import glob
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
LESSONS = ROOT / "lessons"
GLOSSARY_YAML = ROOT / "glossary.yaml"
GLOSSARY_MD = ROOT / "GLOSSARY.md"

START, END = "<!-- glossary:start -->", "<!-- glossary:end -->"
BLOCK_RE = re.compile(re.escape(START) + r".*?" + re.escape(END) + r"\n*", re.S)
# a gloss is " *( ... )*" that is not part of bold (** ... **)
GLOSS_RE = re.compile(r" \*\((?!\*)[^*\n]{1,300}?\)\*")
WORD = r"A-Za-z0-9_\-/"


class Term:
    def __init__(self, d: dict):
        self.term: str = str(d["term"])
        self.full: str = str(d.get("full") or "")
        self.th: str = str(d["th"])
        self.ci: bool = bool(d.get("ci", False))
        self.also: list[str] = [str(a) for a in d.get("also", []) or []]

    def gloss(self, first: bool) -> str:
        if first and self.full:
            return f"{self.full}: {self.th}"
        return self.th


def load_terms(path: Path = GLOSSARY_YAML) -> list[Term]:
    return [Term(d) for d in yaml.safe_load(path.read_text(encoding="utf-8"))["terms"]]


def build_matcher(terms: list[Term]) -> tuple[re.Pattern, dict[str, Term]]:
    """One regex for all spellings; longest first so 'Segment Routing' wins over 'Segment'."""
    spellings: list[tuple[str, Term]] = []
    for t in terms:
        for s in [t.term, *t.also]:
            spellings.append((s, t))
    spellings.sort(key=lambda x: -len(x[0]))
    lookup: dict[str, Term] = {}
    alts = []
    for i, (s, t) in enumerate(spellings):
        name = f"t{i}"
        lookup[name] = t
        body = re.escape(s).replace(r"\ ", r"[ \-]")  # "Full duplex" also matches "Full-duplex"
        alts.append(f"(?P<{name}>(?i:{body}))" if t.ci else f"(?P<{name}>{body})")
    pat = re.compile(rf"(?<![{WORD}.])(?:{'|'.join(alts)})(?![{WORD}])")
    return pat, lookup


# spans in a line that must not be touched
MASK_RE = re.compile(r"`[^`]*`|\[[^\]]*\]\([^)]*\)|<[^>]*>|https?://\S+")


def scan_line(line: str, pat: re.Pattern, lookup: dict[str, Term]):
    """Yield (start, end, Term) for every term occurrence outside masked spans."""
    masked = [(m.start(), m.end()) for m in MASK_RE.finditer(line)]
    for m in pat.finditer(line):
        if any(a <= m.start() < b for a, b in masked):
            continue
        yield m.start(), m.end(), lookup[m.lastgroup]


def line_kind(line: str) -> str:
    s = line.lstrip()
    if s.startswith("#"):
        return "heading"
    if s.startswith("|"):
        return "table"
    if s.startswith("<!--"):
        return "comment"
    if s.startswith(("➡️", "⬅️", "🎉")):
        return "nav"
    return "text"


def strip_glossary(text: str) -> str:
    text = BLOCK_RE.sub("", text)
    out, in_code = [], False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            in_code = not in_code
        out.append(line if in_code else GLOSS_RE.sub("", line))
    return "\n".join(out)


def annotate(text: str, pat, lookup) -> tuple[str, list[Term], int]:
    """Return (new text, terms in order of first appearance, number of glosses added)."""
    lines = text.split("\n")
    seen_lesson: set[int] = set()
    order: list[Term] = []
    section: set[int] | None = None   # None = before the first "## "
    in_code = False
    added = 0
    for i, line in enumerate(lines):
        if line.lstrip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        kind = line_kind(line)
        if kind == "heading" and re.match(r"\s*##\s", line):
            section = set()
        hits = list(scan_line(line, pat, lookup))
        for _, _, t in hits:          # terms list counts headings/tables/intro too
            if id(t) not in seen_lesson:
                seen_lesson.add(id(t))
                order.append(t)
        if section is None or kind != "text":
            if section is not None:
                section.update(id(t) for _, _, t in hits)
            continue
        inserts = []
        for start, end, t in hits:
            if id(t) in section:
                continue
            section.add(id(t))
            pos = end
            while line[pos:pos + 2] == "**":
                pos += 2
            after = line[pos:pos + 2]
            if after.startswith("(") or after.startswith(" ("):
                continue                                      # already explained: "VLAN (Virtual LAN)"
            if line[start - 1:start] == "(" and line[end:end + 1] == ")":
                continue                                      # "... Protocol (DHCP)"
            if start >= 2 and line[start - 2:start] == "**" and line[pos:pos + 1] == ")":
                continue
            first = id(t) not in _glossed
            _glossed.add(id(t))
            inserts.append((pos, f" *({t.gloss(first)})*"))
        for pos, s in reversed(inserts):
            line = line[:pos] + s + line[pos:]
            added += 1
        lines[i] = line
    return "\n".join(lines), order, added


_glossed: set[int] = set()   # terms already glossed with the full name in the current lesson


def esc(s: str) -> str:
    return s.replace("|", "\\|")


def term_table(terms: list[Term]) -> str:
    rows = [f"| **{esc(t.term)}** | {esc(t.full) or '—'} | {esc(t.th)} |" for t in terms]
    return "\n".join([START, "", "### 📘 คำศัพท์ในบทนี้", "",
                      "> ศัพท์เฉพาะที่พบในบทนี้ (เนื้อหาจะมีคำอธิบายสั้น ๆ ในวงเล็บทุกครั้งที่ศัพท์ปรากฏครั้งแรกของแต่ละหัวข้อ"
                      " · ดูทั้งหมดที่ [อภิธานศัพท์ A–Z](../GLOSSARY.md))", "",
                      "| คำ | ชื่อเต็ม | ความหมาย |", "|---|---|---|", *rows, "", END, ""])


def insert_table(text: str, table: str) -> str:
    """Put the table right after the intro block (H1 + the first blockquote); before the first '## '."""
    lines = text.split("\n")
    first_h2 = next((i for i, l in enumerate(lines) if re.match(r"##\s", l)), len(lines))
    pos = None
    for i in range(1, first_h2):
        if lines[i].startswith(">"):
            j = i
            while j < first_h2 and lines[j].startswith(">"):
                j += 1
            pos = j
            break
    if pos is None:
        pos = 1
    head, tail = lines[:pos], lines[pos:]
    while tail and tail[0].strip() == "":
        tail.pop(0)
    return "\n".join(head + ["", table] + tail)


def lesson_paths() -> list[Path]:
    return sorted((Path(p) for p in glob.glob(str(LESSONS / "L[0-9][0-9]*.md"))), key=lesson_no)


def lesson_no(p: Path) -> int:
    return int(re.match(r"L(\d+)", p.name).group(1))


def write_glossary_md(terms: list[Term], where: dict[int, list[int]], files: dict[int, Path]) -> None:
    used = [t for t in terms if where.get(id(t))]
    used.sort(key=lambda t: t.term.lower())
    out = ["# 📚 อภิธานศัพท์ A–Z (Glossary)", "",
           f"> ศัพท์เฉพาะ {len(used)} คำที่ใช้ในบทเรียน Level 1–100 พร้อมชื่อเต็ม ความหมายสั้น ๆ และบทที่พบ",
           "> (บทแรกที่พบเป็นลิงก์) · ไฟล์นี้สร้างอัตโนมัติจาก [`glossary.yaml`](glossary.yaml)"
           " ด้วย `python3 scripts/glossary.py` — แก้คำอธิบายที่ glossary.yaml แล้วรันใหม่", ""]
    letters = []
    for t in used:
        c = t.term[0].upper()
        c = c if c.isalpha() else "#"
        if c not in letters:
            letters.append(c)
    out.append(" · ".join(f"[{c}](#{c.lower() if c != '#' else 'ตัวเลข'})" for c in letters))
    cur = None
    for t in used:
        c = t.term[0].upper()
        c = c if c.isalpha() else "#"
        if c != cur:
            cur = c
            out += ["", f"## {c if c != '#' else 'ตัวเลข'}", "", "| คำ | ชื่อเต็ม | ความหมาย | พบในบท |", "|---|---|---|---|"]
        ls = where[id(t)]
        first = files[ls[0]]
        more = ", ".join(f"L{n:02d}" for n in ls[1:6]) + (f" …(+{len(ls) - 6})" if len(ls) > 6 else "")
        found = f"[L{ls[0]:02d}](lessons/{first.name})" + (f", {more}" if more else "")
        out.append(f"| **{esc(t.term)}** | {esc(t.full) or '—'} | {esc(t.th)} | {found} |")
    out += ["", "---", "", "⬅️ [กลับหน้าหลัก](README.md) · [สารบัญบทเรียน](lessons/README.md)", ""]
    GLOSSARY_MD.write_text("\n".join(out), encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="report only, do not write files")
    args = ap.parse_args()

    terms = load_terms()
    pat, lookup = build_matcher(terms)
    where: dict[int, list[int]] = {}
    files: dict[int, Path] = {}
    total = 0
    for p in lesson_paths():
        n = lesson_no(p)
        files[n] = p
        original = p.read_text(encoding="utf-8")
        clean = strip_glossary(original)
        _glossed.clear()
        new, order, added = annotate(clean, pat, lookup)
        new = insert_table(new, term_table(order)) if order else new
        for t in order:
            where.setdefault(id(t), []).append(n)
        total += added
        if not args.check and new != original:
            p.write_text(new, encoding="utf-8")
        print(f"L{n:02d}: {len(order):3d} terms, {added:3d} glosses  {p.name}")
    if not args.check:
        write_glossary_md(terms, where, files)
    unused = [t.term for t in terms if id(t) not in where]
    print(f"total glosses: {total}; terms used: {len(terms) - len(unused)}/{len(terms)}")
    if unused:
        print("unused terms:", ", ".join(unused))


if __name__ == "__main__":
    sys.exit(main())
