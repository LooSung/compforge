# A/B Test · A/B 테스트

- Slug: `ab-test` · Kind: concept · Category: `ux-research` (UX research)
- Summary: Comparing a chosen metric across randomly split groups.
- Summary (ko): 무작위로 나눠 정한 지표를 비교

An A/B test randomly splits visitors, shows them different designs, and compares a metric chosen in advance. Decide the duration and sample size before starting and judge only after collecting that much; stopping early on a peek makes it easy to mistake chance for an effect.

## When to use

- You choose whichever of two designs performs better on a metric.
- There are plenty of visitors.
- Only one thing changed, so the cause can be pinned down.

## When not to use

- There are too few visitors to fill the sample.
- You want to know why (use user interviews).
- You'd test a design that deceives or disadvantages people.

## Accessibility

- Compare only designs that both meet accessibility standards.
- Check that neither design disadvantages assistive technology users.
- Even with a better metric, don't adopt a design that can't be used with a keyboard or screen reader.

## Alternatives

- [Funnel Analysis](funnel-analysis.md) — First finding the step where people drop off.
- [Usability Test](usability-test.md) — Finding problems with a few people.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/ab-test)
