# Typography

This guide records Longform Kit's starter presentation policy. A downstream
project owns and may replace it. Keep policy here, but implement it in
`_quarto.yml`, `_quarto-custom.yml`, and `publishing/`; executable filters,
templates, and scripts do not belong in `style/`.

## PDF

- Set the book on A4 with a two-sided, open-right KOMA-Script layout.
- Use KOMA's `areaset` for a 140 × 227 mm type area, following Bringhurst's A4
  construction. Preserve any binding correction (`BCOR`) and let KOMA mirror
  the margins; do not add Quarto `geometry` unless deliberately replacing this
  layout model.
- Use EB Garamond with old-style figures for the main, sans, and mono roles.
  The default body is approximately 15.25/19.3 pt. Use genuine semibold for
  the three heading levels: 27.5/31.5 pt, 20.7/24 pt, and 17.3/20.5 pt.
- Use French spacing, EB Garamond-aware microtype protrusion and controlled
  expansion, three-letter hyphen minima, and 1.5 em of emergency stretch.
- Set notes at 12.7/16 pt, with full-size hanging labels, no separator rule,
  normal note splitting, and numbering restarted at each top-level division.
  Indent body paragraphs and keep at least two lines together at page
  boundaries.
- Target PDF/A-4f for the one-up publication PDF through the dedicated,
  non-tagging PDF-management path. Do not claim PDF/UA while KOMA-Script and
  `tocbasic` remain incompatible with the tagging layer.
- Treat the mirrored-margin PDF as the paginated source of truth. Derive the
  two-up edition from it with a leading blank slot so rectos appear on the
  right without changing page parity. The imposed derivative makes no PDF/A
  or PDF/UA claim.

## One-page documents

For a short abstract, statement, or handout, use a title block on the same
page as the text. This is an opt-in PDF layout, not a replacement for the
book defaults. See [Create a one-page document](../docs/one-page-documents.md)
for the reproducible configuration.

- Keep A4 and the core 140 × 227 mm type area. Use `oneside`, `openany`, and
  `BCOR=0mm` for equal 35 mm side margins. Retain the core vertical placement,
  nominally 23.33 mm above and 46.67 mm below the type area. Do not enlarge
  the text area to force a page fit.
- Keep EB Garamond, old-style figures, the core microtype settings, and body
  type at approximately 15.25/19.3 pt.
- Centre the title block. Set the title in genuine semibold at 20.7/24 pt;
  the subtitle in italic at 15.25/19.3 pt; the author in roman at
  15.25/19.3 pt; and an optional affiliation or qualification at 12.7/16 pt.
- Add 9.65 pt after the title, 19.3 pt after the subtitle, 4.825 pt between
  author and affiliation, and 19.3 pt between the author block and body.
  These are added spaces, not distances between baselines.
- Prefer a subtitle that fits naturally on one line. If it wraps, break at
  a phrase boundary and balance the lines. Avoid a second line containing
  only the last word. Do not condense letters to make a subtitle fit.
- Set the opening paragraph flush left and indent subsequent paragraphs.
  Italicize titles of standalone works in the source Markdown, including
  repeated mentions. Keep ordinary organization names in roman.
- Omit a separate title page, contents, blank verso, and visible page number.
  Include only material needed in the document; a bio is not implicit.
- Target a comfortable average of 45–75 characters per full body line,
  including spaces and punctuation; 66 is a useful reference, not a quota.
  Count short paragraph-ending lines separately when checking the measure.
- Do not impose a minimum number of lines per page. If the content overflows,
  review the title hierarchy and content scope. Do not silently shrink the
  body, tighten its leading, or reduce the margins. An exact one-page
  requirement may need an author-approved edit to the text.
- Build and inspect the actual PDF. Confirm one page, complete text, balanced
  title wrapping, visible italic distinctions, and a flush first paragraph.
  The recipe does not automatically enforce a page limit.

These choices apply Robert Bringhurst, *The Elements of Typographic Style*,
version 3.0 (2004): §2.1.2, pp. 26–27 (measure); §§2.2.1–2.2.3, pp. 36–39
(leading, rhythmic space, and page density); §§2.3.1–2.3.2, pp. 39–40
(paragraphs); §3.1.1, p. 45 (a related type scale); §§4.1.1–4.1.3,
pp. 61–62 (title balance); and the ISO-page construction on p. 175.
The exact font sizes and title spacing are this kit's design choices, not
values prescribed by Bringhurst. Equal side margins adapt his facing-page
construction for a single sheet; a centred textblock also appears in the
example discussed on p. 173. His 30–45 lines per page describes common book
practice, not a minimum for a short document.

## DOCX and reflowable output

- Control Word presentation through `publishing/docx/reference.docx`. Keep its
  paragraph and character styles semantic and use EB Garamond by default.
- Keep DOCX package sanitizing in `publishing/docx/sanitize.lua`; typography
  policy must not depend on machine-local document metadata.
- Preserve semantic Markdown for DOCX and combined GFM. Prefer portable Quarto
  structures to raw LaTeX whenever material must survive across formats.

When changing this policy, update the corresponding configuration or
publishing asset and inspect both PDFs and the DOCX; a successful build alone
does not verify typography.
