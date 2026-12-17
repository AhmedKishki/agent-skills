# Guided Learning

Install it in Claude Code 2.1.275 or later with `/plugin install guided-learning --marketplace AhmedKishki/agent-skills`; for other agents, see the [collection README](../../README.md#install).

Learn a topic, book or subject with an agent that acts as your teacher and works towards your autonomy: the reading, the searching and the solving are yours, and the teacher chooses what you read, writes notes on it, sets problems and reviews your work. The course stays one step ahead of you and no more.

You learn a subject through short courses. Each course follows one theme within the subject and has at most five lessons. A later course develops a theme further or takes up another aspect of the subject, and you can run several courses in one subject at once.

Start with a request such as:

> I want to learn Bayesian statistics well enough to read applied papers. Here is the book I'm using: ~/books/statistical-rethinking.pdf

The agent asks for anything the request leaves open, proposes two or three themes for a first course and discusses with you what exactly you want to learn in the one you pick. It doesn't test your level: it assumes no prior knowledge unless you say otherwise. It then proposes a syllabus of up to five lessons, each with its reading. Teaching starts once you approve the syllabus, and you can change it at any point.

A lesson has four parts:

- **Reading.** At most ten pages of the lesson's primary source, which you read yourself. This is the main course.
- **Notes.** The lesson: the reading's most important ideas, each explained from the problem it solves to the intuition for it, with a more intuitive approach or a deeper look from the lesson's other sources where they offer one. The notes are written as a mathematics textbook is: each concept is stated directly, with every object it names defined, each problem is set up in full (the setting, what is given and what is unknown) before a method solves it, questions arise from the explanation instead of being announced, and every step of a derivation is shown. Code snippets run as they stand and end with the value they display, the mathematics is written in the forms GitHub renders intact, and a note or supplement keeps to 4,000–5,000 words. The sources supply the facts, formulas, examples and order; their wording isn't copied, and the text cites them by number instead of naming them. When you ask a question, the agent first shows you where to look, and explains it when you are stuck or ask it to.
- **Exercise.** A clearly worded, self-contained problem from the sources, for one session of 30 to 60 minutes. It has no steps to follow: you find the way, and the agent runs and reviews your work. You may ask for hints: the first time, the agent points you to a reference (a page or a website); the second and third time, it gives a hint that goes deeper each time; the fourth time, it gives you the answer and asks what made the exercise difficult, and the next exercise takes your answer into account.
- **Check and feedback.** A few questions on new cases. The agent then tells you what your work showed and asks how the lesson went. Where you had difficulty, it asks what made it hard and adjusts the rest of the course, instead of explaining again and testing again.

Every claim cites your resources or a web source, with a page or section, so you can check it. Ebooks are read through an ebook MCP server such as ebook-hero when one is connected.

Each subject gets a folder holding `subject.md` (the goal, the resources, the list of courses and the directions for later ones) and one folder per course, such as `01-<course-slug>/`. A course folder holds:

- `progress.md`: theme, scope, syllabus with status, the decisions in force and what is still open. It holds the current state, not a history.
- `lessons/<n>-<slug>.md`: each lesson as taught, with its reading and references. It is written once and never changes.
- `lessons/<n>-<m>-<slug>.md`: supplements to lesson `<n>`: a longer explanation you needed, another look at an idea, or a correction.
- `exercises/<n>-<slug>/`: the lesson's exercise in `README.md`, with its tests and your work.

Ask for a PDF of some lessons to read them on a phone: the agent builds it in a fixed phone page format with justified text and saves it in the course's `lessons/` folder.

Say "continue my <subject> course" to resume in a later conversation, or "start a new course in <subject>" to begin another theme. A course from an earlier version keeps its finished lessons as they are; the agent asks before it adds readings to the remaining ones.

Guided Learning replaces Collaborative Learning, which has been removed from this collection; its source and citation rules carry over. The check design adapts ideas from [LearnHarness](https://github.com/amosblomqvist/learnharness).

See [SKILL.md](SKILL.md) for the agent workflow.
