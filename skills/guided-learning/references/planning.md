# Planning

Plan one course at a time: the subject keeps a goal and a list of directions, not a plan for everything, and each course's syllabus is agreed when the course starts and steered by the student's feedback as it runs.

## Subject intake

When a subject has no folder yet, ask in one message for whatever the request leaves open:

- **Goal.** What the student wants to understand or be able to do in the subject, and why. "Learn statistics" can mean passing an exam, reading papers or running A/B tests at work, and each leads to different courses, so ask until the goal is concrete.
- **Resources.** Books, files, links or courses the student wants to use.
- **Limits.** A deadline, an exam syllabus or the time they have, if any.

Open the resources as [sources.md](sources.md) describes before you propose a theme, because the syllabus and the lessons should follow their scope and terms. If a resource can't be opened, say which one and ask for another copy. If the student brings none, find web sources before you draft a syllabus.

Record the goal, resources and limits in the subject file, as [records.md](records.md) describes. They hold for every course in the subject. When a later course needs a resource the subject lacks, add it there.

## Theme

Each course follows one theme: a part of the subject narrow enough for five lessons or fewer to teach in depth, such as "building a minimal Linux by hand" within Yocto rather than "Yocto". The theme ends in something the student can do or explain that they couldn't before.

Propose two or three themes and let the student choose. Draw them from the goal, the directions in the subject file and the student's feedback on earlier courses, and give each a line on what the student will be able to do at its end. For a subject's first course, put first the theme the rest of the goal builds on. A theme the student names needs no proposal.

A later course can develop an earlier course's theme further or take up another aspect of the subject. The student may have several courses open in one subject at once; each keeps its own syllabus and progress file.

## Scope

The course is built in discussion with the student. Once the theme is agreed, ask what exactly they want to learn in it: what they want to be able to do or explain at its end, which parts matter most to them and which they want left out. Ask about whatever their answer leaves open, until the scope is concrete enough to divide into lessons.

Don't test the student's level. Assume no prior knowledge of the theme. When the student says they already know something, take it as given, record it in their words and leave it out of the syllabus.

## Syllabus

Present the course's lessons, at most five. Give each:

- a title and its general content: the concepts it teaches, in a line;
- its reading: the sections and pages of its primary source, at most ten pages, as [sources.md](sources.md) describes;
- the problem its exercise sets, in a line;
- one or two secondary sources.

The syllabus defines the course, but only in outline. It doesn't fix each lesson's details in advance: they are settled just before the lesson is taught, from what the student's feedback and work have shown by then.

Build the syllabus from the scope:

- Start where a student with no prior knowledge of the theme starts. Name in one line what you left out because the student said they know it, so they can ask for it back.
- Order lessons by dependency, so each lesson comes after everything it builds on and goes one step beyond the lesson before it.
- Give each lesson 1–5 key ideas, few enough to teach each one in depth. Split a topic that has more, or that needs more than ten pages of reading, rather than skim it.
- Keep to the theme. A topic the theme doesn't need, however interesting, goes to the subject file's directions as a candidate for a later course. If the theme needs more groundwork than five lessons can hold, propose a course on that groundwork first.
- Where the student's resources don't cover a lesson, name the web source you would use for it. Approving the syllabus then approves that source.

Write the course's `progress.md` with the syllabus marked `draft`, as [records.md](records.md) describes. Then ask the student to approve or change the syllabus and end your turn. Revise and present it again until they approve. Then mark it `approved` and start lesson 1.

## Settling a lesson

Before you teach a lesson, settle its details: which of its reading's concepts it teaches and in what order, how deep each goes, and what it takes from its other sources. Start from its syllabus row, then adjust to what the student's feedback asked for and what their work showed, such as more depth where they wanted it or a smaller step where they had difficulty. The lesson goes one step beyond what the student has read and done so far: when it needs something they haven't met and its reading doesn't teach, propose a lesson on that first. Update the syllabus row where the lesson now differs from it. A different reading, or a different lesson rather than a different emphasis, needs a syllabus revision first.

## Feedback

After each lesson's check, or after its exercise when that was stopped, tell the student in a few lines what their work showed: what held and what didn't. Then ask in one short message how the lesson worked for them (the reading, the notes, the exercise and the pace, and what they want more or less of) and whether the next lesson in the syllabus is still where they want to go.

Where the student had difficulty in the exercise or the check, don't press by explaining the idea again or posing new questions on it. Ask what the source of the difficulty is, such as the reading, the notes, the wording of the problem, something they hadn't met before or the pace. Then agree with them how to go on, and tailor the rest of the course to it: another look at the idea from an angle or a source their answer points to, a smaller next step, a lesson on what was missing, or a different reading or depth in the lessons to come.

Record what their answer changes for the rest of the course under `Decisions` in the progress file, in their words where they gave it, and what the lesson left open under `Open`. Apply both when you settle the next lesson. Once the student is ready to move on, mark the lesson `done`, also when its exercise was stopped, and name the next one; settle and start it when they say so. `done` means the lesson is closed, not that every idea held: `Open` says what stayed open. When their answer asks for a change to the syllabus, such as dropping, replacing, inserting or reordering a lesson, revise the syllabus as below. When it points beyond the course's theme, add it to the subject file's directions for a later course instead of stretching this one.

## Revising the syllabus

The student can change the syllabus at any point: add, drop, reorder or split lessons, or change the depth or the theme. Show the revised syllabus with the changes marked, and continue once they approve it. Lessons already done stay done unless the student asks to redo them. A course keeps at most five lessons: a lesson added beyond that replaces a pending one, or its material becomes a follow-up course.

You may propose a change when teaching reveals something the plan missed, such as a missing prerequisite or something the student already knows. Give the evidence and wait for approval before changing anything.

Keep existing lesson numbers, because the lesson notes and the exercise folders carry them. Number an inserted lesson with a letter after the lesson it follows (`2a`), and delete a dropped lesson's row.

If the student wants to skip a lesson, its exercise or its check, skip it and mark the lesson `skipped`, because their work hasn't shown that they understood it. Tell them which later lessons build on it.

## Follow-up courses

When a course is complete, propose two or three follow-up courses: themes that develop this course's theme further or take up another aspect of the subject. Draw them from the student's feedback, the directions in the subject file and the difficulties the course showed, and give each a line on what the student will gain. Record them as directions in the subject file. The student chooses whether and when to start one; a new course starts at the theme step, and the student can start one at any time, even while other courses in the subject are open.
