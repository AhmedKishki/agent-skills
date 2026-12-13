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

Name a course folder by its number and a slug of its theme, such as `01-minimal-linux-by-hand`. Lesson numbers start at 1 in each course.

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
| 1 | <title> | <key ideas, in a line> | <primary source, sections, pages> | <the problem the student solves, with the source's exercise it is based on> | <one or two> | done |
| 2 | <title> | <key ideas, in a line> | <primary source, sections, pages> | <the problem the student solves, with the source's exercise it is based on> | <one or two> | in progress |
| 3 | <title> | <key ideas, in a line> | <primary source, sections, pages> | <the problem the student solves, with the source's exercise it is based on> | <one or two> | pending |

## Decisions
- <a rule or a boundary this course sets, or a decision in force for the rest of it, in the student's words where they gave it>

## Open
- <what a closed lesson left open: an idea that didn't hold or an exercise that was stopped, with what the student said made it hard>
```

When the syllabus changes, keep existing lesson numbers: an inserted lesson takes a letter after the lesson it follows (`2a`), a dropped lesson's row is deleted, and a skipped lesson is marked `skipped`.

## Lesson notes and supplements

A lesson note holds the lesson as delivered: its reading, the lesson and its references:

```markdown
# Lesson <n>: <title>

Reading: <primary source, sections, pages>

<the lesson as delivered, with numbered references>

## References
1. <full entry>
```

Write the note once, when you deliver the lesson; from then on it stays as delivered. A longer explanation, another look at an idea or a correction becomes a supplement: a file `lessons/<n>-<m>-<slug>.md`, where `<m>` counts that lesson's supplements from 1, opened with `# Supplement <n>-<m>: <title>` and written like a lesson. When a supplement corrects something you taught, tell the student.

## Writing

Save lessons, exercises and supplements in full. Keep the subject file and the progress file to the current state and the decisions in force: when something changes, rewrite the line that holds it, and delete a decision or an open point that has lapsed. Update each record in the same turn as the event that changes it, before the reply that reports it.

## Resuming

Read the subject file, then the course's `progress.md`, the current lesson's note and its exercise. If more than one course in the subject is open, ask which one to continue. Tell the student in a line or two where the course stands, then continue from the recorded stage. If the subject's folder is missing, ask where it is.

A course recorded by an earlier version of the skill resumes as it is recorded: keep its layout, its syllabus and its delivered lessons, and agree any change to them with the student.
