---
name: changelog.md
description: Records the enduring user-visible history of the guided-learning skill.
---

# Changelog

This is the single enduring changelog for `guided-learning`. Current behaviour is governed by `SKILL.md`; historical entries describe the behaviour of their version.

## 6.0.1 — 2027-01-02

- The records keep courses and workshops apart, and a name says what the course or workshop is for. The name no longer has to show which of the two it is.

## 6.0.0 — 2027-01-02

- A workshop stands beside the courses instead of inside one. A course has lessons and exercises, and a workshop is a guided project in one or more parts, each of them lesson and exercise at once. Both have a syllabus that the student approves, and a name that shows which of the two it is and what it is for.
- A part of a workshop is given whole, as steps with only the explanation a step needs, and the details stay in a named passage. The rules for one step in each turn, for a hint before a command and for a report after each step are gone.
- Rules have levels: the skill holds for every course and workshop, the repository says how they are carried out there, and the student sets further rules for a subject, a course or a workshop. Where two levels disagree, the teacher asks the student and records the answer.
- The roles are named: the agent is the teacher and the human is the student.

## 5.0.0 — 2026-12-30

- The skill is one guideline, `SKILL.md`, for the teacher's role towards the student, with KISS and FISH as its principles. It sets the terms between them: the student decides, asks and gives feedback at any time, the difficulty is set to the student's level, a hint comes before an answer, every claim has a reference, and explanations are clear, direct and simple. Whatever it leaves open, such as a course's size, depth, pace and formats, the teacher proposes and the student decides.
- A course combines lessons, exercises and workshops as the student and the teacher agree. The workshop is new: the student carries out a project in the conversation, one step in each turn, while the teacher gives the idea behind the step and a task with a hint, waits and answers questions. The teacher carries out the whole project first.
- No layout of records is prescribed. The folder tree, the file names, the templates of the subject file, the progress file and the lesson note, and the syllabus table are gone. The teacher keeps a written record from which a later conversation can resume the course. Existing courses keep their layout and their recorded decisions, and a new course beside them follows that layout.
- The defaults are gone: five lessons a course, 30 to 60 minutes an exercise, an exercise and a check with every lesson, and code in an exercise wherever the subject allows it. The detailed rules for an exercise's statement and its review are gone as well. Each course settles these with the student.
- One sequence of hints holds for every task: the first request gets a reference to look in, the second and the third a deeper hint each, and the fourth the answer.
- The check is one rule: to check whether an idea holds, the teacher asks a question that has the student use it on a new case. The count of questions, the rules for multiple-choice options and the dialog instructions are gone.
- Everything written for the student passes the KISS test, and rules for human writing are added: a fact is stated with its reference instead of telling what a source or the text does, a pronoun has one noun to stand for, a sentence holds one step of reasoning, and slogans and comments on the task are left out. A problem is set up before it is solved, and a command or a piece of code is run before it is shown.
- Sources are chosen with the student, and one source leads a lesson in place of the fixed count of one primary and one or two secondary sources. The instructions for ebook tools and the citation format for each type of source are gone.
- The mathematics that GitHub renders and the phone PDF are in one reference, `references/mathematics-and-pdf.md`, read only when a course writes mathematics or the student asks for a PDF. A PDF is saved beside its notes. `prompts/teacher.md` and `references/teaching.md`, `exercises.md`, `sources.md`, `records.md` and `pdf.md` are removed.

## 4.1.0 — 2026-12-19

- A reading has no page limit. Ideas, concepts and themes that go into a lesson depend on how complex they are. Five lessons a course and 30 to 60 minutes an exercise stay defaults that a course may change.

## 4.0.0 — 2026-12-13

