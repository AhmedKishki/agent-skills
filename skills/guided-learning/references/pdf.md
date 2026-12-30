# PDFs

When the student asks for a PDF of lesson notes, such as one to read on a phone, build it in the format below, so that every PDF in a subject reads the same. A PDF holds the notes the student names, in lesson order, with each supplement after its lesson.

## Format

- **Page:** 390 × 690 pt, about the shape of a phone screen, with margins of 26 pt at the top, 22 pt at each side and 28 pt at the bottom. This leaves a text width of 346 pt.
- **Body text:** Noto Serif at 11.5 pt, line height 1.55, justified. Hyphenate it, with the page's `lang` set to the notes' language, because a justified line of 346 pt without hyphenation opens wide gaps between words.
- **Headings:** Noto Sans in #17394a: 23 pt for a note's title, 15 pt for its sections and 12.5 pt for subsections.
- **Code and ASCII diagrams:** DejaVu Sans Mono at 7 pt on a #eef2f3 background, left-aligned and never wrapped, so that a diagram keeps its columns.
- **Tables:** 9 pt, with left-aligned cells.
- **Mathematics:** typeset by MathJax as SVG.
- **Pages:** each note starts on a new page, and the PDF's outline lists the notes and their sections.
- **Links:** a web link stays a link; a link to a local file becomes plain text, because the reader of the PDF can't open it.

## Building

Convert each note to HTML with pandoc and the filter [scripts/gfm-math.lua](../scripts/gfm-math.lua), which reads the math fences and `` $`…`$ `` of the notes as mathematics (`pandoc -f gfm+tex_math_dollars -t html5 --mathjax --lua-filter <skill directory>/scripts/gfm-math.lua`). Put the notes into one HTML page with the styles above and print it to PDF with headless Chromium, through Playwright's `page.pdf` with `preferCSSPageSize`, `printBackground`, `outline` and `tagged`. Before printing:

1. Lay the page out at the text width, 461 CSS px, with print media emulated, so that the fitting below measures what a page holds.
2. Wait for MathJax to finish typesetting and for the fonts to load.
3. Hide MathJax's assistive MathML (`mjx-assistive-mml`). It is invisible, but it widens the layout and makes every measurement wrong.
4. Shrink each element that is wider than the text width until it fits: a code block or diagram, a table, a displayed equation, and an inline formula whose right edge passes the margin. Then list every element that is still too wide, and every equation shrunk below about 80 %, which is hard to read on a phone.

## Checking

Render sample pages to images and look at them: the first page, a page with a diagram, a page with a table and the pages with the widest equations. Check that the body text is justified without gaps that break the line, that nothing runs past the margin and that each note starts on a new page.

Save the PDF in the course's `lessons/` folder, named after the lessons it holds, such as `04-05-<slug>.pdf` for lessons 4 and 5, and tell the student its path and its number of pages.
