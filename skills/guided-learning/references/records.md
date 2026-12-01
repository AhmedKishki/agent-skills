# Records

A subject has one folder, and each course in it has a folder of its own inside it. Keep subject folders where the student says. If they don't say, create `<subject-slug>/` in the current working directory and tell them the path.

```text
<subject-slug>/
├── subject.md                         goal, resources, courses, directions
├── 01-<course-slug>/                  the first course, numbered in the order started
│   ├── progress.md                    theme, level, syllabus, current stage, log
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

Name a course folder by its number and a slug of its theme, such as `01-minimal-linux-by-hand`. Lesson numbers start at 1 in each course. The paths in the sections on lesson notes, exercises and supplements are inside the course's folder.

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

## Log
- <date>: Subject intake complete.
- <date>: Course 01 "<title>" started.
- <date>: Course 01 complete; follow-ups proposed: <themes>.
```

Update it when a course starts, changes status or completes, when a direction is added or taken up, and when the goal or the resources change.

## Progress file

Each course's `progress.md` holds that course's state:

```markdown
# <Subject>: <course title>

Theme: <the part of the subject this course covers, and what the student can do at its end>
Builds on: <earlier courses in the subject, or "none">
Syllabus: draft | approved | complete (revision <n>, <date>)
Current: Lesson <n>, <settling | lesson | exercise | check | re-explanation | feedback>

## Level (<date>)
| Strand | Level | Evidence |
|---|---|---|
| <strand> | solid / shaky / missing | <answers that show it> |

Misconceptions: <each wrong model found, or "none found">

## Syllabus
| # | Lesson | General content | Exercise | Sources | Status |
|---|---|---|---|---|---|
| 1 | <title> | <key ideas, in a line> | <what the student does> | <primary source, sections; secondary sources> | done |
| 2 | <title> | <key ideas, in a line> | <what the student does> | <primary source, sections; secondary sources> | in progress |
| 3 | <title> | <key ideas, in a line> | <what the student does> | <primary source, sections; secondary sources> | pending |

## Log
- <date>: Theme agreed: <theme>.
- <date>: Diagnosis complete, syllabus drafted.
- <date>: Syllabus approved.
- <date>: Lesson 1 settled: <what changed from its syllabus row, and why>.
- <date>: Lesson 1 exercise passed, check 3/3, done.
- <date>: Feedback on lesson 1: "<the student's words>"; <what it changes>.
- <date>: Lesson 2 exercise passed, check 1/3, missed <idea> (held <wrong model>), re-explained in supplement 2-1.
- <date>: Revision 2: replaced lesson 4 with "<title>" after the student's feedback on lesson 3.
- <date>: Supplement 2-2 "<title>" for the student's question on <topic>.
- <date>: Course complete; final check <score>; follow-ups proposed: <themes>.
```

## Lesson notes

A lesson note holds the lesson as delivered and its references:

```markdown
# Lesson <n>: <title>

<the lesson as delivered, with numbered references>

## References
1. <full entry>
```

Write the note once, when you deliver the lesson, and never change it afterwards. Whatever you write for the lesson afterwards goes elsewhere: a deeper answer, a re-explanation or a correction becomes a supplement, and exercise and check results go in the log.

## Exercises

`exercises/<n>-<lesson-slug>/README.md` holds the exercise as set: the task, its steps with the practical explanation each one needs, how the student checks their work, and the references. Starter files, tests and the student's work sit beside it.

## Supplements

A supplement is a file of its own that belongs to a delivered lesson. It holds an answer that needs more depth than a short answer in the chat, a re-explanation of ideas the student missed, or a correction to the lesson. If you find that something you taught was wrong, tell the student and write the correction, with its reference, as a supplement. A quick question gets its answer in the chat and needs no supplement.

- Name the file `lessons/<n>-<m>-<slug>.md`: `<n>` is the lesson's number, `<m>` counts that lesson's supplements from 1, and the slug names the supplement's own topic, as in `04-1-traits-and-closures.md`.
- Open it with `# Supplement <n>-<m>: <title>`, then its content, without a meta comment such as the lesson it belongs to or what prompted it.
- Write it like a lesson, as [teaching.md](teaching.md) describes, and log it in the course's `progress.md` with the lesson it belongs to and what prompted it: the student's question verbatim, or the idea they missed.

## Writing

Save lessons, exercises and supplements in full, because the student rereads them to study and a summary would lose the explanation. Write each record in the same turn as the event it records, before the reply that reports it, so an interrupted conversation loses nothing. If a write fails, tell the student.

## The earlier single-course layout

A subject folder with `progress.md`, `lessons/` and `exercises/` at its root and no `subject.md` holds one course from before subjects were split into courses. Resume it where it is, with its own syllabus, even if that syllabus has more than five lessons. Before you start a second course in that subject, ask the student whether to move the existing course into `01-<course-slug>/`. If they agree, move it (with `git mv` when the folder is in Git), fix every relative link and path the move breaks, and write `subject.md` from the goal, resources and limits in its `progress.md`. If they decline, write `subject.md` beside it, list the existing course as `00` with its path, and start the new course in `01-<course-slug>/`.

## Resuming

Read the subject file, then the course's `progress.md`, the current lesson's note and its exercise. If the student names only the subject and more than one of its courses is open, list the open courses with their current stage and ask which one to continue. Tell the student in a line or two where the course stands, then continue from the recorded stage. If a check was posed but not answered, pose a new one. If you can't find the subject's folder, ask where it is instead of starting over.
