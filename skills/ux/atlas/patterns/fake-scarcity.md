# Fake Scarcity · 가짜 희소성

- Slug: `fake-scarcity` · Kind: concept · Category: `dark-patterns` (Dark patterns)
- Summary: Pressure to buy with stock and viewer counts that aren't real.
- Summary (ko): 실제와 다른 재고·조회 수로 구매 압박

Fake scarcity rushes people with made-up numbers such as "1 left" or "37 people viewing", regardless of real stock or viewers. The right way is to show only real data, without pressuring language.

## Origin

Widely documented in Arunesh Mathur and colleagues' 2019 study of e-commerce dark patterns under 'Low-stock Messages' and 'High-demand Messages'.

## When to use

- You review stock or view count displays.
- You check the data source behind scarcity indicators.
- You draw the line for purchase-pressure wording.

## When not to use

- You'd show random or fixed numbers as stock.
- You'd put the same warning on every product.
- You'd heighten anxiety with red exclamation marks.

## Accessibility

- Write stock calmly in numbers and words.
- Don't pressure with color and exclamation marks.
- Don't let changing numbers be read continuously via aria-live.
- Show when the real data was last updated.

## Alternatives

- [Scarcity](scarcity.md) — Stating a real limit honestly.
- [Fake Urgency](fake-urgency.md) — Fake deadline timers.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/fake-scarcity)
