# Locked Content · 잠긴 콘텐츠

- Slug: `locked-content` · Kind: component · Category: `empty-error` (Empty states and errors)
- Summary: The terms for access and how to unlock it.
- Summary (ko): 이용 조건과 해제 방법 안내

Locked content shows only the beginning of something that needs a membership or payment and says what's needed to see the rest. Previewing what people will get helps them decide.

## When to use

- Content that can be partly previewed, such as paid articles, courses, or reports.
- Content visible after signing in or joining.
- The price or terms fit in one line.

## When not to use

- Someone else must grant access (use permission denied).
- Content that can't be understood when locked without a preview.
- You'd show the full content to search engines and hide it only from people.

## Accessibility

- The locked part isn't real text blurred out; it isn't rendered at all, so it can't be read by screen readers or in the page source.
- The fading gradient is decorative, so it's aria-hidden.
- State the terms (price, eligibility) in text near the button first.
- The button name states the result ("Start membership").

## Alternatives

- [Permission Denied](permission-denied.md) — Access must be requested from the owner.
- [Pricing Plan Comparison](pricing-plan-comparison.md) — Choosing among several plans.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/locked-content)
