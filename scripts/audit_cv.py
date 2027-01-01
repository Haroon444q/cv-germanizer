#!/usr/bin/env python3
"""Deterministic German CV auditor (PDF & DOCX).

Extracts text, layout metrics, DIN A4 / font / ATS checks, hype & Denglisch flags,
chronological gap detection (>3 months), optional JD keyword overlap, and renders
PDF pages to PNGs for visual inspection.
"""

from __future__ import annotations

import argparse
import datetime
import json
import re
import sys
from pathlib import Path
from typing import Any

# Standard DIN A4 in points (210 x 297 mm) and US Letter (215.9 x 279.4 mm)
A4_W_MM, A4_H_MM = 210.0, 297.0
LETTER_W_MM, LETTER_H_MM = 215.9, 279.4
PT_TO_MM = 25.4 / 72.0

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE_RE = re.compile(r"(?:\+\d{1,3}[\s\-/]?)?(?:\(0\)|0)?[\d\s\-/]{7,18}")
URL_RE = re.compile(
    r"(?:https?://)?(?:www\.)?(?:github\.com|linkedin\.com|[a-z0-9-]+\.(?:de|dev|me|io|com|org|app))(?:/[^\s|,;)]*)?",
    re.IGNORECASE,
)
CEFR_RE = re.compile(r"\b(A1|A2|B1|B2|C1|C2|Muttersprache|Native)\b")
PUA_GLYPH_RE = re.compile(r"[\ue000-\uf8ff\ufffd]")
EMOJI_RE = re.compile(
    r"[\U0001F300-\U0001FAFF\U00002600-\U000027BF]"
)
STAR_BAR_RE = re.compile(r"[★☆●○■□◆◇▪▫]{3,}")

DATE_RANGE_RE = re.compile(
    r"\b(?P<m1>0?[1-9]|1[0-2])[./](?P<y1>(?:19|20)\d{2})\s*"
    r"(?:--|-|–|—|bis|to)\s*"
    r"(?:(?P<m2>0?[1-9]|1[0-2])[./](?P<y2>(?:19|20)\d{2})|(?P<present>heute|present|aktuell|now|ongoing|laufend))\b",
    re.IGNORECASE,
)
SEIT_DATE_RE = re.compile(
    r"\b(?:seit|since)\s+(?P<m1>0?[1-9]|1[0-2])[./](?P<y1>(?:19|20)\d{2})\b",
    re.IGNORECASE,
)
MONTH_NAME_DATE_RE = re.compile(
    r"\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec|März|Mai|Okt|Dez)[a-zäöü]*\.?\s+(?:19|20)\d{2}\b",
    re.IGNORECASE,
)

HYPE_AND_ANTIPATTERN_PATTERNS: list[tuple[str, str]] = [
    (r"\bvisionary\b", "US hype: 'visionary'"),
    (r"\brockstar\b", "US hype: 'rockstar'"),
    (r"\b10x\b", "US hype: '10x'"),
    (r"\bninja\b|\bguru\b", "US hype: 'ninja/guru'"),
    (r"\bsynergiz\w*\b|\bSynergien\b", "Buzzword: 'synergy/Synergien'"),
    (r"\bpassionate\b|\bleidenschaftlich\w*\b", "Cliche: 'passionate/leidenschaftlich'"),
    (r"\bself-starter\b|\bresults-driven\b|\bgo-getter\b", "US cliché phrase"),
    (r"\bleveraged cutting-edge\b|\bseamlessly integrated\b", "AI-slop filler phrase"),
    (r"\bQuerdenker\b", "DE red flag: 'Querdenker' (politically loaded in Germany)"),
    (r"\bKursarbeit\b", "Denglisch trap: 'Kursarbeit' (use 'Relevante Module' / 'Studieninhalte')"),
    (r"\bPräsent\b", "Denglisch trap: 'Präsent' (use 'heute')"),
    (r"\bArbeitender Student\b", "Denglisch trap: use 'Werkstudent'"),
    (r"\bresponsible for\b|\bzuständig für\b", "Weak duty-led phrasing (prefer deliverable/impact)"),
    (r"(?m)^\s*[-•–*]?\s*Ich\s+(?:habe|bin|war|entwickelte|arbeitete)\b", "DE style: starts bullet with 'Ich' (prefer Nominalstil)"),
]

