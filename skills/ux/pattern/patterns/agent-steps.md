# Agent Steps · 에이전트 단계

- Slug: `agent-steps` · Kind: component · Category: `ai` (AI screens)
- Summary: Work in progress and finished steps, in order.
- Summary (ko): 진행 중인 작업과 끝낸 단계를 순서대로

Agent steps show what an agent is doing as ordered steps. Finished steps have a check and a one-line result, the current step a spinner, and the rest are dimmed, so people can see how far it has come.

## When to use

- AI work that goes through several steps, such as finding, organizing, and writing.
- Jobs that take tens of seconds or more.
- Showing intermediate results builds trust.

## When not to use

- Short answers done in one go (use a thinking indicator).
- Dozens of steps would make the list long (summarize them).
- There's no need to expose the internal process.

## Accessibility

- The ol list is aria-live, so step changes are announced.
- Each step adds Done, In progress, or Waiting in words.
- Icons and connecting lines are decorative, so they're aria-hidden.
- The spinner stops with reduced motion.

## Alternatives

- [Thinking Indicator](thinking-indicator.md) — Waiting without steps.
- [Stepper / Step Indicator](stepper.md) — Steps people move through themselves.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/agent-steps)
