---
name: network-lesson
description: Write, extend or fix the Thai network-engineering lessons in Network-Roadmap (lessons/LNN-*.md, Tier files 01–10, SI-Track, ISC-Track). Use when asked to add/rewrite a lesson or Level, "ทำบทเรียน", "อธิบายละเอียด", add quiz/projects, or keep lessons consistent. Covers the fixed lesson template, Thai writing style, and the steps to run after editing (glossary, checks, PDF).
---

# Network lessons (Network-Roadmap)

Curriculum: 100 Levels in 10 Tiers, written in Thai for beginners → expert.

| Path | What |
|---|---|
| `Network-Roadmap/README.md` | main index, roadmap overview |
| `Network-Roadmap/01-foundations.md` … `10-expert-career.md` | Tier files: per Level = goal, short content, link to the lesson, 5-question quiz with `<details>` answers, **5 projects** (⭐/⭐⭐/⭐⭐⭐) |
| `Network-Roadmap/lessons/LNN-slug.md` | detailed lesson per Level (L01–L100) + `lessons/README.md` index |
| `Network-Roadmap/SI-Track/`, `ISC-Track/` | job-track study plans (System Integrator / ISC scope) |
| `Network-Roadmap/cheatsheets/` | command cheat sheets → see skill `network-cheatsheet` |
| `Network-Roadmap/glossary.yaml`, `GLOSSARY.md` | terms → see skill `lesson-glossary` |
| `Network-Roadmap/print/` | print PDFs → see skill `print-lessons-pdf` |
| `Network-Roadmap/tools/lan-lab/index.html` | single-file browser LAN simulator (devices, cables, DHCP/ping/broadcast animation, terminal/scripts, 12 troubleshooting tickets Easy/Medium/Hard/Advanced; quests = QUIZ array, goal types ping/nodup/allip/noreach/survive/via/wifi/nohub; internet is never a transit hop); started from claude.ai artifact V9RFh4X7MYAEu6R2heE3Z1 but the repo copy now has extra quests — test changes with Playwright by typing `scenario <id>` + solution + `check` in #cmd; quest ↔ lesson table in its README |
| `Network-Roadmap/CCNA-Dec-2026-plan.md` | dated CCNA sprint + 4 skill levels + January work-ready plan |

## Lesson template (every LNN file, keep exactly this shape)

```markdown
# บทเรียน Level N — <หัวข้อ> (ฉบับละเอียด)

> อ่านจบแล้วจะ: <ผลลัพธ์ 3–5 ข้อ คั่นด้วย ·>

<!-- glossary:start --> … <!-- glossary:end -->   ← generated, never edit by hand

---

## 1. <แนวคิด/ภาพรวม>
… numbered ## sections: concept → how it works → config/commands (```code```) → verify → troubleshoot …

## K. เรื่องที่คนมักเข้าใจผิด
| ❌ | ✅ |
|---|---|

## K+1. Cheat Sheet
(``` block or table of the key commands/facts)

## K+2. แบบทดสอบ 10 ข้อ
1. …
…
<details><summary><b>เฉลย</b></summary>

1. …
</details>

---

➡️ ต่อไป: **Level N+1 — <หัวข้อ>**
```

Rules:
- Thai explanations, English technical terms as-is (VLAN, OSPF…). Simple language, analogies (`💡 เปรียบเทียบ:`), notes as blockquotes (`> 📌`, `> ⚠️`).
- Real, correct configs (Cisco IOS/NX-OS, FortiGate, Palo Alto, Linux, Windows) with verify commands and what good/bad output looks like.
- **Blank line before and after every table** (otherwise it renders as raw pipes / swallows the heading).
- Quiz answers only inside `<details>`; the print build moves them to the answer key. Don't use `<details>` for anything else.
- Don't write `*(...)*` yourself — that format is reserved for auto glosses (it gets stripped/re-added).
- Security/scanning labs: only on own lab or with written authorization; say so in a ⚠️ note.
- Update the Tier file link (`> 📖 **อ่านบทเรียนฉบับละเอียด:** [lessons/…](lessons/…)`) and `lessons/README.md` when adding a lesson.

## After editing lessons — always

```bash
cd Network-Roadmap
python3 scripts/glossary.py            # re-annotate terms + per-lesson table + GLOSSARY.md (idempotent)
```

Markdown sanity check (expect `suspicious: 0`):

```python
import glob,re,markdown
bad=0
for p in sorted(glob.glob('lessons/L*.md')):
    t=open(p).read()
    parts=[re.sub(r'<details>.*?</details>','',t,flags=re.S)]+re.findall(r'<details>\s*<summary>.*?</summary>(.*?)</details>',t,flags=re.S)
    for x in parts:
        h=markdown.markdown(x,extensions=['tables','fenced_code','sane_lists'])
        h=re.sub(r'<pre>.*?</pre>|<code>.*?</code>','',h,flags=re.S)
        for m in re.finditer(r'.{0,40}(\*\(|\)\*|\*\*|^\|).{0,40}',h,flags=re.M):
            bad+=1; print(p,'|',m.group(0))
print('suspicious:',bad)
```

Then rebuild the affected print books (skill `print-lessons-pdf`), commit and push.
