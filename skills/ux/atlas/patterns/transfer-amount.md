# Transfer Amount · 송금 금액 입력

- Slug: `transfer-amount` · Kind: component · Category: `finance` (Money and verification)
- Summary: Read a large amount back in words and add to it with buttons.
- Summary (ko): 큰 금액을 말로 읽어 주고 버튼으로 빠르게 더하는 입력

An amount field that shows the sum large and reads it back below in words, such as "150 thousand won". Buttons add common amounts such as 10,000 or 50,000 won, and going past the balance is flagged at once.

## When to use

- Having someone type an amount of money, such as for a transfer, top-up or withdrawal.
- Amounts long enough that a missing zero is easy to miss.
- Letting common amounts be added with a button.

## When not to use

- Choosing from a few fixed amounts (use selection cards).
- Stepping a small whole number up and down (use a number input).
- Filtering by a price range (use a range slider).

## Accessibility

- Tie the amount read in words, such as "150 thousand won", to the field with aria-describedby.
- Past the balance, set aria-invalid and announce "More than your balance" as a status message.
- Use inputMode="numeric" so phones open the number keypad.

## Alternatives

- [Number Stepper](number-stepper.md) — Changing a small number one step at a time.
- [Radio Card](radio-card.md) — Choosing from a few fixed amounts, such as top-up sums.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/transfer-amount)
