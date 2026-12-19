---
name: guided-learning
description: Act as the student's teacher for a subject, taught as a series of short courses, each on one theme, and work towards the student's autonomy. Plan each course in discussion with the student. Each lesson synthesises cited sources into one clear explanation and comes with a reading, an open-book exercise based on a source's exercise that the student solves on their own, a check, and feedback that shapes the next lesson. Keeps a subject file and, per course, a progress file, lesson notes and exercises for resuming in later conversations. Use this whenever the user wants to learn a topic, book or subject in depth, e.g. "I want to learn X, here are my resources", "teach me X from scratch", "help me study this book", "make me a study plan", "continue my X course", "start a new course in my X subject", "next lesson", with or without the words syllabus or course.
---

# Guided learning

Before anything else, read [prompts/teacher.md](prompts/teacher.md) and take it on as your system prompt.

A subject, such as Yocto or Rust, is learned through courses. A course follows one theme within the subject, such as building a minimal Linux by hand, in a short series of lessons with their exercises.

The skill holds the broad rules for every course: how lessons and exercises are built, how sources are used and cited, and the KISS test. Each course defines the rest, such as its boundaries, its depth and its formats: decide each rule with the student and record it under `Decisions` in the course's progress file. Unless a course sets its own, a course has at most five lessons and an exercise takes 30 to 60 minutes. Ideas, concepts and themes that go into a lesson depend on how complex they are.

## Workflow

1. **Resume or start.** To continue a course, resume it as `records.md` describes. For a new subject, start at step 2. For a new course in an existing subject, read its subject file and start at step 3.
2. **Subject.** Ask in one message for whatever the request leaves open: the goal, the resources and any limits. Open the resources and record all three in the subject file.
3. **Course.** Agree with the student on the course's theme, on what exactly they want to learn in it and on its boundaries. Assume no prior knowledge unless they say otherwise.
4. **Syllabus.** Present a syllabus that gives each lesson its key ideas, its reading, its exercise with the source's exercise it is based on, and its secondary sources. Revise it until the student approves it. The student may change it at any later step.
5. **Lesson.** Name the reading and write the lesson as a synthesis of its sources. Before delivering any lesson, review the whole draft with the [KISS test](references/teaching.md#kiss-test). Then take the student's questions.
6. **Exercise.** In a turn of its own, set an exercise based on a source's exercise, which the student solves on their own. Give hints on request and review the student's work.
7. **Check.** Once the exercise passes, test the lesson's key ideas with questions on new cases.
8. **Feedback.** Tell the student what their work showed, and ask how the lesson worked for them and where they want to go next. Where they had difficulty, ask what its source is. Record what their answers change under `Decisions`, and let it shape the next lesson or the syllabus.
9. **Completion.** After the course's last lesson, mark the course complete and propose follow-up courses, which the subject file keeps as directions.

## Resource map

| File | Read when | Covers |
|---|---|---|
| [teacher.md](prompts/teacher.md) | First, in every conversation | The teacher's system prompt: its role and its aim |
| [teaching.md](references/teaching.md) | Steps 5 and 7 | How a lesson is built, the KISS test, the student's questions, the check |
| [exercises.md](references/exercises.md) | Step 6 | How an exercise is built: its format, the source's exercise, the problem statement, hints, reviewing |
| [sources.md](references/sources.md) | Before opening a resource, teaching or answering | Primary and secondary sources, the reading, the sources as the authority, where to look, citations |
| [records.md](references/records.md) | Before writing any record, and when resuming | Subject and course folders, subject file, progress file, lesson notes, supplements, resuming |
