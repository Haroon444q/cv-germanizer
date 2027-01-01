# Changelog

All notable changes to `cv-germanizer` will be documented in this file.

## [1.0.0] - 2027-01-01

### Added
- Initial public release of `cv-germanizer`.
- 8-stage guardrailed German CV audit-and-fix pipeline (`SKILL.md`) with strict lazy-loading of reference guides.
- Two-step post-critique flow: Step 7A (scope and output selection) and Step 7B (single-turn selectable `[X]` checklist with implicit `pass` and zero hallucination).
- Deterministic Python auditor (`scripts/audit_cv.py`) supporting `.pdf` and `.docx` extraction, DIN A4 check, German ATS reading-order and contact checks, `> 3 months` chronological gap detection, JD keyword overlap, JSON output, and PNG page rendering.
- Four reference guides covering employer culture & AGG (`german_culture_matrix.md`), DIN 5008 & German ATS scoring (`din5008_ats_rubric.md`), student/international rules including Modified Bavarian Formula & `§ 16b AufenthG` (`student_international_guide.md`), and DE/EN wording anti-patterns with 28 rewrites (`wording_antipatterns_de_en.md`).
- Safe Stage 8 LaTeX rules: DIN 5008 `geometry` margins, `{\small ...}` scoping, `Underfull \hbox` check, no redundant section lead-in labels, and non-binding `ca.` / `approx.` GPA conversion phrasing.
- Dummy Daniela Morales test fixtures in `examples/`.
