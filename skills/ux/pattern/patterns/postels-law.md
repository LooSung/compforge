# Postel's Law · 포스텔의 법칙

- Slug: `postels-law` · Kind: concept · Category: `ux-laws` (UX laws)
- Summary: Be liberal in the input you accept and strict in the output you produce.
- Summary (ko): 받는 입력은 너그럽게 허용하고 내보내는 출력은 엄격하게 일관성을 유지한다

Accept varied user input such as hyphens, spaces, and mixed case gracefully, normalize it automatically, and keep displayed and stored data clean and consistent.

## Origin

Coined by Jon Postel in RFC 761 (1980) as the robustness principle for TCP: be conservative in what you send and liberal in what you accept.

## Example

Pasting a message snippet like "Kakao 3333-01-2345678" extracts only the digits automatically instead of rejecting the transfer with a format error.

Source: KakaoBank — https://www.kakaobank.com

## When to use

- Phone numbers, card numbers, postal codes, and dates where users naturally include spaces or hyphens.
- Trimming whitespace or ignoring case instead of rejecting valid user input with avoidable errors.
- Accepting flexible input while normalizing stored data and displayed output to a strict format.

## When not to use

- Passwords or security tokens that must never be silently altered.
- Ambiguous inputs where guessing silently could store the wrong meaning.

## Accessibility

- Make normalized values transparent so users can confirm what was saved.
- Handle pasted values cleanly without rejecting hyphens or spaces.

## Alternatives

- [Text Field](text-field.md) — Implementing forgiving input formatting inside a form field component.
- [Progressive Disclosure](progressive-disclosure.md) — Reducing visible fields rather than normalizing input formats.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/postels-law)
