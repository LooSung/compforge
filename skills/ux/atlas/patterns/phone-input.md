# Phone Input · 전화번호 입력

- Slug: `phone-input` · Kind: component · Category: `text-input` (Text input)
- Summary: Pick a country code, then type the number in its format.
- Summary (ko): 국가 번호를 고르고 형식에 맞춰 입력

A phone input asks for the country code first and groups the number in that country's format as people type. When stored, the digits become the international form that starts with +82.

## When to use

- Sign-up, delivery or identity checks that must accept numbers from abroad.
- Numbers must be shown with each country's length and grouping.
- The number goes to an SMS service in international form, such as +82.

## When not to use

- Services that only take domestic numbers (an input mask is enough without a country).
- Screens that do not need a number (ask only when it is needed).
- The country is already known (preset it from the address).

## Accessibility

- Name the country picker too, such as "Country code", so it is told apart from the number field.
- type="tel" and autoComplete turn on the number keypad and saved number autofill.
- Hyphens are only shown; the stored value keeps digits, so pasted numbers work too.

## Alternatives

- [Input Mask](input-mask.md) — Adding hyphens in one country's format only.
- [OTP Input](otp-input.md) — The next step, entering the code sent to the number.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/phone-input)
