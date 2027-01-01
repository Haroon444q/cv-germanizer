# cv-germanizer

![Before and after on a dummy German student CV](assets/before-after.png)

An agent skill that audits, scores, and fixes CVs (*Lebensläufe*) for the **German job market** — including students (*Werkstudent*, *Praktikum*, *HiWi*), graduates, international applicants, and experienced engineers — without US-resume bias.

## Quick install

```bash
npx skills add Haroon444q/cv-germanizer
```

Python dependencies (for PDF/DOCX extraction, ATS checks, and PNG rendering):

```bash
pip install -r requirements.txt
```

## Before and after

| Generic AI / US-resume draft | `cv-germanizer` output |
| :--- | :--- |
| Bright Canva progress bars & star ratings (`★★★★☆`, `92 %`) that break Personio / SAP parsers | Clean single-column DIN A4 layout with standard German proficiency tiers (`sehr gute Kenntnisse`, `gute Kenntnisse`) |
| `Familienstand: Ledig \| Konfession: Katholisch \| Gehaltsvorstellung: 20 €/Std.` | AGG-compliant header with DIN 5008 phone format (`+49 176 44218890`) and clickable links |
| Missing German CEFR level & raw `GPA 3.6/4.0` | Explicit CEFR codes (`Deutsch (B2), Englisch (C1)`) and non-binding Modified Bavarian Formula estimate (`entspricht ca. 1,4 nach Mod. Bayerischer Formel`) |
| Unbelievable hype (`+42 % total revenue in 8 weeks`) and invented placeholder dates | Factual German *Nominalstil* with zero fabricated metrics, dates, or claims |
| Reversed chronology (`2024–2025` above `2025`) and year-only gap traps | Strict reverse-chronological order with automated `> 3 months` gap detection |

## How it works

`cv-germanizer` runs an **8-stage guardrailed pipeline** with strict lazy-loading of reference guides (so it only reads the rules your profile actually needs):

1. **Intake & Context Calibration** — Loads `references/german_culture_matrix.md` only. Detects format (`.tex`, `.pdf`, `.docx`), language (`DE` / `EN`), level, student/international flags, and target employer type (*Konzern/Mittelstand/ÖD* vs. *Tech/Startup*).
2. **Technical, ATS, LaTeX & Timeline Audit** — Loads `references/din5008_ats_rubric.md`. Runs `scripts/audit_cv.py` to verify DIN A4 size, text selectability, ATS reading order (Personio, SAP SuccessFactors, Softgarden, d.vinci, Workday), header/footer contact traps, date consistency, broken glyphs, and timeline gaps (`> 3 months`).
3. **Visual, DIN 5008 & Photo Inspection** — Opens every rendered page PNG (`page_1.png`, ...) to catch column collisions, skill bars, color overload, whitespace issues, and photo framing problems.
4. **German Market & Student Compliance** — Lazy-loads `references/student_international_guide.md` only for students/international candidates. Checks CEFR levels, AGG rules, expected graduation date, role type clarity, `§ 16b AufenthG`, and Modified Bavarian Formula conversion.
5. **Content, Wording & JD Alignment** — Loads `references/wording_antipatterns_de_en.md`. Flags US hype, Denglisch calques, unbacked skill claims, mixed bullet styles, and optional JD keyword gaps.
6. **Concrete Rewrites & Self-Verification** — Drafts `Before -> After` rewrites using `[X]` placeholders for any missing real data (zero fabrication).
7. **Scored Report + Two-Step Approval (`7A` -> `7B`)** — Delivers a `0–100` scorecard, prioritized P0/P1/P2 findings, and `Bewerbungsmappe` checklist. Asks scope (`7A`), then presents one single-turn `[X]` checklist with implicit `pass` (`7B`).
8. **Apply Edits, Compile & Re-Verify (Optional)** — Patches your `.tex`/YAML pipeline or generates a clean DIN A4 standalone `.tex` + compiled `.pdf`, runs `audit_cv.py` again, and inspects the final PNGs.

## Usage

| Task | Example prompt |
| :--- | :--- |
| Audit a PDF CV | `/cv-germanizer path/to/Lebenslauf.pdf` |
| Audit for a specific role & company type | `/cv-germanizer path/to/cv.pdf Werkstudent Backend Mittelstand` |
| Audit against a job description | `/cv-germanizer path/to/cv.pdf path/to/jd.txt` |
| Audit LaTeX source directly | `/cv-germanizer path/to/cv.tex` |
| Natural language trigger | `Critique my German CV for a Werkstudent role in Munich.` |

## Install

### Claude Code

```bash
npx skills add Haroon444q/cv-germanizer
```

Or install manually:

```bash
git clone https://github.com/Haroon444q/cv-germanizer.git
cp -r cv-germanizer .claude/skills/cv-germanizer
pip install -r .claude/skills/cv-germanizer/requirements.txt
```

### Codex

```bash
npx skills add Haroon444q/cv-germanizer -a codex
```

### Cursor

```bash
npx skills add Haroon444q/cv-germanizer -a cursor
```

### Other agents (Antigravity, Gemini CLI, etc.)

```bash
git clone https://github.com/Haroon444q/cv-germanizer.git
cp -r cv-germanizer .agents/skills/cv-germanizer
pip install -r .agents/skills/cv-germanizer/requirements.txt
```

### Claude Desktop (ZIP upload)

1. Download this repository as a ZIP from GitHub (**Code → Download ZIP**).
2. In Claude Desktop, open **Settings → Capabilities → Skills** and upload the ZIP.
3. Install `pymupdf` and `python-docx` locally if running `scripts/audit_cv.py` outside a sandbox.

## Repository layout

```text
cv-germanizer/
├── SKILL.md
├── README.md
├── LICENSE
├── CHANGELOG.md
├── requirements.txt
├── .gitignore
├── assets/                          # Place before-after.png here
├── examples/                        # Dummy Daniela Morales test files only
│   ├── dummy_cv_daniela_morales.pdf
│   └── daniela_morales_fixed.tex
├── scripts/
│   └── audit_cv.py                  # PDF/DOCX extractor, ATS & gap auditor, PNG renderer
└── references/
    ├── german_culture_matrix.md     # Konzern/Mittelstand/ÖD vs. Startup/International + AGG
    ├── din5008_ats_rubric.md        # DIN 5008, German ATS traps, 100-pt rubric
    ├── student_international_guide.md # Werkstudent, Pflichtpraktikum, Bavarian Formula, CEFR, § 16b
    └── wording_antipatterns_de_en.md  # Nominalstil, US-hype flags, 28 Before -> After rewrites
```

## Sources

- DIN 5008 layout and formatting conventions
- German *Allgemeines Gleichbehandlungsgesetz* (AGG, § 1)
- German *Aufenthaltsgesetz* (§ 16b Abs. 3 AufenthG — student work rules)
- *Modifizierte Bayerische Formel* (Kultusministerkonferenz / uni-assist grade conversion guidance)
- Common European Framework of Reference for Languages (CEFR / GER)
- Public German ATS documentation and recruiting guidance (Personio, SAP SuccessFactors, Softgarden, d.vinci, Workday)

## License

MIT License — see [LICENSE](LICENSE).
