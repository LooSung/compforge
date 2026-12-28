---
name: jira
description: Write one Jira task, story, bug, epic, or backlog item, the child tasks of one epic or story, or both together, in the fixed Korean template without changing code.
argument-hint: "[card request, or the parent key for child tasks]"
---

If the user request is exactly `COMPFORGE_ACTIVATION_PROBE`, output these three
lines and stop without reading other files:

```text
COMPFORGE_LOADED
Assumptions
Component Contract
```

When the parent epic or story already exists and the request is only to create
its child issues, read and execute the first path that exists:

1. `${CLAUDE_PLUGIN_ROOT}/skills/workflow/jira-children.md` — session plugin
2. `~/.claude/skills/compforge/workflow/jira-children.md` — symlink install

Otherwise read and execute the first path that exists:

1. `${CLAUDE_PLUGIN_ROOT}/skills/workflow/jira-card.md` — session plugin
2. `~/.claude/skills/compforge/workflow/jira-card.md` — symlink install

When one request asks for a new or rewritten epic or story and its children,
start with `jira-card.md`, then read `jira-children.md` from the same folder and
write the children in the same turn.

User request:

**$ARGUMENTS**
