# One-page DOCX

Status: optional and disabled by default

## Purpose and affected outputs

Compose a short Word document with a centred title, italic subtitle, author,
optional qualification, and justified body. Only DOCX changes. The canonical
build consumes the reference directly; no post-render formatting is required.
See [the complete one-page recipe](../../../docs/one-page-documents.md) for PDF.

## Requirements and external dependencies

Use the kit's normal Quarto environment. Install EB Garamond, including the
SemiBold face, on the machine that opens or renders Word files. Python 3's
standard library is needed only to regenerate or verify the bundled reference.

## Complete `_quarto-custom.yml` activation snippet

```yaml
toc: false
filters:
  - publishing/features/one-page-docx/filter.lua
format:
  docx:
    reference-doc: publishing/features/one-page-docx/reference.docx
```

## Metadata or Markdown interface

Use ordinary `book.title`, `book.subtitle`, and `book.author` metadata.
Optionally set `one-page.affiliation` to qualification or affiliation text.
Use only `index.md` in the chapter list, with prose in
`writing/manuscript/front-matter.md`. Use Markdown italics for work titles.
The first body paragraph is flush; subsequent paragraphs use a one-em indent.
There is no bio unless it is included in the manuscript.

## Compatibility and ordering

This is an alternative to the book-oriented `academic-title-page`,
`docx-typography`, and `docx-toc` features; do not activate them together.
It can accompany the PDF recipe's title partial and empty-heading filter.
The feature's filter is inert for PDF and Markdown. Leave shared defaults alone.

A4 margins are 35 mm left/right, 23.33 mm top, 46.67 mm bottom. Word styles
use EB Garamond 15/19.3 pt body; 20.5 pt semibold title; 15 pt italic subtitle;
15 pt author; 12.5/16 pt affiliation. Word font sizes round to half-points.
Title leading is 20.5 pt, with 9.65 pt after; subtitle and affiliation have
14.45 pt after, author 4.8 pt. These Word-specific spacings preserve the
one-page example; they are not a promise of identical PDF line breaks.

## Disable or uninstall

Remove the filter and reference-doc entries from `_quarto-custom.yml`.
Restore the desired TOC setting. No core files need changing.

## Failure behaviour

Invalid `one-page` metadata produces a filter error. A missing reference stops
the render. Missing fonts can cause substitution and extra pages. Longer text
can overflow: the feature never shrinks text automatically. Check each output
visually in the intended Word application; pagination varies between engines.

## Verification command

```sh
python3 publishing/features/one-page-docx/build_reference.py --check
python3 publishing/tests/test_one_page_docx.py
quarto run publishing/longform.ts build
```

Render the generated DOCX to PDF in Word or LibreOffice and inspect every page.
The one-page promise must be verified against the actual manuscript.

## Ownership and licence

MIT-licensed Longform Kit infrastructure. The reference is generated from the
kit's core reference; regenerate with `build_reference.py` after policy changes.
