# Input Mask · 입력 마스크

- Slug: `input-mask` · Kind: component · Category: `text-input` (Text input)
- Summary: Automatic dashes for phone and card numbers.
- Summary (ko): 전화번호, 카드번호 자동 하이픈

An input mask adds dashes or spaces in the right places while people type only digits. They don't have to think about the format, and the stored value keeps only the digits, which is easier for the server.

## When to use

- Numbers with a fixed format, such as phone, card, or business registration numbers.
- Long numbers are less error-prone when split into groups.
- Pasted numbers come in all sorts of formats.

## When not to use

- International phone numbers whose format varies by country (use with a country picker).
- Free text without a format, such as names or addresses.
- Long text where a jumping cursor would get in the way.

## Accessibility

- Say in the label what to enter, and show a format example in the placeholder and hint.
- Match the keypad and autofill with inputmode="numeric" and autocomplete (tel, cc-number).
- Even when separators are inserted, the cursor stays after the digit just typed so people can keep going.
- Deleting a separator recalculates from the digits, so Backspace never gets stuck.

## Alternatives

- [Text Field](text-field.md) — Input without a fixed format.
- [OTP Input](otp-input.md) — Short codes taken box by box.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/input-mask)
