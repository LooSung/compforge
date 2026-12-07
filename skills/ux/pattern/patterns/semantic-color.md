# Semantic Color · 시맨틱 색

- Slug: `semantic-color` · Kind: concept · Category: `foundations` (Design foundations)
- Summary: Name colours by role, such as success or danger, instead of "blue-600".
- Summary (ko): 색에 'blue-600' 대신 성공, 위험 같은 역할 이름을 붙여 쓴다

Defining colours by role names such as success, danger and warning rather than by value. The same meaning gets the same colour everywhere, and changing a theme only means changing the value behind each role.

## Origin

Calling colours by role names instead of values spread widely after Salesforce's Lightning Design System introduced "design tokens" in 2014.

## When to use

- Choosing colours with meaning, such as success, error and warning.
- Supporting dark mode or themes.
- Several teams need to share colour rules.

## When not to use

- Using the brand colour for errors too.
- Writing values such as "blue-600" directly on each screen with no role.

## Accessibility

- Don't convey meaning by colour alone; add an icon or text (WCAG 1.4.1).
- Check 4.5:1 text contrast against the background for each role colour.

## Alternatives

- [Color Contrast](color-contrast.md) — Matching text contrast for role colours.
- [Interaction States](interaction-states.md) — Defining colour changes for each state.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/semantic-color)
