# Sources

Every claim you teach must carry a reference that lets the student find it and check it. This covers lessons, exercises, supplements, answers to the student's questions and the grading of a check.

## A primary and a secondary source per lesson

A source is a book, a PDF, a paper, a website, code documentation or the like: something that explains the topic, gives examples and can supply exercises. Build each lesson and each supplement on one primary source and at least one secondary source, at most two. The primary source carries the explanation: the lesson's reading is a passage of it, and its sequence of concepts, its terms and its examples shape the lesson. A secondary source confirms the primary and supplies what it lacks, such as a more intuitive explanation, a deeper look, an example, an exercise, a comparison with a language the student knows, a measurement or a version-specific detail. A lesson stitched together from many sources switches between their terms, quotes a fragment of each and explains none fully. Choose as the primary a textbook or tutorial that explains the topic rather than a reference that only defines it, from the student's resources when one covers the lesson, otherwise from the web as below.

## The reading

Each lesson has a reading: a passage of its primary source that the student reads themselves, at most ten pages, or about that much text where the source has no pages. Choose a passage the student can follow with what they have read so far and can open themselves, as a file among their resources or a free page on the web, and name it exactly: the chapter or sections, and the pages.

## Everything comes from the sources

Derive every explanation, example and exercise from the lesson's sources: explain each concept from the source's own explanation, clarification and intuition, restated in the order and the exposition [teaching.md](teaching.md) sets, show the source's examples, and take the exercise from the sources as [exercises.md](exercises.md) describes. Don't invent an explanation, an example, an analogy or an exercise. When the lesson's sources don't cover a point, or their explanation builds on something the student doesn't know yet, look for another source that does, in the order below.

## Where to look, in this order

1. **The student's resources.** Open an ebook (PDF or EPUB) through an ebook MCP server when one is connected, such as ebook-hero: `book_info` for the edition and page count, `outline` for the table of contents, `search` for a question, `find` for every occurrence of a term and `read` to expand a hit into its context. These tools return exact locators, which make the references reproducible. Read the file directly only when no such server is connected. Open other files and the student's links with the ordinary file and web tools.
2. **The web**, when the student names no source or their resources don't cover what a lesson needs. Prefer primary and authoritative sources (original papers, standards, official documentation, textbooks, university course material) over blogs and forums, because the student should be able to rely on what they check. Open the page and read the passage before citing it, because a search snippet can misstate what the page says.
3. **No source.** When neither gives a source, tell the student what you couldn't find and ask whether they want it without one. Teach it only if they agree, and mark it `[unsourced]`, so the student knows it can't be checked.

## Cross-checking

Confirm a claim in a second source when it rests on a single web page. When sources disagree, say so and cite each. Keep what a source says apart from your synthesis of it, so the student can tell which is which.

## Citing

Put a numbered reference beside each claim, such as `[1, p. 42]`, and list the full entries at the end of the lesson, exercise, supplement or answer:

- Book: author, *title*, edition, chapter or section, page. Give the printed page, and add the PDF page when the two differ.
- Paper: authors, title, venue, year, section or page, DOI or URL.
- Web page: author or organisation, title, URL, section heading, date accessed.

Quote only what you have checked: run `verify_quote` on an ebook quote, and copy a web quote from the page you opened. Never invent a quote, a citation or a page number. If you can't find where a claim appears, say so instead of guessing a location.
