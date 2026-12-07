# Low Stock Indicator · 재고 표시

- Slug: `low-stock-indicator` · Kind: component · Category: `pricing-display` (Prices and discounts)
- Summary: Stating the real remaining stock and sold-out status.
- Summary (ko): 실제 남은 재고와 품절을 안내

A low stock indicator shows in stock, the number left, or sold out based on the real stock of the chosen option. It shows a number only when few are left, and when sold out, it offers what people can do next, such as a restock alert, instead of buying.

## When to use

- Stock differs by size or color.
- The remaining quantity affects the decision.
- People must know before choosing a sold-out option.

## When not to use

- It would always look low regardless of stock (see fake scarcity).
- There's no stock, as with digital goods.
- The exact stock isn't known.

## Accessibility

- Each state uses a differently shaped icon along with words, not relying on color.
- Changing the option reads the new stock state via aria-live.
- Sold-out options can still be chosen, with the next action named on the button.

## Alternatives

- [Fake Scarcity](fake-scarcity.md) — Seeing why false stock indicators are a problem.
- [Scarcity](scarcity.md) — Seeing how to state real limits.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/low-stock-indicator)
