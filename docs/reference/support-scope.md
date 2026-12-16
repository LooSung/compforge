# Compforge support scope

This document records the currently tested Compforge scope. It is a compatibility
guide for a skill pack, not a hosted-service SLA.

## Supported frontend scope

- TypeScript + React with Vite: feature-folder and Feature-Sliced Design references.
- TypeScript + React with Next.js App Router: `react-next-app` reference.
- Component boundaries, server/client/URL state placement, Craft, Refactor,
  Consult, and `compforge init` enforcement (ESLint zones or steiger,
  `no-explicit-any`, and a `strict: true` tsconfig check).

Vue, Angular, Svelte, plain JS, mobile-native, and backend work are outside
this pack. DomainForge covers backend OOP/DDD.

The three todo apps are executable references, not product boilerplates.

## Canonical harness paths

| Harness | Supported load path | Invocation |
|---|---|---|
| Claude Code | `~/.claude/skills/compforge` and `~/.claude/commands/compforge` symlinks | `/compforge:craft …` (default); `/compforge:refactor …`; `/compforge:consult …`; `/compforge:test …`; `/compforge:crucible …`; `/compforge:review …`; `/compforge:jira …` |
| Claude Code | `forge` plugin marketplace: `/plugin marketplace add LooSung/compforge`, then `/plugin install compforge@forge` | same slash commands |
| Codex CLI | `~/.codex/skills/compforge` symlink | select `compforge`, then `Use Compforge craft: …` (default); `refactor: …`; `consult: …`; `test: …`; `crucible: …`; `review: …`; `jira: …` |
| Antigravity (app and `agy` CLI) | `~/.gemini/config/skills/compforge` symlink | `Use Compforge craft: …` (default); the same command names as Codex |

The marketplace path is **experimental**: install, update, removal, and
positive live probes passed, but a clean negative control is still pending
([marketplace-2026-11-19](../verification/marketplace-2026-11-19.md)). Use
one Claude Code path, not both: the symlinks and the plugin register the same
commands.

On Antigravity, `craft` loaded live through the
`~/.gemini/config/skills/compforge` link on `agy` 1.5.28, with a control before
the link was made and after it was removed. The link `install.sh` makes is
covered by the isolated-HOME install test. `refactor` and `consult` answered
only with the candidate linked into a workspace, which is inconclusive about
skill loading; `test`, `crucible`, `review`, and `jira` have not run there.
After v1.16.0 was installed, the link `install.sh` made loaded the pack the
same way. The Antigravity app has not been run: only the CLI has
([antigravity-2026-12-11](../verification/antigravity-2026-12-11.md)).

`/compforge:craft` is Claude Code's default installed slash command. Refactor,
Consult, Test, Crucible, Review, and Jira are additional installed commands.
Crucible is experimental and was added in 1.9.0; its activation probe has run
live on Claude Code only. Its independent review, added in 1.15.0, starts one
agent through the harness and has run live on Claude Code only
([crucible-review-2026-12-11](../verification/crucible-review-2026-12-11.md));
where a harness cannot start an agent, Crucible records `Review: not run`. `test` was
added in 1.8.0; its activation probe has run live on Claude Code only, and on
Codex it is covered by static packaging checks.

`doctor.sh` validates the invoked checkout's files. Installed links resolve
against `$COMPFORGE_HOME`, then a valid `~/.compforge`, then the invoked
checkout. A link to another valid Compforge pack is a warning; a link to a
non-pack directory fails. Doctor does not prove agent activation.
Maintainers can run `scripts/ci/harness-smoke.sh live <harness>` with their own
local CLI authentication. A positive run must report `COMPFORGE_LOADED`, and an
isolated negative control must report `COMPFORGE_NOT_LOADED`. Claude loads the
candidate checkout with a session-only `--plugin-dir` and verifies the plugin
root reported by a uniquely named temporary command, so an older installed
command cannot satisfy the candidate check. It never rewrites installed Claude
or Codex links. Codex uses an isolated temporary `CODEX_HOME`. Antigravity
links the candidate into a temporary workspace and never writes
`~/.gemini/config`, so it does not probe the installed link. Its prompts carry the token alone and its control passes
when an unlinked workspace does not print `COMPFORGE_LOADED`; the control is
skipped when a Compforge skill is installed under `~/.gemini/config/skills` or
`~/.agents/skills`, because `agy` loads those folders in every workspace. No provider
credential is stored in the repository.

## Automated evidence

- Pull requests and pushes run packaging/static smoke, isolated-HOME install,
  `compforge init` self-tests, and the three example `npm run check` jobs
  without provider credentials.
- Authenticated live probes are optional maintainer checks, not hosted CI gates.
- Architecture-review detectors use the Hard Rule IDs in
  `skills/principles/hard-rules.md`. Import zones, steiger, `any`, and
  `strict: true` block where `compforge init` installed them. Detector review
  comments are non-blocking by default.
- Accessibility detectors (`CONTROL_WITHOUT_ACCESSIBLE_NAME`,
  `FORM_CONTROL_WITHOUT_LABEL`, `INTERACTIVE_HANDLER_WITHOUT_KEYBOARD`) run in
  the same review. They are a text scan of JSX, so they are evidence about
  those three rules only — not an accessibility audit — and the shipped
  examples are held clean against them by `scripts/ci/test-review.py`.

## Versioning and compatibility

The pack version is the shared version in the two plugin manifests, Git tag,
and changelog. Skill maturity is tracked separately in
[`skills/stability.json`](../../skills/stability.json).

Compforge 1.x keeps this core usage contract compatible:

- the canonical harness load paths and Craft invocations above;
- the Discovery → Design → Delivery Plan → Skeleton → Implement → Test stage
  order and its human checkpoints;
- the meaning of existing Hard Rules and the Component Contract fields;
- stable skill paths used by the default execution routes.

For the pack version:

- **major** removes or incompatibly changes that core usage contract;
- **minor** adds compatible skills, checks, examples, stacks, or load paths;
- **patch** corrects guidance, packaging, tests, or documentation without
  changing the contract.

One exception: 1.16.0 removed the Cursor Agent CLI load paths in a minor
release. The Claude Code and Codex CLI paths and invocations did not change.
FuseForge before 0.14.0 requires this pack's Cursor manifest and reports
1.16.0 as incompatible.

`stable` is a maturity signal, not a promise that every sentence is frozen.
Stable guidance may improve within 1.x when the core contract remains
compatible and user-visible changes are documented. Experimental skills are
outside the compatibility promise.

CLI vendors may make a previously verified path unavailable. Until a clean
local positive/negative smoke re-establishes it, documentation should mark that
path unverified rather than claiming support.

## Not currently supported

A Compforge MCP server, Vue stacks, a listing in the official Claude plugin
directory, a standalone
Compforge CLI, and a claim that Compforge universally improves agent output are
outside this 1.0 scope.

Cursor Agent CLI is no longer a supported harness: its packaging, setup guide,
and live probe were removed. The records of its earlier verification stay under
[`../verification/`](../verification/README.md).

Accessibility enforcement stops at the three detector rules above. Focus order,
live regions, colour contrast, and screen-reader flow stay Craft/discipline
requirements — the ladder does not drop them to save lines — and are reviewed by
a human, not gated. Widening that gate is 1.x work.
