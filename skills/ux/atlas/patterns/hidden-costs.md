# Hidden Costs · 숨은 비용

- Slug: `hidden-costs` · Kind: concept · Category: `dark-patterns` (Dark patterns)
- Summary: Charges that appear at the last step.
- Summary (ko): 마지막 단계에서 붙는 요금

Hidden costs show only a low price on the first screen and add mandatory fees such as booking fees or shipping at the last step of checkout, so people pay a different amount than they first saw. The right way is to include every unavoidable cost in the first price shown.

## Origin

Harry Brignull listed it as a dark pattern type in 2010. Also known as drip pricing because costs trickle in step by step, it is a primary focus of the US Federal Trade Commission's junk-fee rules.

## When to use

- You align price display from listings or seat selection through checkout.
- You decide when to show mandatory costs such as booking fees or shipping.
- You find where the final amount changes.

## When not to use

- You'd leave out mandatory costs so the first price looks low.
- You'd add costs at the last step.
- You'd give costs vague names.

## Accessibility

- Write which costs are included next to the price.
- Align totals with tabular-nums.
- Don't highlight extra costs with color alone.
- Show the final amount once more before payment.

## Alternatives

- [Receipt Summary](receipt-summary.md) — Showing the breakdown of the amount paid.
- [Sneak into Basket](sneak-into-basket.md) — When unwanted items are added.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/hidden-costs)
