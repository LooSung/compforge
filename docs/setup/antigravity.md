# Antigravity Setup

Compforge loads on Antigravity as a skill, through the entry point at
`skills/SKILL.md`. The Antigravity app and the `agy` CLI read the same
configuration, so one link serves both.

Antigravity installs **skills only** — not Claude Code `commands/`. The string
`/compforge:craft` is not an Antigravity command.

Verified with the `agy` CLI; the app has not been run. What ran and what did
not: [Antigravity verification](../verification/antigravity-2026-12-11.md).

## Install

```bash
bash -c "$(curl -fsSL https://raw.githubusercontent.com/LooSung/compforge/main/scripts/setup/bootstrap.sh)"
```

The installer links the pack when `~/.gemini/config` exists. To link it before
Antigravity has created that folder, run
`INSTALL_ANTIGRAVITY=1 ~/.compforge/scripts/setup/install.sh`.

Restart Antigravity. Verify:

```bash
~/.compforge/scripts/setup/doctor.sh
```

`doctor.sh` checks the pack and the Antigravity link. It does not execute Craft.

Installed path:

- `~/.gemini/config/skills/compforge`

This path is a symlink to `~/.compforge/skills`, so
`~/.gemini/config/skills/compforge/SKILL.md` and the `workflow/`, `react/`, and
`lang/` files beside it are the pack's own. Global skills apply in every
workspace.

## Run Craft on Antigravity

Start Antigravity, or `agy`, **from your frontend project**, not from
`~/.compforge`. Then name the pack and the command in the prompt:

```text
Use Compforge craft: Add a quantity stepper to the cart item
Use Compforge refactor: Split the cart page without changing behavior
Use Compforge consult: Review the cart state placement
Use Compforge review: Review the current branch
Use Compforge jira: Write one work card for the cart quantity stepper. Do not edit files.
```

Keep `Use Compforge <command>:` at the start. Antigravity leaves it to the
model to open a skill, and a prompt that does not name Compforge may be
answered without the pack.

Headless, one prompt at a time:

```bash
agy -p "Use Compforge consult: Review the cart state placement" --print-timeout 120s
```

## Update after pull

```bash
cd ~/.compforge && git pull && ./scripts/setup/install.sh update
```

See [Claude Code](claude-code.md) and [Codex](codex.md) for the other harnesses.