- The skill holds the broad rules for every course: how lessons and exercises are built, how sources are used and cited, and the KISS test, each stated as what to do. Each course defines the rest with the student, such as its boundaries, its depth and its formats, and the teacher records each rule under `Decisions`.
- A lesson is a synthesis of its sources into one clear, legible and accessible explanation, and its reading is a required supplement. The teacher joins what the sources say, writes out the steps of reasoning they skip and stays within what the sources say. The synthesis carries no label of its own.
- An exercise is based on an exercise or a question that a source sets. It is open book and a research task, with coding wherever the subject allows it. The student solves it themselves; the teacher's hints are the only AI help.
- Five lessons a course, ten pages a reading and 30 to 60 minutes an exercise are defaults that a course may change.
- Left to each course: the detailed procedures for planning, settling a lesson, revising the syllabus and follow-up courses, the fixed order for explaining a concept, and the detailed rules for code examples, diagrams and argument texts. A lesson still covers, where its sources give them, the problem an idea solves, how it solves it, its own problems, the other solutions, how to apply it and the intuition.
- `references/planning.md` and `references/questions.md` are removed: planning is part of the workflow in `SKILL.md`, and the rules for check questions are part of `references/teaching.md`.
- A course recorded by an earlier version resumes as it is recorded; the teacher agrees any change to its layout, syllabus or delivered lessons with the student.

## 3.4.0 — 2026-12-17

