# Floating Label · 플로팅 라벨

- Slug: `floating-label` · Kind: component · Category: `text-input` (Text input)
- Summary: A label that moves up once you type.
- Summary (ko): 입력하면 위로 올라가는 라벨

A floating label sits inside the field and moves up, smaller, when the field gets focus or a value. It saves vertical space, and the label stays visible after input.

## When to use

- Forms with few fields on narrow screens, such as login or payment.
- Fields with short labels.
- The design requires all fields to share one height.

## When not to use

- Fields with long labels or that need a hint (use a text field).
- Values are often prefilled by autofill (the label only shows small).
- Inputs with a built-in browser display, such as dates.

## Accessibility

- It's a real label element, not a placeholder, so the name stays after a value is entered.
- CSS :placeholder-shown tells the states apart, so it works without JavaScript.
- The raised label still keeps a text contrast of 4.5:1.
- The motion turns off with reduced motion.

## Alternatives

- [Text Field](text-field.md) — The basic form with the label above the field.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/floating-label)
