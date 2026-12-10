# Exercises

Every lesson has an exercise: a problem the student solves on their own, because doing is how the lesson's concepts become theirs. Generating it is a task separate from generating the lesson: do it in a turn of its own, once the student has no more questions on the lesson, never in the turn that delivers the lesson. Its form follows the subject: code to write, a problem to solve, a derivation, an experiment the student sets up, predicts and runs, a passage to analyse.

## Finding the exercise in the sources

Search the sources for the exercise afresh, rather than deriving it from the lesson note:

1. **The sources' own exercises.** Use an exercise or problem that the lesson's primary or secondary source sets on its concepts, and cite it. Take its task and leave out any steps or skeleton it comes with.
2. **The sources' examples.** If neither sets one, build the problem from the sources' examples and explanations, and cite them.
3. **Another source.** If the lesson's sources give neither, look further as [sources.md](sources.md) describes.

## Writing the exercise

The exercise is a problem statement, not a walkthrough: it says what to achieve and how the result is judged, and leaves the way there to the student. Write it to `exercises/<n>-<lesson-slug>/README.md` with these parts, in this order:

1. **Problem.** What the student has to produce or find out, in a sentence or two: a realistic task from the sources, one a practitioner would meet.
2. **Context.** What the student needs in order to understand the problem: the terms it uses, the setup it assumes and the lesson's concepts it turns on, restated in a few lines, so that the README can be understood without the lesson open.
3. **Requirements.** Numbered, each with concrete inputs and outputs, so that the student knows exactly what is asked and can tell when it is met. For code, give acceptance tests and the command that runs them.
4. **Where to look.** One or more sources that help with what the lesson didn't cover, such as documentation, a manual page or a chapter, each with a line on what it is good for. Name where to look, not what to find there.
5. **Where your work goes.** The files or the answer the student hands in.
6. **References.**

Write it so that:

- **The student does the work.** Give no steps to follow, no outline of the solution and no code that does part of the task. Starter files hold only what the problem is not about, such as a build file or a test harness.
- **It needs the lesson's concepts**, so that work which avoids them can't meet the requirements. Needing skills from earlier lessons as well keeps those in practice.
- **It is one step beyond the lesson.** What the student needs and the lesson didn't give, they can find in the sources the README names or with a search of their own. The problem may be hard; it must not be impossible.
- **It fits one session of 30 to 60 minutes.**
- **Every sentence is clear.** Use plain words, define each term and say exactly what is expected. A student who has to guess what the problem means can't start on it.

Before you set the exercise, solve it yourself from the reading, the lesson and the sources the README names, to confirm that they suffice and that it fits the session. For code, your solution must pass the acceptance tests and the starter files must fail them. Leave no solution in the exercise folder. Then tell the student where their work goes and end your turn.

## While the student works

The student does the work, and reads and searches for what they don't know. They may ask for a hint whenever they need one. Count their requests within the exercise, and let each answer go further than the one before:

1. **First request.** Direct the student to a reference where they can find what they need: a page number in a source, or a website.
2. **Second request.** Give a more in-depth hint.
3. **Third request.** Give a hint that goes more in depth again.
4. **Fourth request.** Give the answer directly, and stop the exercise.

When the student asks for the answer itself, give it as at the fourth request. Once you have given the answer, go to the feedback, as [planning.md](planning.md) describes, without the check and without setting another problem first. Ask the student what made the exercise difficult, record their answer under `Decisions` in the progress file, and take it into account in the next exercise: a problem the student couldn't solve was more than one step ahead, and what made it hard decides the next one.

## Reviewing

Run the student's code against the acceptance tests and report the actual output, because code that reads correctly can still fail. If the toolchain is missing, say what to install, or ask the student to run the tests and paste the output.

The exercise passes when the work meets every requirement and uses the lesson's concepts soundly. Then review it as a senior colleague would: name what is unidiomatic, fragile or unclear, and why. Only a failure of the lesson's concepts counts against the verdict.

When a requirement fails, say which one and show the output or the line where it shows. Then have the student find the cause and fix their own work, because finding and fixing their own error is part of the practice. Leave the student's files as they wrote them and put your comments in the review.

Once the exercise passes, you may show a reference solution for comparison, labelled as one way to solve it. Then go to the check, as [teaching.md](teaching.md) describes.