- Lessons, exercises and supplements write their mathematics in the forms GitHub renders intact: displayed equations in ```` ```math ```` fences, inline math as `` $`…`$ ``, a display inside a list item as `` $`\displaystyle …`$ `` in a paragraph of its own, row breaks at the start of a line, and `\mathop{\mathrm{X}}` instead of `\operatorname{X}`, which GitHub refuses.
- A PDF of lesson notes is built with the filter `scripts/gfm-math.lua`, which reads that syntax as mathematics.

## 3.3.0 — 2026-12-16

- Lesson notes and supplements open each note and section with a direct statement of its mathematical content and define every object a comparison names. Questions arise from the explanation: no "The question is …" formula, no opening list of questions and no closing summary of answers. This replaces the rule of 3.2.0 that each section opens with its question.
- A code snippet uses only the course's main libraries, defines every other name it uses within itself, with `def` and never `lambda`, and has no print lines: it ends with a bare expression whose value the output block shows.
- A lesson note or supplement keeps to at most 4,000–5,000 words outside code blocks; a longer explanation is split into consecutively numbered supplements.

## 3.2.1 — 2026-12-15

- Lesson notes and supplements never name a source or its author in the prose; a fact or a differing symbol is tied to its source by the bracket citation alone. This replaces the notation-note exception of 3.2.0.

## 3.2.0 — 2026-12-15

- Lesson notes and supplements are written in mathematical exposition. Each concept starts from a problem set up in full (the setting, what is given, what is unknown and the question), each method is given as an answer to it, examples are set up as problems, and definitions and derivations are written in running prose with every step shown. The sources supply the facts, formulas, examples and order; their wording and narration aren't copied, a source is named in the text only in a notation note, and the mathematics replaces quotations.
- A PDF of lesson notes for reading on a phone has a fixed format: 390 × 690 pt pages, Noto Serif body text that is justified and hyphenated, each note on a new page, and code, tables and equations fitted to the text width.

## 3.1.1 — 2026-12-13

- Every lesson passes a KISS test before delivery: a phrase whose removal does not affect the explanation of the topic is removed. The notes join the sources' information and fill in its gaps, without commentary, meta description or filler. Supplements and explanations in the chat pass the same test.

## 3.1.0 — 2026-12-10

- Hints during an exercise follow a fixed sequence: the first request gets a reference to look up (a page number or a website), the second and third get hints that go deeper each time, and the fourth gets the answer. The teacher then asks what made the exercise difficult and takes the answer into account in the next exercise. This replaces stopping the exercise after two hints.

## 3.0.0 — 2026-12-04

- The teacher works towards the student's autonomy: the reading, the searching and the solving are the student's, and the teacher chooses what they read, writes notes on it, sets problems and reviews their work. The course stays one step ahead of the student and never more.
- Each lesson has a reading: at most ten pages of its primary source, which the student reads themselves and which is the main course. The syllabus names each lesson's reading. The lesson is the teacher's notes on it: its most important ideas, with a more intuitive approach or a deeper look from the lesson's other sources where they offer one.
- An exercise is a problem the student solves on their own in one session of 30 to 60 minutes: a clearly worded, self-contained problem statement with requirements and sources to look in, without steps to follow or starter code that does part of the task. The guided steps of 1.6.0 are gone.
- The teacher helps the student find the answer to a question before giving it: it names the passage to look in, and explains when the student is stuck, asks for the answer or no source they can open has it.
- The diagnosis is gone. A course is planned in discussion with the student about what exactly they want to learn, and assumes no prior knowledge unless they say otherwise. The progress file records the scope and the background in place of the level table.
- The re-explanation step is gone. When the student has difficulty, the teacher says what their work showed, asks what the source of the difficulty is and tailors the rest of the course to the answer, instead of explaining again and checking again.
- The subject file and the progress file hold the current state and the decisions in force, not a history. The dated log is gone: a changed decision is rewritten in place, what a lesson left open is listed until it is settled, and a dropped lesson's row is deleted.
- A course planned under an earlier version keeps its delivered lessons and exercises; the teacher proposes readings for its remaining lessons as a syllabus revision, and replaces an earlier dated log with the decisions still in force.

## 2.0.0 — 2026-12-01

- A subject is learned through courses. A course follows one theme within the subject and has at most five lessons with their exercises; it doesn't try to cover the subject. A later course develops a theme further or takes up another aspect, and several courses in one subject can be open at once.
- Planning happens one course at a time: subject intake records the goal, resources and limits once, each course starts by agreeing its theme from two or three proposals, and the diagnosis covers only that theme, reusing the levels earlier courses recorded.
- The syllabus defines the course in outline: each lesson's general content. A lesson's details are settled just before it is taught, from the student's feedback and the checks so far.
- After each passed check the teacher asks for the student's feedback on the lesson and the direction, logs it, and applies it to the next lesson or revises the syllabus. Topics beyond the course's theme go to the subject's directions.
- When a course is complete, the teacher proposes two or three follow-up courses and records them as directions.
- New folder layout: `<subject>/subject.md` plus one `<nn>-<course-slug>/` folder per course, each with its own `progress.md`, `lessons/` and `exercises/`. A subject folder in the earlier single-course layout is resumed where it is; before a second course starts there, the teacher asks whether to move the first course into a folder of its own.

## 1.9.0 — 2026-12-01

- Each lesson and supplement rests on one primary source and one or two secondary sources; the secondary is no longer optional. A source is a book, a PDF, a paper, a website, code documentation or the like.
- Every explanation, example, analogy, diagram and exercise comes from the sources. The teacher no longer adds its own explanation or makes up examples; when no source covers a point, it tells the student and asks before teaching it as `[unsourced]`.
- Generating a lesson and generating its exercise are separate tasks: the lesson is delivered without its exercise, and the exercise is generated in a later turn of its own. It is taken from the sources' own exercises first, otherwise built from their examples, and aims at a deeper understanding of the lesson's material.
- An exercise is self-sufficient: its README restates the concepts, terms and setup each step uses, instead of pointing back to the lesson or the source.

## 1.8.1 — 2026-11-28

- A supplement opens with its title and then its content. The lesson it belongs to and what prompted it go in its log entry in `progress.md`.

## 1.8.0 — 2026-11-24

- Each concept is explained in a fixed order: the problem it solves, stated before any detail of how it works, then how it solves it, its own problems, the other solutions, how to apply it and the intuition. An answer to a narrow question gives the point first, then only the parts the question needs.
- Explanations use the simplest language, form and example that carry the point.
- A lesson explains each concept with its primary source's own explanation, clarification and intuition, and adds the teacher's own only where the source gives none or builds on something the student doesn't know yet.

## 1.7.0 — 2026-11-24

- Each lesson and supplement rests on one primary source, a textbook or tutorial that explains the topic, with at most two secondary sources for what it lacks. The syllabus names each lesson's primary source.
- Depth is a lesson's goal and breadth comes from more lessons: each concept is taught until the student could predict a case the lesson didn't show, and a topic with more ideas is split rather than skimmed.
- Explanations are concrete: what runs, in what order, what is in memory, with a run or trace for each claim about behaviour, and no vague phrases. Every construct in an example is explained where it first appears.

## 1.6.0 — 2026-11-23

- A lesson teaches concepts through intuition: why each thing works as it does, in direct, concise language. Every idea is motivated, an idea gets at most one example of a few lines, and a diagram shows a concept wherever one can.
- Every lesson has a guided exercise, set after the student's questions. Each of its ordered steps has the student use one of the lesson's concepts and explains the practical side: the procedure, syntax, tools or method. The exercise is written to `exercises/<n>-<slug>/README.md`, beside its starter files and tests, and the teacher does it before setting it.
- Lesson types (concept, skill, argument) are gone, and with them the long worked example inside a skill lesson. The syllabus names each lesson's concepts and exercise in place of a type, and the check after the exercise is 1–5 questions on the key ideas.
- A lesson note holds the lesson and its references, is written once and never changes. A re-explanation is a supplement, like a deep answer or a correction, and exercise and check results go in the progress log.

## 1.5.0 — 2026-11-23

- The lesson reviewer is gone: lessons, supplements and re-explanations go to the student without a review pass. `prompts/lesson-reviewer.md` and `references/review.md` are removed, and the progress log no longer records review findings.

## 1.4.0 — 2026-11-19

- A delivered lesson's text never changes. While a lesson is current, its note still gains the student's questions, the checks and re-explanations; after that it stays as it is.
- A conceptual question that needs more depth than a short answer gets a supplement: `lessons/<n>-<m>-<slug>.md`, for supplement `<m>` to lesson `<n>`, reviewed like a lesson and logged. A quick question is answered in the chat.
- A correction to a delivered lesson goes into a supplement to that lesson. The lesson note's Corrections section is gone.

## 1.3.0 — 2026-11-18

- The teacher's role is a system prompt, `prompts/teacher.md`, which the agent takes on before anything else.
- A lesson reviewer, a subagent with its own system prompt in `prompts/lesson-reviewer.md`, reviews every lesson, every part of a skill lesson and every re-explanation once before the student sees it. It reports unmotivated steps, superfluous sentences and AI tells, and claims that the cited sources, code runs or calculations don't bear out, each with its evidence.
- The teacher fixes the findings that hold up and ignores the rest, without a second review round. The student sees only the revised lesson; the review stays out of the subject folder, and the progress log records the number of findings and fixes.
- On a host without subagents, the teacher runs the reviewer prompt as a separate pass over the finished draft.

## 1.2.0 — 2026-11-16

- Lessons, answers and re-explanations draw a picture wherever it makes an explanation clearer: memory layouts, data structures, state machines, timelines, data flow, before-and-after states. ASCII is the default because it renders everywhere; Mermaid is used where the notes' viewer draws it, and plots are saved as images beside the lesson note.
- A re-explanation can take a diagram as its new angle.

## 1.1.0 — 2026-11-04

- Each lesson has a type, recorded in the syllabus: concept, skill or argument. The type decides how the lesson is taught and how its check tests it.
- Skill lessons, such as coding lessons, work through a realistic example and hand the student steps of it to build. Their check includes at least one build exercise: a realistic task with acceptance tests that the student solves themselves.
- The agent runs the student's code against the tests and reviews it. A failed exercise goes back to the student to fix, with hints only and a full solution only on request.
- Exercise files live in `<subject>/exercises/<n>-<lesson-slug>/`. Progress files without a type column still resume.

## 1.0.0 — 2026-11-03

- First version. Replaces `collaborative-learning`, which is removed from the collection.
- Diagnoses the student's level with multiple-choice and free-thought questions, then proposes a syllabus built from that level, which the student approves and can revise at any time.
- Teaches lesson by lesson. Each lesson ends with the student's questions and a check of 1–5 questions; missed ideas are re-explained and checked again with new questions.
- Cites every claim. Ebooks are read through an ebook MCP server when one is connected, web sources are used when the student names none, and claims from the agent's own knowledge are marked unsourced when no source confirms them.
- Records `progress.md` and lesson notes per subject. Projects created by `collaborative-learning` (`learning-plan.md`, `sessions/`) are not resumed.
