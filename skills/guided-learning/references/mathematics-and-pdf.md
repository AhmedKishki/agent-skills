# Mathematics and PDFs

## Mathematics in Markdown

When the student reads a course's Markdown files on GitHub, write their mathematics in the forms below. GitHub's Markdown parser changes `$…$` and `$$…$$` before MathJax typesets them, which corrupts a formula or removes it.

- Write a displayed equation in a ```` ```math ```` fence that starts at the beginning of a line, and inline mathematics as `` $`…`$ ``.
- GitHub renders no displayed equation inside a list item, so write one there as a paragraph of its own in the item, holding `` $`\displaystyle …`$ ``.
- In a fence, start a line with the row break `\\` instead of ending one with it, because GitHub adds a backslash after a `\\` at the end of a line.
- Write `\mathop{\mathrm{X}}` for `\operatorname{X}`, followed by `\nolimits` when a sub- or superscript comes next, and `\mathop{\mathrm{X}}` for `\operatorname*{X}`. GitHub refuses `\operatorname` and shows an error in place of the formula. It also refuses `\phantom`, `\hphantom`, `\vphantom`, `\colorbox`, `\fcolorbox`, `\definecolor`, `\DeclareMathOperator` and `\mathchoice`, and it has no `\newcommand`.
- In a table cell, write `\vert` and `\Vert` for `|` and `\|`, because a `|` ends the cell even inside mathematics.
- Split a long displayed equation over lines with `aligned`, breaking at `=` or `+`, and move a long sum out of the running text into a displayed equation, so that the student can read it on a phone without it shrinking.

## A PDF of notes

Build a PDF of notes in this format, which fits a phone screen. The PDF holds the notes the student names, in the order of the course, with a note that supplements a lesson after that lesson.

- The page is 390 × 690 pt, with margins of 26 pt at the top, 22 pt at each side and 28 pt at the bottom, which leaves a text width of 346 pt.
- Body text is Noto Serif at 11.5 pt with a line height of 1.55, justified, and hyphenated with the page's `lang` set to the notes' language.
- Headings are Noto Sans in #17394a: 23 pt for a note's title, 15 pt for its sections and 12.5 pt for subsections.
- Code and ASCII diagrams are DejaVu Sans Mono at 7 pt on a #eef2f3 background, left-aligned and never wrapped, so that a diagram keeps its columns.
- Tables are 9 pt with left-aligned cells, and MathJax typesets the mathematics as SVG.
- Each note starts on a new page, and the PDF's outline lists the notes and their sections.
- A web link stays a link, and a link to a local file becomes plain text.

Convert each note to HTML with pandoc and the filter [scripts/gfm-math.lua](../scripts/gfm-math.lua), which reads the forms above as mathematics: `pandoc -f gfm+tex_math_dollars -t html5 --mathjax --lua-filter <skill directory>/scripts/gfm-math.lua`. Put the notes into one HTML page with the styles above and print it to PDF with headless Chromium, through Playwright's `page.pdf` with `preferCSSPageSize`, `printBackground`, `outline` and `tagged`. Before printing:

1. Lay the page out at the text width, 461 CSS px, with print media emulated, so that step 4 measures what a page holds.
2. Wait for MathJax to finish typesetting and for the fonts to load.
3. Hide MathJax's assistive MathML (`mjx-assistive-mml`), which is invisible but widens the layout and makes every measurement wrong.
4. Shrink each element that is wider than the text width until it fits: a code block or diagram, a table, a displayed equation, and an inline formula whose right edge passes the margin. Then list every element that is still too wide, and every equation shrunk below about 80 %, which is hard to read on a phone.

Render to images the first page and pages with a diagram, a table and the widest equations. Check that the body text is justified without gaps that break the line, that nothing runs past the margin and that each note starts on a new page. Save the PDF beside the notes it holds, and tell the student its path and its number of pages.
