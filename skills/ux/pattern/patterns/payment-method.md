# Payment Method · 결제 수단 선택

- Slug: `payment-method` · Kind: component · Category: `checkout` (Orders and payment)
- Summary: Payment methods that expand only the options the chosen one needs.
- Summary (ko): 고른 수단에만 필요한 선택을 펼치는 결제 수단

Payment method lets people choose card, wallet, or bank transfer as large radio cards. Options only one method needs, such as installments, expand inside its card only when that method is chosen.

## When to use

- There are several payment methods.
- Each method has different extra options.
- A frequently used method is the default.

## When not to use

- There's only one method.
- Screens that take card numbers directly (use the payment provider's screen).
- Prices differ by method and that isn't stated.

## Accessibility

- Radio buttons grouped with fieldset and legend let the arrow keys move between them.
- The installment choice appears only when card is chosen, so there's less to read.
- The chosen card is marked with both a border and a background.

## Alternatives

- [Radio Group](radio-group.md) — The basic form for choosing one option.
- [Checkout Summary](checkout-summary.md) — Checking the amount right before payment.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/payment-method)
