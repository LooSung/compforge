# Miller's Law · 밀러의 법칙

- Slug: `millers-law` · Kind: concept · Category: `ux-laws` (UX laws)
- Summary: Working memory holds roughly 7±2 chunks at once.
- Summary (ko): 한 번에 기억할 수 있는 정보는 7±2개 안팎이다

Long strings of digits or options overload short-term memory. Grouping items into small meaningful chunks—such as four-digit card blocks—makes them far easier to read and verify.

## Origin

Derived from psychologist George A. Miller's 1956 paper showing human working memory holds roughly seven (plus or minus two) chunks at once.

## Example

Checkout card fields automatically group 16-digit numbers into four chunks of four digits. Scanning four short groups makes typos much easier to spot.

Source: Stripe Checkout Docs — https://docs.stripe.com/payments/checkout

## When to use

- Entering or reading long numbers such as card numbers, phone numbers, or verification codes.
- Grouping long forms or settings lists into clear thematic sections.
- Organizing navigation links into small, meaningful clusters.

## When not to use

- Artificially capping items at seven and hiding genuinely needed options.
- Forcing unrelated items into the same group just to reduce count.
- Splitting one number into separate inputs that break copy-and-paste.

## Accessibility

- Keep card or phone numbers in a single input even when formatted in groups so paste and screen readers work smoothly.
- Label each group with a clear heading or fieldset and legend.
- Use tabular-nums so digit columns stay aligned.
- Keep clear visual spacing between groups versus items within a group.

## Alternatives

- [Input Mask](input-mask.md) — Formatting grouped digits automatically while typing.
- [Hick's Law](hicks-law.md) — Reducing total choices to speed up decisions.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/millers-law)
