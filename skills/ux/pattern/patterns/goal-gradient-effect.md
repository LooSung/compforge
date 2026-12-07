# Goal-Gradient Effect · 목표 경사 효과

- Slug: `goal-gradient-effect` · Kind: concept · Category: `habit-motivation` (Habit and motivation)
- Summary: Effort accelerates as a goal draws closer.
- Summary (ko): 목표에 가까워질수록 행동 속도가 빨라진다

People move faster toward a target when the remaining distance is small and visible. Showing progress completed alongside what remains motivates follow-through.

## Origin

Proposed by psychologist Clark Hull in 1932 and popularized in digital UX through 2006 coffee stamp-card research showing effort accelerates as a goal draws near.

## Example

Displaying completed distance and remaining kilometers toward a weekly 10km goal turns the final stretch into a clear, motivating target.

Source: Nike Run Club — https://www.nike.com/nrc-app

## When to use

- Fitness goals, learning milestones, free-shipping bars, and stamp cards with a clear finish line.
- Showing both progress completed and the exact remaining amount side by side.
- Giving an achievable first step so progress feels underway right away.

## When not to use

- Moving the goalposts right before completion.
- Showing artificial progress to push unnecessary spending.
- Stacking endless mandatory targets that cause fatigue.

## Accessibility

- Mark the progress bar with role="progressbar", aria-valuenow, and aria-valuemax.
- Provide numeric text such as '8 / 10km · 2km left' alongside the visual bar.
- Announce goal completion through role="status".
- Update bar width without motion when prefers-reduced-motion is set.

## Alternatives

- [Zeigarnik Effect](zeigarnik-effect.md) — Why unfinished tasks stay top of mind.
- [Free Shipping Progress](free-shipping-progress.md) — Showing how much remains in a shopping cart.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/goal-gradient-effect)
