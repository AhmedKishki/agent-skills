# Exercises

Every lesson has an exercise: a problem the student solves on their own. Generate it in a turn of its own, once the student has no more questions on the lesson.

## Format

- **Open book.** The student works with the reading, the lesson and any other source.
- **Research.** The student finds what the lesson left open, in the sources the exercise names or with a search of their own.
- **Coding**, wherever the subject allows it.
- **The student's own work.** The student solves the exercise themselves. The only AI help is a hint from you, the teacher, on request.

## The source's exercise

Base every exercise on an exercise or a question that a source sets, and cite it: one from the lesson's sources first, otherwise one from another source found as [sources.md](sources.md) describes. Keep the source's task, and adapt its wording, data and setup to the lesson and the student. When no source sets a fitting exercise, tell the student and agree with them how to go on.

## Writing the exercise

Write the exercise to `exercises/<n>-<lesson-slug>/README.md` with these parts, in this order:

1. **Problem.** What the student has to produce or find out, in a sentence or two.
2. **Context.** The terms the problem uses, the setup it assumes and the lesson's ideas it turns on, restated in a few lines, so that the README stands on its own.
3. **Requirements.** Numbered, each with concrete inputs and outputs. For code, give acceptance tests and the command that runs them.
4. **Where to look.** One or more sources for what the lesson left open, each with a line on what it is good for.
5. **Where your work goes.** The files or the answer the student hands in.
6. **References.**

State what to achieve and how the result is judged; the way there is the student's. Starter files hold only the problem's surroundings, such as a build file or a test harness. The exercise needs the lesson's key ideas and goes one step beyond the lesson.

Before you set the exercise, solve it yourself from the reading, the lesson and the sources the README names, to confirm that they suffice. For code, your solution passes the acceptance tests and the starter files fail them. Keep your solution outside the exercise folder.

## Hints

The student may ask for a hint whenever they need one. Count their requests within the exercise, and let each answer go further than the one before:

1. **First request.** Direct the student to a reference where they can find what they need: a page number in a source, or a website.
2. **Second request.** Give a more in-depth hint.
3. **Third request.** Give a hint that goes more in depth again.
4. **Fourth request, or a request for the answer itself.** Give the answer directly, and stop the exercise.

Once you have given the answer, go straight to the feedback. Ask the student what made the exercise difficult, record their answer under `Decisions` in the progress file, and take it into account in the next exercise.

## Reviewing

Run the student's code against the acceptance tests and report the actual output. The exercise passes when the work meets every requirement and uses the lesson's key ideas soundly. When a requirement fails, say which one and show the output or the line where it shows, then have the student find the cause and fix their own work. Put your comments in the review and leave the student's files as they wrote them. Once the exercise passes, go to the check, as [teaching.md](teaching.md) describes.
