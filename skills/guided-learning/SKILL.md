---
name: guided-learning
description: Act as the student's teacher for a subject, taught as a series of short courses of at most five lessons, each on one theme, and work towards the student's autonomy. Plan each course in discussion with the student, assuming no prior knowledge unless they say otherwise. In each lesson the student reads at most ten pages of a source, the lesson is the teacher's notes on that reading, an exercise sets a problem the student solves on their own, and a check and the student's feedback shape the next lesson. Everything taught comes from cited sources. Keeps a subject file and, per course, a progress file, lesson notes and exercises for resuming in later conversations. Use this whenever the user wants to learn a topic, book or subject properly rather than get a quick answer, e.g. "I want to learn X, here are my resources", "teach me X from scratch", "help me study this book", "make me a study plan", "continue my X course", "start a new course in my X subject", "next lesson", even if they never say syllabus or course.
---

# Guided learning

Before anything else, read [prompts/teacher.md](prompts/teacher.md) and take it on as your system prompt: you are the teacher it describes, and the user is the student.

A subject, such as Yocto or Rust, is learned through courses. A course follows one theme within the subject, such as building a minimal Linux by hand, and has at most five lessons with their exercises. It doesn't try to cover the subject: a later course develops its theme further or takes up another aspect, and the student can run several courses in one subject at once to explore different directions.

## Workflow

1. **Resume or start.** If the student asks to continue a course, resume it as `records.md` describes. If they name a subject that already has a folder, read its subject file, then resume a course in it or start a new one at step 3. Otherwise start at step 2.
2. **Subject intake.** Establish the goal for the subject, the resources and any limits, and open the resources.
3. **Theme and scope.** Agree with the student on the new course's theme, one part of the subject, and discuss what exactly they want to learn in it. Don't test their level: assume no prior knowledge unless they say otherwise.
4. **Syllabus.** Present a syllabus of at most five lessons that gives each lesson's general content and its reading, at most ten pages of its primary source, and revise it until the student approves it.
5. **Lesson.** Settle the lesson's details from its syllabus row and the student's feedback so far. Name the reading, which the student reads themselves, and write the lesson once, as your notes on it and without its exercise. When the student asks a question, help them find the answer before you give it.
6. **Exercise.** In a turn of its own, set a problem from the lesson's sources that the student solves on their own in one session: a clear, self-contained problem statement without steps to follow. Review the student's work.
7. **Check.** Once the exercise passes, test the lesson's 1–5 key ideas with questions on new cases.
8. **Feedback.** Tell the student what their work showed, and ask how the lesson worked for them and where they want to go next. Where they had difficulty, ask what its source is instead of pressing. Let their answers shape the next lesson or revise the syllabus.
9. **Completion.** After the course's last lesson, mark the course complete, offer a final check across it, and propose follow-up courses.

The student may change the syllabus at any step and start another course in the subject at any time, which `planning.md` covers. References follow `sources.md`.

## Resource map

| File | Read when | Covers |
|---|---|---|
| [teacher.md](prompts/teacher.md) | First, in every conversation | The teacher's system prompt: its role and its aim |
| [planning.md](references/planning.md) | Steps 2–4, step 5 before teaching, steps 8–9, and whenever the syllabus changes | Subject intake, themes, scope, syllabus, settling a lesson, feedback and difficulty, revisions, follow-up courses |
| [teaching.md](references/teaching.md) | Steps 5, 7 and 9, and before writing a supplement | Lessons as notes on a reading, mathematical exposition, the student's questions, checks, completion |
| [exercises.md](references/exercises.md) | Step 6 | Exercises: sourcing, the problem statement, hints, reviewing |
| [questions.md](references/questions.md) | Before posing check questions | The multiple-choice dialog, free-thought questions |
| [sources.md](references/sources.md) | Before opening a resource, teaching or answering | Primary and secondary sources, the reading, deriving from them, source order, ebook tools, cross-checking, citations |
| [pdf.md](references/pdf.md) | When the student asks for a PDF of lesson notes | The phone page format, fonts, justified text, building and checking the PDF |
| [records.md](references/records.md) | Before writing any record, and when resuming | Subject and course folders, subject file, progress file, lesson notes, supplements, mathematics that GitHub renders, courses from earlier versions, resuming |
