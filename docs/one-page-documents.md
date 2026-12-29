# Create a one-page document

Use this recipe for a short PDF and DOCX with a centred title, optional subtitle,
author, optional qualification, and body on one A4 page. Follow the
[one-page typography policy](../style/typography.md#one-page-documents).
The normal build still creates PDF, two-up PDF, DOCX, and combined Markdown.
The optional Word reference implements the same layout principles with
Word-specific sizing and spacing. Leave the kit's shared `_quarto.yml` unchanged.

## Set the metadata and reading order

In `writing/manuscript/metadata.yml`, use separate title, subtitle, and author
fields. Omit `subtitle` or `one-page.affiliation` when not needed. The latter
is display text and can describe a qualification without claiming a current
institutional affiliation.

```yaml
lang: en-GB
one-page:
  affiliation: "Your qualification or affiliation"
book:
  output-file: one-page-document
  title: A short document title
  subtitle: A subtitle that completes the title
  author:
    - name: Author Name
```

In `writing/manuscript/chapters.yml`, include only the root adapter:

```yaml
book:
  chapters:
    - index.md
```

Put the body in `writing/manuscript/front-matter.md`, without repeating the
title or author. Begin its first paragraph with the PDF-only inline command
shown here. Use Markdown emphasis for titles of works.

```markdown
`\noindent`{=latex} The opening paragraph starts at the left margin.

The next paragraph is indented. Titles such as *Example Work* are italic.
```

Keep the root `index.md` unchanged. For this recipe, start directly with prose
rather than a chapter-level heading.

## Add the document's publishing files

Create `publishing/one-page/title.tex` with the following content:

```tex
\title{$title$}
\author{$for(authors)$$it.name.literal$$sep$ \and $endfor$}
\date{}
\renewcommand*{\maketitle}{%
  \begingroup
  \centering
  \setlength{\parindent}{0pt}
  {\LongformSemibold\fontsize{20.7pt}{24pt}\selectfont $title$\par}
  \vspace{9.65pt}
  $if(subtitle)$
  {\itshape\fontsize{15.25pt}{19.3pt}\selectfont $subtitle$\par}
  \vspace{19.3pt}
  $endif$
  {\fontsize{15.25pt}{19.3pt}\selectfont $for(authors)$$it.name.literal$$sep$ \and $endfor$\par}
  $if(one-page.affiliation)$
  \vspace{4.825pt}
  {\fontsize{12.7pt}{16pt}\selectfont $one-page.affiliation$\par}
  $endif$
  \endgroup
  \vspace{19.3pt}
}
```

Create `publishing/one-page/filter.lua` to remove Quarto's empty book heading.
Without this filter, that heading starts a new page after the title block.
The filter leaves headings with text intact.

```lua
function Header(header)
  if header.level == 1 and #header.content == 0 then
    return {}
  end
end
```

## Activate the layout

Use this `_quarto-custom.yml` configuration:

```yaml
toc: false
filters:
  - publishing/one-page/filter.lua
  - publishing/features/one-page-docx/filter.lua
format:
  docx:
    reference-doc: publishing/features/one-page-docx/reference.docx
  pdf:
    classoption: "oneside,openany,BCOR=0mm,fontsize=15.25pt"
    include-in-header:
      - text: |
          \AtBeginDocument{\pagestyle{empty}}
          \renewcommand*{\chapterpagestyle}{empty}
    template-partials:
      - publishing/one-page/title.tex
```

Use this title partial instead of the `academic-title-page` feature, not
alongside it. The core typography header remains active and supplies the
text area, font family, microtype settings, and `\LongformSemibold`.
The files under `publishing/one-page/` belong to this document; the reusable
recipe is maintained here. No files are activated automatically.

## Build and check

Use the configured Quarto environment and the normal citation setup from
[Configure and build](configuration-and-building.md), when citations are
present. Refresh the optional Zettlr project after changing metadata or order,
then build all outputs:

```sh
quarto run publishing/longform.ts zettlr
quarto run publishing/longform.ts build
pdfinfo output/one-page-document.pdf
pdftoppm -png -r 120 output/one-page-document.pdf /tmp/one-page-preview
```

Confirm that `pdfinfo` reports one page. Inspect the rendered page and compare
the exported text with the manuscript. Check the subtitle for awkward wraps,
the affiliation for a quieter size, and the opening paragraph for no indent.
Keep all four outputs non-empty. Render the DOCX in Word or LibreOffice and
check that it also fits one page, with all text and emphasis intact. See the
[Word feature](../publishing/features/one-page-docx/README.md) for exact Word
style dimensions, font requirements, and compatibility.
A successful build does not prove that the document fits on one page.
