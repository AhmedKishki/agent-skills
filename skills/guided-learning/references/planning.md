# Planning

A subject is learned through courses. A course follows one theme within the subject and has at most five lessons with their exercises. Plan one course at a time: the subject keeps a goal and a list of directions, not a plan for everything, and each course's syllabus is agreed when the course starts and steered by the student's feedback as it runs.

## Subject intake

When a subject has no folder yet, ask in one message for whatever the request leaves open:

- **Goal.** What the student wants to understand or be able to do in the subject, and why. "Learn statistics" can mean passing an exam, reading papers or running A/B tests at work, and each leads to different courses, so ask until the goal is concrete.
- **Resources.** Books, files, links or courses the student wants to use.
- **Limits.** A deadline, an exam syllabus or the time they have, if any.

Open the resources as [sources.md](sources.md) describes before you write any question, because the diagnosis and the lessons should follow their scope and terms. If a resource can't be opened, say which one and ask for another copy. If the student brings none, find web sources before you write the diagnosis.

Record the goal, resources and limits in the subject file, as [records.md](records.md) describes. They hold for every course in the subject. When a later course needs a resource the subject lacks, add it there.

## Theme

Each course follows one theme: a part of the subject narrow enough for five lessons or fewer to teach in depth, such as "building a minimal Linux by hand" within Yocto rather than "Yocto". The theme ends in something the student can do or explain that they couldn't before.

Propose two or three themes and let the student choose. Draw them from the goal, the directions in the subject file and the student's feedback on earlier courses, and give each a line on what the student will be able to do at its end. For a subject's first course, put first the theme the rest of the goal builds on. A theme the student names needs no proposal.

A later course can develop an earlier course's theme further or take up another aspect of the subject. The student may have several courses open in one subject at once; each keeps its own syllabus, level and log.

## Diagnosis

The diagnosis produces a map of where the student's understanding of the theme holds and where it breaks. The syllabus is planned from this map, so its precision limits the syllabus.

1. **List the strands**: the 3–6 concepts or skills the theme depends on. The resources' table of contents is a good guide. A strand that an earlier course's checks already bracket needs no new questions; take its level from that course's records and say so.
2. **Ask in rounds.** A round has up to 4 multiple-choice questions and 1–2 free-thought questions, posed as [questions.md](questions.md) describes. Two or three rounds are usually enough.
3. **Enter each strand near the top.** Start near the hardest level the theme needs. Someone asking for advanced material usually holds the basics, so a warm-up question on basics spends a question that could have located the edge. After a correct answer, go up sharply. After a miss, ask below it.
4. **Choose each round from the last one's answers.** A question whose answer you can already predict tells you nothing.
5. **Stop when every strand is bracketed**: a level the student reliably gets right and a level where they miss or don't know.

A single wrong answer can be a slip, a gap or a misconception, and the three look alike. When a miss looks like a misconception, ask one more question around it to see how far it reaches, because a misconception shapes the syllabus more than a gap does.

Don't explain answers during the diagnosis, since an explanation changes the knowledge you are measuring. Tell the student this at the start, and tell them that "I don't know" is a useful answer: guessing hides the edge you are looking for.

If the student wants to skip the diagnosis, ask two or three questions about their background in the theme instead and plan from those answers.

## Assessment and syllabus

After the last round, present three things:

1. **Results.** Each diagnostic question with the student's answer, the correct answer, one line on why and the reference for it. A table works well.
2. **Level.** For each strand: solid, shaky or missing, with the answers that show it. List any misconceptions separately.
3. **Syllabus.** The course's lessons, at most five. Give each a title, its general content (the concepts it teaches, in a line), the kind of exercise that puts them to use, the gap or part of the theme it serves, and its primary source with sections, plus one or two secondary sources, as [sources.md](sources.md) describes.

The syllabus defines the course, but only in outline. It doesn't fix each lesson's details in advance: they are settled just before the lesson is taught, from what the student's feedback and checks have shown by then.

Build the syllabus from the level:

- Leave out strands the student holds solidly, and name them in one line so they can ask for them back.
- Order lessons by dependency, so each lesson comes after everything it builds on. Missing foundations therefore come first.
- Repair a misconception in the lesson where it would first cause trouble.
- Give each lesson 1–5 key ideas, few enough to teach each one in depth: one exercise and one check can cover that many. Depth is the goal of a lesson and breadth comes from more lessons and more courses, so split a topic with more ideas than a lesson holds rather than skim it.
- Keep to the theme. A topic the theme doesn't need, however interesting, goes to the subject file's directions as a candidate for a later course. If the theme rests on more missing foundations than five lessons can hold, propose a course on those foundations first.
- Where the student's resources don't cover a lesson, name the web source you would use for it. Approving the syllabus then approves that source.

Write the course's `progress.md` with the syllabus marked `draft`, as [records.md](records.md) describes. Then ask the student to approve or change the syllabus and end your turn. Revise and present it again until they approve. Then mark it `approved` and start lesson 1.

## Settling a lesson

Before you teach a lesson, settle its details: which concepts it teaches and in what order, how deep each goes, which sections of its sources it follows and which examples it uses. Start from its syllabus row, then adjust to what the student's feedback asked for and what their checks showed, such as more depth where they wanted it or a concept a check found shaky. Log what you changed and why. When the student's feedback calls for a different lesson rather than a different emphasis, propose a syllabus revision first.

## Feedback

After each passed check, ask the student in one short message how the lesson worked for them (its depth, pace and examples, and what they want more or less of) and whether the next lesson in the syllabus is still where they want to go. Log their answer in their words. Apply it when you settle the next lesson. When it asks for a change to the syllabus, such as dropping, replacing or reordering a lesson, revise the syllabus as below. When it points beyond the course's theme, add it to the subject file's directions for a later course instead of stretching this one.

## Revising the syllabus

The student can change the syllabus at any point: add, drop, reorder or split lessons, or change the depth or the theme. Show the revised syllabus with the changes marked, and continue once they approve it. Lessons already done stay done unless the student asks to redo them. A course keeps at most five lessons, not counting dropped ones: a lesson added beyond that replaces a pending one, or its material becomes a follow-up course.

You may propose a change when teaching reveals something the diagnosis missed, such as a missing prerequisite or a strand the student already knows. Give the evidence and wait for approval before changing anything.

Keep existing lesson numbers, because the lesson notes and the log refer to them. Number an inserted lesson with a letter after the lesson it follows (`2a`), and mark a dropped lesson `dropped` instead of deleting its row.

If the student wants to skip a lesson, its exercise or its check, skip it and mark the lesson `skipped`, because their work hasn't shown that they understood it. Tell them which later lessons build on it.

## Follow-up courses

When a course is complete, propose two or three follow-up courses: themes that develop this course's theme further or take up another aspect of the subject. Draw them from the student's feedback, the directions in the subject file and the gaps the course's checks showed, and give each a line on what the student will gain. Record them as directions in the subject file. The student chooses whether and when to start one; a new course starts at the theme step, and the student can start one at any time, even while other courses in the subject are open.
