# Claude Code Setup

Compforge is **fully supported** on Claude Code via symlink install.

## Install

```bash
bash -c "$(curl -fsSL https://raw.githubusercontent.com/LooSung/compforge/main/scripts/setup/bootstrap.sh)"
```

Restart Claude Code. Verify:

```bash
~/.compforge/scripts/setup/doctor.sh
```

`doctor.sh` checks the pack and Claude/Codex/Antigravity links. It does not execute Craft.
Restart Claude Code, then use `/compforge:craft`. Refactor, Consult, Test, Review,
and Jira are installed from the same `commands/` directory.

Installed paths:

- `~/.claude/skills/compforge`
- `~/.claude/commands/compforge`

Start Claude Code from the frontend project you want to change. If you are
maintaining Compforge itself, start from the Compforge repository and treat that
repository as the work target.

Optional: leave the pack pointer and enforcement in the project. The `AGENTS.md`
block is committed, so a teammate who clones only that repository gets it too.

```bash
~/.compforge/scripts/setup/init.sh
~/.compforge/scripts/setup/init.sh --verify   # later: is the guard still alive?
```

## Plugin marketplace (experimental)

Instead of the symlink install, add the `forge` catalog and install the plugin:

```text
/plugin marketplace add LooSung/compforge
/plugin install compforge@forge
```

If `forge` is already added from DomainForge or FuseForge, skip the first line;
one catalog lists all three packs. `init.sh` and `doctor.sh` come with the
script install, not the plugin.

The slash commands carry their main workflow, so they start without reading
plugin files; supporting skills and documents are read on demand.

Plugin files live in `~/.claude/plugins/cache/`, outside your project, so
Claude Code asks before reading them. Approve the prompt when it appears, or
add this rule to `~/.claude/settings.json` (required for `claude -p`):

```json
{ "permissions": { "allow": ["Read(~/.claude/plugins/cache/forge/**)"] } }
```

Update with `claude plugin marketplace update forge` and
`claude plugin update compforge@forge`; remove with
`claude plugin uninstall compforge@forge`. The plugin registers the same
`/compforge:*` commands as the symlink install, so use one path, not both.
Evidence and limits:
[marketplace-2026-11-19](../verification/marketplace-2026-11-19.md).

## Slash commands

```text
/compforge:craft Start Discovery for the checkout flow. No code yet.
/compforge:craft Add a quantity stepper to the cart item
/compforge:refactor Refactor the imported cart module without changing behavior
/compforge:consult Review the cart state placement
/compforge:test Strengthen tests for the cart quantity hook
/compforge:review Review PR 42
/compforge:jira Write one work card for the cart quantity stepper. Do not edit files.
```

## Update after pull

```bash
cd ~/.compforge && git pull && ./scripts/setup/install.sh update
```

Skill content updates immediately via symlinks; re-run `scripts/setup/install.sh update` when new link targets are added.

## Verify a candidate checkout

Maintainers can validate the current checkout without changing installed Claude
or Codex links:

```bash
./scripts/ci/harness-smoke.sh live claude
```

The check first runs Claude's strict validator against an isolated view of the
candidate package. The positive probe then loads this checkout for one session
with `--plugin-dir` and invokes a uniquely named temporary command that reports
the resolved plugin root, then `/compforge:refactor` and `/compforge:consult`
activation probes. Positive probes use `--permission-mode dontAsk` because
Claude plan mode refused the activation token. The unique name prevents an
older installed command from satisfying the candidate check. The negative probe
uses Claude safe mode.
Both probes leave `~/.claude` and `~/.codex` links unchanged.

## Reference example

```text
Use examples/todo-react-feature as the structural reference for the filter in the URL.
```

See [Codex](codex.md) and [Antigravity](antigravity.md) for the other harnesses.
Release evidence: [harness verification](../verification/harness-v1.0.0.md).
