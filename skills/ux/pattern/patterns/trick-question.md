# Trick Question · 함정 질문

- Slug: `trick-question` · Kind: concept · Category: `dark-patterns` (Dark patterns)
- Summary: Wording that confuses people into a choice they didn't want.
- Summary (ko): 뜻을 헷갈리게 써서 원치 않는 선택을 하게 하기

A dark pattern that stacks negatives or changes what a tick means from item to item, so a quick read leads to the unwanted option. The fair way is to describe what happens when the box is ticked in one plain, positive sentence and leave it off by default.

## Origin

It's one of the types Harry Brignull described when he coined the term dark pattern in 2010. Sign-up forms that mixed "tick to opt out" with "tick to opt in" are the classic example.

## When to use

- Reviewing consent or notification wording.
- Choosing a checkbox's default and how its sentence reads.
- Writing confirmation questions for cancelling or deleting an account.

## When not to use

- Stacking negatives such as "don't untick if you don't want".
- A tick means different things for different items on one screen.

## Accessibility

- Name each checkbox with a positive sentence about what ticking it does.
- Put "(optional)" in the name of optional items so it is read with them.

## Alternatives

- [Pre-checked Opt-in](pre-checked-opt-in.md) — Consent is switched on in advance.
- [Confirmshaming](confirmshaming.md) — Wording that guilt-trips people for declining.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/trick-question)
