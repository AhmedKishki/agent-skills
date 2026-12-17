# Records

A subject has one folder, and each course in it has a folder of its own inside it. Keep subject folders where the student says. If they don't say, create `<subject-slug>/` in the current working directory and tell them the path.

```text
<subject-slug>/
├── subject.md                         goal, resources, courses, directions
├── 01-<course-slug>/                  the first course, numbered in the order started
│   ├── progress.md                    theme, scope, syllabus, current stage, decisions in force
│   ├── lessons/
│   │   ├── 01-<lesson-slug>.md
│   │   ├── 02-<lesson-slug>.md
│   │   └── 02-1-<supplement-slug>.md  supplement 1 to lesson 2
│   └── exercises/
│       └── 02-<lesson-slug>/
│           ├── README.md              the exercise for lesson 2
│           └── ...                    starter files, tests and the student's work
└── 02-<course-slug>/                  a later course, same layout
```

Name a course folder by its number and a slug of its theme, such as `01-minimal-linux-by-hand`. Lesson numbers start at 1 in each course. The `lessons/` and `exercises/` paths are inside the course's folder.

## Subject file

`subject.md` holds what every course in the subject shares:

```markdown
# <Subject>

Goal: <the concrete goal, in the student's words where possible>
Resources:
- <author, title, edition; path or URL>: <what it is used for>
Limits: <deadline, exam or time, or "none">

## Courses
| # | Course | Theme | Status |
|---|---|---|---|
| 01 | [<title>](01-<course-slug>/progress.md) | <the part of the subject it covers> | complete |
| 02 | [<title>](02-<course-slug>/progress.md) | <the part of the subject it covers> | in progress |

## Directions
- <a theme for a later course>: <where it came from, such as the student's feedback in course 01 or a topic left out of its syllabus>
```

Update it when a course starts, changes status or completes, when a direction is added or taken up, and when the goal or the resources change.

## Progress file

Each course's `progress.md` holds that course's state:

```markdown
# <Subject>: <course title>

Theme: <the part of the subject this course covers, and what the student can do at its end>
Scope: <what exactly the student wants to learn in the theme, in their words where possible>
Background: none assumed | <what the student says they already know, in their words>
Builds on: <earlier courses in the subject, or "none">
Syllabus: draft | approved | complete
Current: Lesson <n>, <settling | lesson | exercise | check | feedback>

## Syllabus
| # | Lesson | General content | Reading | Exercise | Secondary sources | Status |
|---|---|---|---|---|---|---|
| 1 | <title> | <key ideas, in a line> | <primary source, sections, pages> | <the problem the student solves> | <one or two> | done |
| 2 | <title> | <key ideas, in a line> | <primary source, sections, pages> | <the problem the student solves> | <one or two> | in progress |
| 3 | <title> | <key ideas, in a line> | <primary source, sections, pages> | <the problem the student solves> | <one or two> | pending |

## Decisions
- <a decision in force for the rest of the course, in the student's words where they gave it, such as what they want more or less of>

## Open
- <what a closed lesson left open: an idea that didn't hold or an exercise that was stopped, with what the student said made it hard>
```

## Lesson notes

A lesson note holds the lesson as delivered: its reading, your notes on it and their references:

```markdown
# Lesson <n>: <title>

Reading: <primary source, sections, pages>

<the notes as delivered, with numbered references>

## References
1. <full entry>
```

Keep the note to at most 4,000–5,000 words outside code blocks, because a longer file is hard to reread in one sitting; what doesn't fit goes in a supplement.

Write the note once, when you deliver the lesson, and never change it afterwards. Whatever you write for the lesson afterwards goes elsewhere: a longer explanation, another look at an idea or a correction becomes a supplement, and what its exercise and check left open goes in the progress file.

## Supplements

A supplement is a file of its own that belongs to a delivered lesson. It holds an explanation the student needed that runs longer than a few paragraphs, another look at an idea that was agreed in the feedback, or a correction to the lesson. If you find that something you taught was wrong, tell the student and write the correction, with its reference, as a supplement.