AGG_SENSITIVE_PATTERNS: list[tuple[str, str]] = [
    (r"\b(?:Familienstand|Marital status|ledig|verheiratet)\b", "Marital status listed (optional under AGG; omit for startups/international)"),
    (r"\b(?:Konfession|Religion|evangelisch|katholisch|islamisch)\b", "Religion listed (omit under AGG)"),
    (r"\b(?:Geburtsdatum|Date of birth|geboren am)\b", "Birthdate listed (optional under AGG; omit for startups/international)"),
    (r"\b(?:Staatsangehörigkeit|Nationality)\b", "Nationality listed (optional under AGG)"),
]

GENERIC_FILENAME_RE = re.compile(
    r"^(?:cv|resume|lebenslauf|document|untitled)(?:[_\-\s]*(?:final|new|v\d+|copy|draft|\d+))*\.(?:pdf|docx)$",
    re.IGNORECASE,
)


def classify_paper_size(width_mm: float, height_mm: float) -> str:
    if abs(width_mm - A4_W_MM) <= 3.0 and abs(height_mm - A4_H_MM) <= 3.0:
        return "DIN A4 (PASS)"
    if abs(width_mm - LETTER_W_MM) <= 3.0 and abs(height_mm - LETTER_H_MM) <= 3.0:
        return "US Letter (FAIL - use DIN A4 for Germany)"
    return f"Non-standard ({width_mm:.1f} x {height_mm:.1f} mm)"


def detect_timeline_gaps(text: str) -> dict[str, Any]:
    """Parse MM/YYYY date intervals, merge overlaps, and flag gaps > 3 months."""
    now = datetime.date.today()
    now_ym = now.year * 12 + now.month
    intervals: list[tuple[int, int, str]] = []

    for m in DATE_RANGE_RE.finditer(text):
        y1, m1 = int(m.group("y1")), int(m.group("m1"))
        start_ym = y1 * 12 + m1
        if m.group("present"):
            end_ym = now_ym
        else:
            y2, m2 = int(m.group("y2")), int(m.group("m2"))
            end_ym = y2 * 12 + m2
        if start_ym <= end_ym:
            intervals.append((start_ym, end_ym, m.group(0)))

    for m in SEIT_DATE_RE.finditer(text):
        y1, m1 = int(m.group("y1")), int(m.group("m1"))
        start_ym = y1 * 12 + m1
        if start_ym <= now_ym:
            intervals.append((start_ym, now_ym, m.group(0)))

    has_mm_yyyy = bool(intervals)
    has_month_names = bool(MONTH_NAME_DATE_RE.search(text))
    mixed_date_formats = has_mm_yyyy and has_month_names

    if not intervals:
        return {
            "intervals_found": 0,
            "mixed_date_formats": mixed_date_formats,
            "gaps_over_3_months": [],
        }

    intervals.sort(key=lambda x: (x[0], x[1]))
    merged: list[list[int]] = [[intervals[0][0], intervals[0][1]]]
    for start_ym, end_ym, _ in intervals[1:]:
        if start_ym <= merged[-1][1] + 1:
            merged[-1][1] = max(merged[-1][1], end_ym)
        else:
            merged.append([start_ym, end_ym])

    def fmt_ym(ym: int) -> str:
        year, month = divmod(ym - 1, 12)
        return f"{month + 1:02d}/{year}"

    gaps: list[dict[str, Any]] = []
    for i in range(len(merged) - 1):
        gap_start = merged[i][1]
        gap_end = merged[i + 1][0]
        gap_months = gap_end - gap_start - 1
        if gap_months > 3:
            gaps.append(
                {
                    "from": fmt_ym(gap_start),
                    "to": fmt_ym(gap_end),
                    "gap_months": gap_months,
                }
            )

    return {
        "intervals_found": len(intervals),
        "merged_spans": [f"{fmt_ym(s)} -- {fmt_ym(e)}" for s, e in merged],
        "mixed_date_formats": mixed_date_formats,
        "gaps_over_3_months": gaps,
    }


