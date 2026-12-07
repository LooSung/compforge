# Status Quo Bias · 현상 유지 편향

- Slug: `status-quo-bias` · Kind: concept · Category: `cognitive-bias` (Cognitive biases)
- Summary: People prefer keeping their current state even when a better option exists.
- Summary (ko): 더 나은 대안이 있어도 익숙한 현재 상태를 그대로 유지하려는 경향

Status quo bias makes switching feel riskier and heavier than staying put. Clearly showing what changes and guaranteeing an easy way back lowers the barrier to adopting better options.

## Origin

Identified in 1988 by economists William Samuelson and Richard Zeckhauser, showing that people stick with their current state even when superior options are available.

## Example

Offering a reversible "Try new view" toggle with an explicit switch-back control lowers anxiety and resistance during major UI updates.

Source: GitHub Docs — https://docs.github.com

## When to use

- Guiding users through UI redesigns, plan migrations, or upgraded settings.
- Comparing what changes vs what stays the same alongside an easy rollback path.
- Offering reversible previews so users can try a new state with low anxiety.

## When not to use

- Disguising unfavorable paid changes or terms as keeping the current plan.
- Flipping existing user preferences silently without notice.

## Accessibility

- State what changes and how to revert in plain text so every user can decide with confidence.
- Expose preview toggle states clearly with aria-pressed or live status text.

## Alternatives

- [Default Effect](default-effect.md) — Focusing on why pre-selected initial options tend to stick.
- [Loss Aversion](loss-aversion.md) — Addressing the fear of losing existing benefits during a switch.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/status-quo-bias)
