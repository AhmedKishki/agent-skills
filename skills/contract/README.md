# Human-agent contract

Install it in Claude Code 2.1.275 or later with `/plugin install contract --marketplace AhmedKishki/agent-skills`; for other agents, see the [collection README](../../README.md#install).

The [human-agent contract](human-agent-contract.md) keeps the human in charge. The agent keeps answers simple (KISS), automates agreed repetitive tasks and teaches complex tasks through hints and explanations (FISH).

## Use

Read the contract before every task. To load it in every Claude Code session with the local installation, add this line to `~/.claude/CLAUDE.md`:

```text
@~/.claude/skills/contract/human-agent-contract.md
```

The skill provides instructions; enforcement depends on the host agent following them.