- Name the file `lessons/<n>-<m>-<slug>.md`: `<n>` is the lesson's number, `<m>` counts that lesson's supplements from 1, and the slug names the supplement's own topic, as in `04-1-traits-and-closures.md`.
- Open it with `# Supplement <n>-<m>: <title>`, then its content, without a meta comment such as the lesson it belongs to or what prompted it.
- Write it like a lesson, as [teaching.md](teaching.md) describes.
- Keep it within the word limit of a lesson note. Split a longer explanation into consecutively numbered supplements, each on its own topic and each standing alone.

## Writing

Save lessons, exercises and supplements in full, because the student rereads them to study and a summary would lose the explanation.

Write their mathematics in the forms GitHub renders, because the student reads the records on GitHub. Its Markdown parser changes `$…$` and `$$…$$` before MathJax typesets them: it drops the backslash of `\,`, `\{` or `\|` and pairs two `*` as emphasis, which corrupts the formula or removes it.

- Write a displayed equation in a fence that starts at the beginning of a line, ```` ```math ```` and ```` ``` ````, and inline math as `` $`…`$ ``. GitHub passes the content of both to MathJax unchanged.
- GitHub renders no displayed equation inside a list item, so write one there as a paragraph of its own in the item, holding `` $`\displaystyle …`$ ``.
- In a fence, start a line with the row break `\\` instead of ending one with it, because GitHub adds a backslash after a `\\` at the end of a line.
- Write `\mathop{\mathrm{X}}` for `\operatorname{X}`, followed by `\nolimits` when a sub- or superscript comes next, and `\mathop{\mathrm{X}}` for `\operatorname*{X}`. GitHub refuses `\operatorname` and shows an error in place of the formula; it also refuses `\phantom`, `\hphantom`, `\vphantom`, `\colorbox`, `\fcolorbox`, `\definecolor`, `\DeclareMathOperator` and `\mathchoice`, and has no `\newcommand`.
- In a table cell write `\vert` and `\Vert` for `|` and `\|`, because a `|` ends the cell even inside math.

Keep the subject file and the progress file to the current state and the decisions in force. They are not a log of what happened: when something changes, rewrite the line that holds it, and delete a decision or an open point that no longer applies.

Update each record in the same turn as the event that changes it, before the reply that reports it, so an interrupted conversation loses nothing. If a write fails, tell the student.

## Courses from earlier versions

A subject folder with `progress.md`, `lessons/` and `exercises/` at its root and no `subject.md` holds one course from before subjects were split into courses. Resume it where it is, with its own syllabus, even if that syllabus has more than five lessons. Before you start a second course in that subject, ask the student whether to move the existing course into `01-<course-slug>/`. If they agree, move it (with `git mv` when the folder is in Git), fix every relative link and path the move breaks, and write `subject.md` from the goal, resources and limits in its `progress.md`. If they decline, write `subject.md` beside it, list the existing course as `00` with its path, and start the new course in `01-<course-slug>/`.

A `progress.md` with a `## Level` table, or a syllabus without a Reading column, comes from before lessons had readings; the table holds the result of a diagnosis that earlier versions ran before a course. Its delivered lessons and exercises stay as they are, and so does the table, as a record of where that course started. Before you teach its next lesson, propose a syllabus revision that adds a Reading column and gives each lesson still to come a reading, splitting a lesson whose material needs more than ten pages. A syllabus that already has more than five lessons keeps them. Once the student approves the revision, teach those lessons by the current rules; if they want the course kept as it was planned, continue it in the form of its delivered lessons and exercises. A course recorded at `re-explanation`, an earlier stage that followed a missed check, resumes at its feedback.

An earlier `progress.md` or `subject.md` may end in a dated `## Log`. Don't add to it. The first time you update the file, remove the log and carry what is still in force into the progress file's `Decisions` and `Open`.

## Resuming

Read the subject file, then the course's `progress.md`, the current lesson's note and its exercise. If the student names only the subject and more than one of its courses is open, list the open courses with their current stage and ask which one to continue. Tell the student in a line or two where the course stands, then continue from the recorded stage. If a check was posed but not answered, pose a new one. If you can't find the subject's folder, ask where it is instead of starting over.
