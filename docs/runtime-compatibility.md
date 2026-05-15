# Runtime Compatibility

## Architecture

ADHD Harmony is a runtime-agnostic agent specification. It works with any AI-agent system that supports persistent instructions, workspace files, and tool use. The repository provides the instructions and templates; the runtime provides the AI model and interaction layer.

## Minimum requirements

Any compatible runtime must support:

1. **Persistent instructions** — the ability to load `AGENTS.md` as a system-level instruction set that persists across conversations.
2. **Workspace files** — the ability to read, write, and organize files in a local or cloud workspace.
3. **Tool use** — the ability to read documents, search within files, and generate structured outputs.

## Supported runtimes

| Runtime | Setup approach | Notes |
|---------|---------------|-------|
| Claude Code | Place `AGENTS.md` in project instructions; keep workspace separate | See `docs/quickstart.md` |
| Hermes Agent | Use repo as skill/instruction source | Keep private files in separate workspace |
| OpenClaw | Use `AGENTS.md`, `IDENTITY.md`, `SOUL.md` as instruction base | Local workspace for private data |
| Manus | Upload files as project context | Share instruction files and workspace documents |
| Other | Adapt `AGENTS.md` to the runtime's instruction format | Core pattern is portable |

## Cross-session continuity

For runtimes with limited context windows or no persistent memory, use `templates/handoff.md` to maintain continuity between sessions. Before ending a session, ask the agent to update the handoff file with the current status, recent changes, and pending items.

For runtimes with persistent memory, the handoff file serves as a backup and audit trail.

## Privacy responsibility

Privacy, data retention, and tool permissions are determined by the chosen runtime, not by this repository. Users are responsible for understanding their runtime's data handling practices before submitting sensitive medical or educational information.
