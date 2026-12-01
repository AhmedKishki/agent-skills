# Guided Learning

Install it in Claude Code 2.1.275 or later with `/plugin install guided-learning --marketplace AhmedKishki/agent-skills`; for other agents, see the [collection README](../../README.md#install).

Learn a topic, book or subject with an agent that acts as your teacher. You learn a subject through short courses: each course follows one theme within the subject and has at most five lessons. For each course the agent measures your level in its theme, plans a syllabus from there, and teaches it lesson by lesson until each lesson's ideas hold. A later course develops a theme further or takes up another aspect of the subject, and you can run several courses in one subject at once to explore different directions.

Start with a request such as:

> I want to learn Bayesian statistics well enough to read applied papers. Here is the book I'm using: ~/books/statistical-rethinking.pdf

The agent asks for anything the request leaves open and proposes two or three themes for a first course. Once you pick one, it poses diagnostic questions on that theme: multiple-choice in a clickable dialog, free-thought in the chat. It shows your results and your level per concept, and proposes a syllabus of up to five lessons that skips what you already know. The syllabus gives each lesson's general content only: the details of each lesson are settled just before it is taught, from your feedback on the lessons before it. Teaching starts once you approve the syllabus, and you can change it at any point.

A lesson teaches a few concepts in depth: it builds your intuition for why each thing works as it does, in direct, concrete language, following one primary source and one or two secondary ones. More breadth comes from more lessons. Each concept is explained in a fixed order: the problem it solves, how it solves it, its own problems, the other solutions, how to apply it and the intuition. The explanation uses the simplest language, form and examples that carry the point. Explanations, examples and exercises all come from the sources: the agent doesn't invent them, and when no source covers a point it tells you and asks before teaching it without one. An example stays a few lines long, and a diagram shows a concept wherever one can: memory layouts, state machines, timelines, data flow.

After each lesson you can ask questions. When you have none, the agent generates the lesson's exercise as a separate task, in its own turn: a realistic task in ordered steps, taken from the sources' own exercises where they have them, that deepens your understanding of the lesson. Each step has you use one of the lesson's concepts and explains the practical side of it, such as the syntax, the tools or the method. You do the work, with hints when you are stuck, and the agent runs and reviews it. A short check of questions on new cases follows. If you miss something, the agent re-explains that idea from a different angle and checks again before it moves on. After a passed check it asks how the lesson worked for you and where you want to go next, and uses your answer for the next lesson. When a course ends, it proposes follow-up courses for you to choose from.

Every claim cites your resources or a web source, with a page or section, so you can check it. Ebooks are read through an ebook MCP server such as ebook-hero when one is connected.

Each subject gets a folder holding `subject.md` (the goal, the resources, the list of courses and the directions for later ones) and one folder per course, such as `01-<course-slug>/`. A course folder holds:

- `progress.md`: theme, level, syllabus with status, and a log of exercise and check results and your feedback.
- `lessons/<n>-<slug>.md`: each lesson as taught, with its references. It is written once and never changes.
- `lessons/<n>-<m>-<slug>.md`: supplements to lesson `<n>`. An answer that needs depth, a re-explanation or a correction to a lesson gets a supplement; a quick question is answered in the chat.
- `exercises/<n>-<slug>/`: the lesson's exercise in `README.md`, with its starter files, tests and your work.

Say "continue my <subject> course" to resume in a later conversation, or "start a new course in <subject>" to begin another theme. A subject folder from an earlier version, with one course at its root, keeps working; the agent asks before moving that course into a folder of its own when you start a second one.

Guided Learning replaces Collaborative Learning, which has been removed from this collection; its source and citation rules carry over. The diagnosis and check design adapt ideas from [LearnHarness](https://github.com/amosblomqvist/learnharness).

See [SKILL.md](SKILL.md) for the agent workflow.
