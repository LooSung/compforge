# Tool Approval · 도구 실행 승인

- Slug: `tool-approval` · Kind: component · Category: `ai` (AI screens)
- Summary: Reviewing and approving an agent's external action before it runs.
- Summary (ko): AI 에이전트가 외부 작업을 실행하기 전 사용자 승인을 받는 카드

Tool approval pauses an AI agent before side-effecting calls such as sending mail or modifying files, summarizing the action and target so the user can explicitly approve or reject it.

## When to use

- Right before an AI agent runs a hard-to-reverse external action such as sending mail, deleting files, or charging a payment.
- Automation flows where a person must review the exact target, scope, and content first.
- Pausing only high-impact steps for explicit user consent during autonomous execution.

## When not to use

- Read-only searches or lookups with no side effects.
- Asking for approval on every minor step until the workflow stalls.
- Light edits that can be reversed immediately with Undo.

## Accessibility

- Summarize the action name, target, and effect in plain language so people can judge the impact before deciding.
- Announce the approval or rejection result with role="status" so screen reader users hear the outcome immediately.
- Avoid auto-focusing the approve button so an accidental Enter key press does not trigger execution.

## Alternatives

- [Agent Steps](agent-steps.md) — Showing execution progress without pausing for approval.
- [Confirmation Dialog](confirmation-dialog.md) — Asking confirmation in a regular screen outside an agent chat.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/tool-approval)