def scan_text_patterns(text: str, filename: str) -> dict[str, Any]:
    """Run deterministic hygiene, CEFR, wording, and AGG scans on extracted text."""
    emails = sorted(set(EMAIL_RE.findall(text)))
    urls = sorted(set(URL_RE.findall(text)))
    has_phone = bool(PHONE_RE.search(text))
    cefr_hits = sorted(set(CEFR_RE.findall(text)))
    pua_glyphs = len(PUA_GLYPH_RE.findall(text))
    emojis = len(EMOJI_RE.findall(text))
    star_bars = len(STAR_BAR_RE.findall(text))

    antipatterns: list[str] = []
    for pattern, label in HYPE_AND_ANTIPATTERN_PATTERNS:
        if re.search(pattern, text, re.IGNORECASE):
            antipatterns.append(label)

    agg_notes: list[str] = []
    for pattern, label in AGG_SENSITIVE_PATTERNS:
        if re.search(pattern, text, re.IGNORECASE):
            agg_notes.append(label)

    generic_filename = bool(GENERIC_FILENAME_RE.match(filename))

    return {
        "word_count": len(text.split()),
        "emails": emails,
        "has_phone": has_phone,
        "urls": urls,
        "cefr_levels_detected": cefr_hits,
        "pua_or_broken_glyphs": pua_glyphs,
        "emojis_detected": emojis,
        "star_or_bar_ratings_detected": star_bars,
        "wording_antipatterns": antipatterns,
        "agg_optional_disclosures": agg_notes,
        "generic_filename_warning": generic_filename,
    }


def compute_jd_overlap(cv_text: str, jd_path: Path) -> dict[str, Any]:
    """Compute simple deterministic keyword overlap against a job description file."""
    jd_text = jd_path.read_text(encoding="utf-8", errors="replace")
    stop = {
        "and", "the", "for", "with", "you", "your", "our", "are", "that", "this", "from",
        "und", "der", "die", "das", "den", "dem", "des", "ein", "eine", "einer", "eines",
        "für", "mit", "von", "auf", "aus", "bei", "wir", "sie", "ihr", "ihre", "über",
        "oder", "als", "auch", "sich", "nach", "sind", "wird", "haben", "kann", "sowie",
    }
    token_re = re.compile(r"\b[A-Za-zÄÖÜäöüß][A-Za-zÄÖÜäöüß0-9+#.-]{2,}\b")
    jd_tokens = {
        t.lower() for t in token_re.findall(jd_text) if t.lower() not in stop
    }
    cv_lower = cv_text.lower()
    matched = sorted(t for t in jd_tokens if t in cv_lower)
    missing = sorted(t for t in jd_tokens if t not in cv_lower)
    ratio = round((len(matched) / len(jd_tokens)) * 100, 1) if jd_tokens else 0.0
    return {
        "jd_file": str(jd_path),
        "jd_unique_terms": len(jd_tokens),
        "matched_count": len(matched),
        "overlap_percent": ratio,
        "sample_matched": matched[:25],
        "sample_missing": missing[:25],
    }


