# Agent skills

Skills for Claude Code, Kilo Code, Cline and Codex.

Install one skill in Claude Code:

```text
/plugin install <skill> --marketplace AhmedKishki/agent-skills
```

Or install all of them for every agent on a Linux machine, then restart the agent:

```sh
git clone https://github.com/AhmedKishki/agent-skills.git ~/agent-skills
~/agent-skills/bin/agent-skills install
```

Keep the folder, because the agents link to it. `agent-skills update` pulls new versions and pushes your commits, and `agent-skills link` links the folder into the current project. To change a skill, follow [AGENTS.md](AGENTS.md).

| Skill | What it does |
|---|---|
| [`active-objects`](skills/active-objects/) | Design, write and review embedded C built from active objects, and draw their statecharts. |
| [`auto-jobber`](skills/auto-jobber/) | Keep your qualifications, design CVs, and prepare cover letters and research statements in your own words. |
| [`coding-partner`](skills/coding-partner/) | Walk through code chunk by chunk, and write minimal, readable code together under your constraints. |
| [`collaborative-coding`](skills/collaborative-coding/) | Work through a shared task list and approve each small code patch before it is applied. |
| [`contract`](skills/contract/) | The contract keeps the agent's answers simple (KISS) and has it teach instead of taking over (FISH). |
| [`draft-writing`](skills/draft-writing/) | Develop an article from your sources, one section at a time, in your own direction and wording. |
| [`guided-learning`](skills/guided-learning/) | Learn a subject with a teacher who works from sources you choose together, through lessons, exercises and workshops. |
| [`humaniser`](skills/humaniser/) | Find and fix the marks of AI writing in a text. |
| [`markdown-refactor`](skills/markdown-refactor/) | Make the Markdown files that agents read hold what their job needs and nothing else. |
| [`read-along-guide`](skills/read-along-guide/) | Make a companion to a book, chapter by chapter, with checked quotations, diagrams and definitions. |
| [`scheduled-learning`](skills/scheduled-learning/) | Study a long source section by section over several sessions, with progress kept in a file. |
| [`white-box-synthesis`](skills/white-box-synthesis/) | Answer a question only from the sources you supply, in their wording, with every gap marked. |
| [`write-like-me`](skills/write-like-me/) | Write, rewrite or check prose in your own voice. |
