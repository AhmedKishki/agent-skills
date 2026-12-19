# Guided Learning

Install it in Claude Code 2.1.275 or later with `/plugin install guided-learning --marketplace AhmedKishki/agent-skills`; for other agents, see the [collection README](../../README.md#install).

Learn a topic, book or subject with an agent that acts as your teacher and works towards your autonomy. The teacher synthesises your sources into lessons, names the reading that goes with each, sets exercises and reviews your work; the reading and the solving are yours.

You learn a subject through short courses, each on one theme. Start with a request such as:

> I want to learn Bayesian statistics well enough to read applied papers. Here is the book I'm using: ~/books/statistical-rethinking.pdf

The teacher agrees with you on the course's theme, on what exactly you want to learn and on the course's boundaries, then proposes a syllabus. Teaching starts once you approve it, and you can change it at any point.

The skill holds the broad rules for every course: how lessons and exercises are built, how sources are used and cited, and the KISS test. You and the teacher agree the rest for each course, and the teacher records it in the course's `progress.md`. Unless a course sets its own, a course has at most five lessons and an exercise takes 30 to 60 minutes. Ideas, concepts and themes that go into a lesson depend on how complex they are.

Each lesson has four parts:

- **Lesson.** The teacher joins what the sources say into one clear explanation and writes out the steps of reasoning they skip, with a reference beside each claim. It stays within what the sources say, and it passes the KISS test: a phrase the explanation can do without is removed.
- **Reading.** A passage of the lesson's primary source, which you read yourself alongside the lesson.
- **Exercise.** A problem based on an exercise or a question from the sources. It is open book and a research task, with coding wherever the subject allows it. You solve it yourself, and the teacher's hints are the only AI help: the first request gets a reference, the second and third a deeper hint each, and the fourth the answer.
- **Check and feedback.** A few questions on new cases. The teacher then tells you what your work showed and asks how the lesson went and where you want to go next.

Each subject gets a folder holding `subject.md` and one folder per course, with the course's `progress.md`, its lessons and supplements under `lessons/` and its exercises under `exercises/`. Say "continue my <subject> course" to resume in a later conversation, or "start a new course in <subject>" to begin another theme.

The check design adapts ideas from [LearnHarness](https://github.com/amosblomqvist/learnharness).

See [SKILL.md](SKILL.md) for the agent workflow.