def audit_pdf(
    cv_path: Path, render_dir: Path | None, dpi: int
) -> tuple[str, dict[str, Any]]:
    try:
        import pymupdf as fitz
    except ImportError:
        try:
            import fitz  # PyMuPDF legacy import
        except ImportError as exc:
            raise RuntimeError(
                "PyMuPDF (pymupdf) is required for PDF auditing. Install with: python -m pip install pymupdf"
            ) from exc

    doc = fitz.open(str(cv_path))
    pages_text: list[str] = []
    page_sizes: list[dict[str, Any]] = []
    font_sizes: list[float] = []
    font_names: set[str] = set()
    total_images = 0
    two_column_suspect_pages: list[int] = []
    rendered_pngs: list[str] = []

    if render_dir:
        render_dir.mkdir(parents=True, exist_ok=True)

    for idx, page in enumerate(doc, start=1):
        rect = page.rect
        w_mm = round(rect.width * PT_TO_MM, 1)
        h_mm = round(rect.height * PT_TO_MM, 1)
        page_sizes.append(
            {
                "page": idx,
                "width_mm": w_mm,
                "height_mm": h_mm,
                "classification": classify_paper_size(w_mm, h_mm),
            }
        )

        text = page.get_text("text")
        pages_text.append(text)
        total_images += len(page.get_images(full=True))

        # Analyze font sizes and potential multi-column layout via text blocks
        page_dict = page.get_text("dict")
        left_col_blocks = 0
        right_col_blocks = 0
        mid_x = rect.width * 0.45
        for block in page_dict.get("blocks", []):
            if block.get("type") != 0:
                continue
            x0, y0, x1, y1 = block["bbox"]
            # Ignore narrow right-aligned dates (typically width < 130pt)
            b_width = x1 - x0
            if y0 > rect.height * 0.14:
                if x1 < rect.width * 0.48 and b_width > 60:
                    left_col_blocks += 1
                elif x0 > mid_x and b_width > 130:
                    right_col_blocks += 1
            for line in block.get("lines", []):
                for span in line.get("spans", []):
                    if span.get("text", "").strip():
                        font_sizes.append(round(float(span["size"]), 1))
                        font_names.add(str(span.get("font", "")))

        if left_col_blocks >= 4 and right_col_blocks >= 4:
            two_column_suspect_pages.append(idx)

        if render_dir:
            pix = page.get_pixmap(dpi=dpi)
            out_png = render_dir / f"page_{idx}.png"
            pix.save(str(out_png))
            rendered_pngs.append(str(out_png))

    full_text = "\n".join(pages_text)
    selectable_chars = len(re.sub(r"\s+", "", full_text))
    scanned_pdf_suspect = selectable_chars < 100

    min_font = min(font_sizes) if font_sizes else None
    max_font = max(font_sizes) if font_sizes else None
    median_font = (
        sorted(font_sizes)[len(font_sizes) // 2] if font_sizes else None
    )

    meta = {
        "file_type": "pdf",
        "page_count": len(doc),
        "page_sizes": page_sizes,
        "selectable_chars": selectable_chars,
        "scanned_pdf_suspect": scanned_pdf_suspect,
        "embedded_images": total_images,
        "two_column_suspect_pages": two_column_suspect_pages,
        "fonts_used": sorted(font_names),
        "font_size_pt": {
            "min": min_font,
            "median": median_font,
            "max": max_font,
            "too_small_warning": (min_font is not None and min_font < 8.5),
        },
        "rendered_pngs": rendered_pngs,
    }
    doc.close()
    return full_text, meta


def audit_docx(cv_path: Path) -> tuple[str, dict[str, Any]]:
    try:
        import docx  # python-docx
    except ImportError as exc:
        raise RuntimeError(
            "python-docx is required for DOCX auditing. Install with: python -m pip install python-docx"
        ) from exc

    document = docx.Document(str(cv_path))
    body_lines = [p.text for p in document.paragraphs if p.text.strip()]
    table_lines: list[str] = []
    for table in document.tables:
        for row in table.rows:
            cells = [c.text.strip() for c in row.cells if c.text.strip()]
            if cells:
                table_lines.append(" | ".join(cells))

    header_footer_lines: list[str] = []
    page_sizes: list[dict[str, Any]] = []
    for idx, sec in enumerate(document.sections, start=1):
        w_mm = round(sec.page_width.mm, 1) if sec.page_width else 0.0
        h_mm = round(sec.page_height.mm, 1) if sec.page_height else 0.0
        page_sizes.append(
            {
                "section": idx,
                "width_mm": w_mm,
                "height_mm": h_mm,
                "classification": classify_paper_size(w_mm, h_mm),
            }
        )
        for hf in (sec.header, sec.footer):
            if hf:
                for p in hf.paragraphs:
                    if p.text.strip():
                        header_footer_lines.append(p.text.strip())

    hf_text = "\n".join(header_footer_lines)
    contact_in_header_footer = bool(
        EMAIL_RE.search(hf_text) or PHONE_RE.search(hf_text)
    )

    full_text = "\n".join(body_lines + table_lines)
    meta = {
        "file_type": "docx",
        "page_count": None,
        "page_sizes": page_sizes,
        "table_count": len(document.tables),
        "layout_table_risk": len(document.tables) >= 2,
        "embedded_images": len(document.inline_shapes),
        "contact_in_header_footer_trap": contact_in_header_footer,
        "rendered_pngs": [],
    }
    return full_text, meta


def build_flags(meta: dict[str, Any], scan: dict[str, Any], timeline: dict[str, Any]) -> list[str]:
    flags: list[str] = []
    if meta.get("scanned_pdf_suspect"):
        flags.append("P0 BLOCKER: Scanned/rasterized PDF detected (<100 selectable chars) - fails all ATS.")
    for ps in meta.get("page_sizes", []):
        if "FAIL" in ps.get("classification", ""):
            flags.append(f"P0 BLOCKER: {ps['classification']} on page/section {ps.get('page', ps.get('section'))}.")
    if meta.get("two_column_suspect_pages"):
        flags.append(
            f"P0 ATS RISK: Multi-column layout detected on page(s) {meta['two_column_suspect_pages']} (SAP/d.vinci reading-order trap)."
        )
    if meta.get("contact_in_header_footer_trap"):
        flags.append("P0 ATS RISK: Email or phone placed inside DOCX header/footer frame (Personio/Workday trap).")
    if meta.get("layout_table_risk"):
        flags.append(f"P1 ATS RISK: {meta['table_count']} tables in DOCX (check reading order in d.vinci/SAP).")
    if scan["star_or_bar_ratings_detected"] > 0:
        flags.append("P0 ATS/CULTURE: Visual star/bar ratings detected - replace with text proficiency labels.")
    if scan["pua_or_broken_glyphs"] > 0:
        flags.append(f"P1 ATS: {scan['pua_or_broken_glyphs']} broken/icon-font Unicode glyphs detected.")
    if scan["emojis_detected"] > 0:
        flags.append(f"P1 CULTURE: {scan['emojis_detected']} emoji character(s) detected.")
    if not scan["emails"]:
        flags.append("P0 BLOCKER: No email address detected in document body.")
    if not scan["has_phone"]:
        flags.append("P1 HYGIENE: No phone number detected in document body.")
    if not scan["cefr_levels_detected"]:
        flags.append("P1 CULTURE: No CEFR language codes (A1-C2) detected.")
    if scan["generic_filename_warning"]:
        flags.append("P2 POLISH: Generic filename - rename to FirstName_LastName_CV.pdf or Vorname_Nachname_Lebenslauf.pdf.")
    font_info = meta.get("font_size_pt") or {}
    if font_info.get("too_small_warning"):
        flags.append(f"P1 FORMATTING: Minimum font size is {font_info['min']} pt (below readable 9pt threshold).")
    if timeline["mixed_date_formats"]:
        flags.append("P1 FORMATTING: Mixed date formats (MM/YYYY mixed with named months).")
    for g in timeline["gaps_over_3_months"]:
        flags.append(f"P1 TIMELINE: Unexplained gap of {g['gap_months']} months ({g['from']} to {g['to']}).")
    for ap in scan["wording_antipatterns"]:
        flags.append(f"P1 WORDING: {ap}")
    return flags


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Deterministic German CV auditor (PDF/DOCX extractor, ATS checks, gap detector, PNG renderer)."
    )
    parser.add_argument(
        "cv_path",
        nargs="?",
        type=Path,
        default=None,
        help="Path to the .pdf or .docx CV file",
    )
    parser.add_argument(
        "--input",
        dest="input_path",
        type=Path,
        default=None,
        help="Path to the .pdf or .docx CV file (alias for positional cv_path)",
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=None,
        help="Directory to write audit_report.json, extracted_text.txt, and page_N.png",
    )
    parser.add_argument(
        "--render-dir",
        type=Path,
        default=None,
        help="Optional directory to render PDF pages as PNGs for visual inspection",
    )
    parser.add_argument(
        "--dpi",
        type=int,
        default=150,
        help="PNG rendering DPI for PDFs (default: 150)",
    )
    parser.add_argument(
        "--jd",
        type=Path,
        default=None,
        help="Optional job description text/markdown file for keyword overlap analysis",
    )
    parser.add_argument(
        "--dump-text",
        type=Path,
        default=None,
        help="Optional file path to save the raw extracted plain text",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output machine-readable JSON instead of human-readable summary",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    target_path = args.input_path or args.cv_path
    if target_path is None:
        print("ERROR: Provide a CV path via --input <path> or positional argument.", file=sys.stderr)
        return 1
    cv_path = target_path.resolve()
    if not cv_path.exists():
        print(f"ERROR: CV file not found: {cv_path}", file=sys.stderr)
        return 1

    out_dir = args.out_dir.resolve() if args.out_dir else None
    render_dir = args.render_dir.resolve() if args.render_dir else out_dir
    if out_dir:
        out_dir.mkdir(parents=True, exist_ok=True)

    ext = cv_path.suffix.lower()
    try:
        if ext == ".pdf":
            full_text, meta = audit_pdf(cv_path, render_dir, args.dpi)
        elif ext == ".docx":
            full_text, meta = audit_docx(cv_path)
        else:
            print(f"ERROR: Unsupported file format '{ext}'. Provide a .pdf or .docx file.", file=sys.stderr)
            return 1
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    dump_text_path = args.dump_text.resolve() if args.dump_text else (out_dir / "extracted_text.txt" if out_dir else None)
    if dump_text_path:
        dump_text_path.parent.mkdir(parents=True, exist_ok=True)
        dump_text_path.write_text(full_text, encoding="utf-8")

    scan = scan_text_patterns(full_text, cv_path.name)
    timeline = detect_timeline_gaps(full_text)
    flags = build_flags(meta, scan, timeline)

    jd_report = None
    if args.jd:
        jd_path = args.jd.resolve()
        if not jd_path.exists():
            print(f"ERROR: JD file not found: {jd_path}", file=sys.stderr)
            return 1
        jd_report = compute_jd_overlap(full_text, jd_path)

    payload = {
        "file": str(cv_path),
        "metadata": meta,
        "text_scan": scan,
        "timeline": timeline,
        "jd_overlap": jd_report,
        "automated_flags": flags,
        "extracted_text_preview": full_text[:1500],
    }

    if out_dir:
        report_path = out_dir / "audit_report.json"
        report_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")

    if args.json:
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return 0

    print("=== GERMAN CV AUDIT REPORT ===")
    print(f"File: {cv_path.name} ({meta['file_type'].upper()})")
    if meta.get("page_count") is not None:
        print(f"Pages: {meta['page_count']}")
    for ps in meta.get("page_sizes", []):
        print(f"Page/Section {ps.get('page', ps.get('section'))}: {ps['width_mm']} x {ps['height_mm']} mm -> {ps['classification']}")
    if meta.get("font_size_pt"):
        f = meta["font_size_pt"]
        print(f"Fonts: {len(meta['fonts_used'])} embedded | Sizes: min={f['min']}pt, median={f['median']}pt, max={f['max']}pt")
    print(f"Word count: {scan['word_count']} | Images: {meta.get('embedded_images', 0)}")
    print(f"Contacts: emails={scan['emails']}, phone={scan['has_phone']}, urls={len(scan['urls'])}")
    print(f"CEFR detected: {scan['cefr_levels_detected']}")
    print(f"Timeline spans: {timeline.get('merged_spans', [])} | Gaps > 3 mo: {len(timeline['gaps_over_3_months'])}")
    if meta.get("rendered_pngs"):
        print("Rendered PNGs:")
        for p in meta["rendered_pngs"]:
            print(f"  - {p}")
    if jd_report:
        print(f"JD Keyword Overlap: {jd_report['overlap_percent']}% ({jd_report['matched_count']}/{jd_report['jd_unique_terms']})")
        print(f"  Sample missing JD terms: {', '.join(jd_report['sample_missing'][:15])}")
    print("\n--- AUTOMATED FLAGS ---")
    if flags:
        for fl in flags:
            print(f"  * {fl}")
    else:
        print("  * None (clean automated ATS and hygiene pass)")
    if scan["agg_optional_disclosures"]:
        print("\n--- AGG OPTIONAL DISCLOSURE NOTES ---")
        for note in scan["agg_optional_disclosures"]:
            print(f"  * {note}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
