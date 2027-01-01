# DIN 5008 Formatting, German ATS Traps & 100-Point Scoring Rubric

## 1. DIN 5008 & A4 Technical Formatting Standards

- **Page Size:** Strictly **DIN A4** (`210 x 297 mm` / `595 x 842 pt`). Flag US Letter (`612 x 792 pt`) immediately for German applications.
- **Margins:** Clean, balanced margins (ideally `15 to 25 mm` all around; never cram text to the physical edge of the page).
- **Typography:** Single clean font family (`Latin Modern`, `Inter`, `Calibri`, `Arial`, `Helvetica`, `Roboto`). Body size `10 to 11 pt` (never below `9.5 pt`). Avoid decorative display fonts.
- **Dates:** Consistent `MM/YYYY -- MM/YYYY` or `MM/YYYY -- heute` (`MM/YYYY -- Present` in EN). Avoid mixing `Oct 2025` and `10/2025` on the same CV.
- **Numbers & Decimals:**
  - **German CV:** Comma for decimals (`1,8 s`, `Note: 1,7`), dot or space for thousands (`1.317`), space before `%` (`96 %`).
  - **English CV:** Point for decimals (`1.8s`), comma for thousands (`1,317`), no space before `%` (`96%`).
- **Phone Formatting (DIN 5008):** Clean international format with country code, e.g., `+49 170 1234567`.
- **File Naming:** `Vorname_Nachname_Lebenslauf.pdf` (DE) or `FirstName_LastName_CV.pdf` (EN). Flag generic names like `resume.pdf` or `CV_final_v4.pdf`.

## 2. German ATS Traps (Personio, SAP SuccessFactors, d.vinci, Softgarden, Workday)

| Trap | Affected German ATS | Why It Fails | Fix |
| :--- | :--- | :--- | :--- |
| **2-column sidebar layout (Canva, Word text boxes)** | SAP SuccessFactors, d.vinci, Softgarden | Parsers read horizontally across columns, merging unrelated dates, skills, and bullets into gibberish. | Use a clean **1-column** layout with right-aligned dates via tab stops or simple `tabular*`. |
| **Skill bars, star ratings, donut charts** | All ATS + human recruiters | Graphics carry zero extractable text and arbitrary ratings ("4/5 stars in SQL") lack credibility in Germany. | Use text with standard German/English proficiency tiers (`sehr gute Kenntnisse`, `gute Kenntnisse`, `Grundkenntnisse`). |
| **Scanned / rasterized PDF or outlined fonts** | All ATS | Zero selectable text -> parser extracts an empty document -> automatic rejection. | Export directly as vector PDF from LaTeX, Word, or Google Docs with embedded Unicode fonts (`\pdfgentounicode=1`). |
| **Contact details inside PDF header/footer frames** | Personio, Workday | Many parsers strip header/footer bounding boxes, losing the candidate's email and phone number. | Place name, phone, email, city, and links inside the **main document body** at the top of page 1. |
| **Icon fonts (FontAwesome glyphs) without text labels** | SAP, d.vinci, Personio | Glyphs extract as tofu squares (`\uf095`) or garbled characters next to email/URLs. | Use plain text labels (`LinkedIn:`, `GitHub:`, `Portfolio:`) and plain text URLs. |
| **Heavy nested tables / Word frames** | d.vinci, SAP SuccessFactors | Cell reading order scrambles chronologically or drops nested bullet content. | Keep layout flat; use standard lists and headings. |
| **Non-standard section names** | All ATS | Creative headings like "My Journey" or "Superpowers" fail ATS section classifiers. | Use standard headings (`Studium`, `Berufserfahrung`, `Ausgewählte Projekte`, `Technische Kenntnisse`, `Sprachen`). |
| **Broken Unicode / missing umlauts** | Personio, SAP | `ä, ö, ü, ß` garbling into `Ã¤` or broken ligatures ruins keyword matching. | Compile with UTF-8 + `T1` fontenc + `\input{glyphtounicode}`. |

## 3. 100-Point Deterministic Scoring Rubric

Every critique MUST score all 6 categories explicitly, sum them accurately to `/100`, and justify every deducted point with concrete evidence from `audit_cv.py` or the CV text.

| Category | Max Points | What Earns Full Score | Common Deductions |
| :--- | :---: | :--- | :--- |
| **1. ATS Parseability & Technical Hygiene** | **20** | A4 paper, 100% selectable Unicode text, single-column reading order, no skill bars or raster images (except optional clean headshot), contact info in body, clean file name. | -8 rasterized/unparseable; -5 two-column scramble; -4 skill bars/stars; -3 US Letter size; -2 garbled symbols/emojis; -2 contact info missing/broken. |
| **2. German Cultural & Target-Company Fit** | **15** | Matches chosen archetype (Konzern/Mittelstand/ÖD vs. Startup/International), AGG-safe, consistent register, appropriate photo/personal-data handling. | -5 major archetype mismatch (e.g., selfie + casual tone for Konzern, or overly stiff outdated footer for startup); -4 hype/fluff; -3 AGG privacy clutter. |
| **3. Timeline Integrity & Structure** | **15** | Strict reverse-chronological order, consistent `MM/YYYY` format, zero unexplained gaps > 3 months, balanced visual density, fits target page budget (1 page for students/grads). | -5 overflow onto page 2 by a few lines (orphan lines); -4 unexplained gap > 3 months; -3 inconsistent date formats; -3 wall of text / tiny font (< 9.5 pt). |
| **4. Impact, Specificity & Technical Proof** | **25** | Concrete deliverables, clear problem solved, real metrics or verification proof (tests, scale, latency, users, scope), tech stack tied directly to outcomes. | -8 purely generic task descriptions ("worked on backend"); -6 zero proof/metrics/deliverables; -5 buzzword soup without substance; -4 missing live/GitHub links for technical projects. |
| **5. Language Quality & Wording** | **15** | Natural German *Nominalstil* (or strong English action verbs), zero grammar/spelling/umlaut errors, zero Denglisch or literal calques, consistent decimal/punctuation style. | -5 grammar/spelling typos; -4 awkward literal translations or Denglisch; -3 US hype clichés ("passionate rockstar"); -3 mixing `Ich`-style with *Nominalstil* or inconsistent tenses. |
| **6. Role Relevance & Keyword Alignment** | **10** | Headline, projects, coursework, and skills clearly match target role (and JD keywords if provided); highest-signal items placed in top half of page 1. | -5 buried relevance (best project or degree pushed to bottom); -3 missing core role keywords present in candidate's background; -2 unfocused headline. |

### Score Bands
- **90–100:** Interview-ready for target German archetype. Minor micro-polish only.
- **75–89:** Strong foundation; fix targeted high-leverage deductions before mass-applying.
- **60–74:** Solid raw material, but noticeable ATS, wording, or impact leaks are costing interviews.
- **< 60:** Major structural, ATS, or cultural overhaul needed before sending applications.
