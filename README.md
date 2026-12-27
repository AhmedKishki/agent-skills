# Agent Skills

Skills for Claude Code, Kilo Code, Cline and Codex. Each skill is a folder in `skills/` with a `SKILL.md`.

## Install

### Claude Code marketplace: choose individual skills

Run these commands in your shell:

```sh
claude plugin marketplace add AhmedKishki/agent-skills
claude plugin install coding-partner@ahmedkishki-skills
```

In Claude Code 2.1.275 or later, `claude plugin install coding-partner --marketplace AhmedKishki/agent-skills` adds the marketplace and installs the skill in one step; inside a session, `/plugin install coding-partner --marketplace AhmedKishki/agent-skills` does the same. The repository provides one root marketplace, `ahmedkishki-skills`, with one independently installable plugin per skill. Replace `coding-partner` with any name in the table below. Each plugin explicitly discovers its root `SKILL.md` through `"skills": ["./"]`; there are no nested marketplaces.

Start a new Claude Code session or run `/reload-plugins` after installation. Invoke the example as `/coding-partner:coding-partner`.

### Local checkout: install every skill for existing agents

```sh
git clone https://github.com/AhmedKishki/agent-skills.git ~/agent-skills
~/agent-skills/bin/agent-skills install
```

The installer checks these default agent directories and links every skill under `skills/` only where the agent's directory already exists:

| Agent | Existing agent directory | Skills linked into |
|---|---|---|
| Claude Code | `~/.claude/` | `~/.claude/skills/` |
| Kilo Code | `~/.kilo/` and `${XDG_CONFIG_HOME:-$HOME/.config}/kilo/` | `skills/` inside each |
| Cline | `~/.cline/` | `~/.cline/skills/` |
| Codex | `${CODEX_HOME:-$HOME/.codex}/` | `~/.agents/skills/` |

Missing agent directories are reported and never created. A missing `skills/` subfolder may be created inside an existing agent directory; for Codex, `~/.agents/skills/` is created when Codex's directory exists, because that shared folder is where Codex reads user skills. Other tools may also install skills there, and the installer leaves them alone. Codex follows the links, so a skill appears in Codex after a restart. Each location gets its own synchronized or skipped report, including when its links are already correct. Directory presence is not a claim that an agent or VS Code extension is installed.

No agent configuration or marketplace registration is required. Restart or reload your agent to discover the skills. Existing Kilo `skills.paths` entries pointing to `~/.claude/skills` are no longer needed; the installer leaves them unchanged.

It installs the `agent-skills` command in `~/.local/bin` and warns if that directory is missing from `PATH`; it does not edit shell startup files. Keep the checkout in place because the command and skills link to it.

Same-name files, folders or foreign links are moved into unique backup directories under the affected agent's `skill-backups/` folder. Rerunning `install` is safe; unrelated skills remain untouched.

Choose marketplace installation or local linking for a given skill to avoid loading two copies. The project-link and editing commands below apply to the local-checkout route.

## Use in a project

```sh
cd path/to/project
agent-skills link
```

The project gets an `agent-skills` link to the collection, which its Git ignores, so you can open and edit the skills from your workspace.

## Update

For marketplace installs, refresh the catalog and update each installed plugin:

```sh
claude plugin marketplace update ahmedkishki-skills
claude plugin update coding-partner@ahmedkishki-skills
```

Replace `coding-partner` with the installed skill's name. Start a new session or run `/reload-plugins` to load the update.

For a local checkout:

```sh
agent-skills update
```

This pulls the latest skills and pushes your local commits. Local changes you have not committed stay local and are listed. If your branch and the remote have diverged, or the merge would overwrite your local changes, nothing changes and the command shows how to resolve it with git.

After Git succeeds, it synchronizes links only in existing agent directories: newly added skills become available, existing skills use the updated checkout, and links owned by this checkout are removed when their skill disappears or loses its `SKILL.md`. Backups and unrelated skills are preserved. Rerunning `install` performs the same directory checks and link synchronization without fetching or pushing Git commits.

If `~/.claude/` exists, it then refreshes the catalog if `ahmedkishki-skills` is already registered in Claude Code. Only this optional refresh requires the `claude` CLI and `python3` on PATH; missing tools skip the refresh without affecting local skill links. A missing CLI does not mean the VS Code extension is absent. Without an existing Claude directory, it never invokes the CLI. A failed lookup or refresh exits nonzero after the Git/link update, without rolling it back.

The refresh uses Claude's registered source and branch or tag, not necessarily this checkout. It never registers a marketplace or installs or enables plugins. Marketplace registration alone does not load every skill; use the individual plugin install and update commands above. Local linking and synced copies remain separate from the marketplace cache.

## Change a skill

Edit it in `~/agent-skills/skills/` or through a project's link, commit, then run `agent-skills update` to push it. Other machines get the change with their next `agent-skills update`.

To add a skill, create `skills/<name>/SKILL.md` and its supporting files, then run `agent-skills install` to link it locally. There is no hard-coded local skill list to update. Follow [AGENTS.md](AGENTS.md) for skill maintenance; Claude marketplace entries remain separate from local discovery.

## Skills

| Skill | Purpose |
|---|---|
| [`active-objects`](skills/active-objects/) | Design and review event-driven code built from active objects: private state, queue-only communication and run-to-completion handlers. |
| [`auto-jobber`](skills/auto-jobber/) | Retain qualifications, review English/German CVs, research employers and prepare CVs, cover letters and research statements in the applicant's own wording. |
| [`coding-partner`](skills/coding-partner/) | Explain code chunk by chunk and collaboratively engineer minimal, readable code under user-defined constraints. |
| [`collaborative-coding`](skills/collaborative-coding/) | Work through a shared task list with user-approved code patches and Beginner, Standard, or Expert explanations. |
| [`contract`](skills/contract/) | The human leads. The agent keeps answers simple (KISS), automates agreed repetitive tasks and teaches complex tasks through hints and explanations (FISH). |
| [`draft-writing`](skills/draft-writing/) | Author-led, source-grounded drafting in isolated sections, using white-box synthesis, approved AI gap text and collaborative smoothing. |
| [`guided-learning`](skills/guided-learning/) | Learn a subject with a teacher agent that works towards your autonomy, through short courses of up to five lessons, each on one theme: a syllabus planned with you, a reading and the teacher's notes on it in each lesson, problems you solve on your own, and feedback that steers the next lesson. |
| [`humaniser`](skills/humaniser/) | Review a text against AI writing syndromes, identify and fix them, and report to the user. |
| [`markdown-refactor`](skills/markdown-refactor/) | Make agent-facing Markdown do its job sufficiently, with one owner per type of information and one meta view. |
| [`read-along-guide`](skills/read-along-guide/) | Build book companions with verified quotations, diagrams, linked definitions and PDF output. |
| [`scheduled-learning`](skills/scheduled-learning/) | Study a source section by section across manual or automated runs, with source-faithful explanations and a persistent progress file. |
| [`white-box-synthesis`](skills/white-box-synthesis/) | Answer a query only from supplied sources, with marked AI-authored connections, references and provenance on request. |
| [`write-like-me`](skills/write-like-me/) | Write, rewrite, or audit prose using an evidence-backed personal writing pattern. |
