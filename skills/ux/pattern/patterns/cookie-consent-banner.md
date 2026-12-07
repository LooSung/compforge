# Cookie Consent Banner · 쿠키 동의 배너

- Slug: `cookie-consent-banner` · Kind: component · Category: `settings` (Settings and permissions)
- Summary: A fair consent banner offering Essential only, Accept all, and category toggles.
- Summary (ko): 필수만 허용·모두 허용·항목별 설정을 공정하게 제공하는 쿠키 동의 배너

Cookie consent banner asks permission before setting non-essential analytics or marketing cookies, placing reject and accept actions on equal footing alongside granular settings.

## When to use

- Requesting consent before setting non-essential analytics, advertising, or personalization cookies.
- Giving "Essential only" and "Accept all" equal prominence on the first layer for fair user choice.
- Allowing users to reopen cookie preferences and revise or revoke consent later.

## When not to use

- Sites that rely solely on strictly necessary cookies such as session or cart tokens.
- Hiding the reject option behind extra clicks as a dark pattern.

## Accessibility

- Wrap the banner in a labeled section so keyboard users can reach every consent control directly.
- Keep "Essential only" and "Accept all" at the same single-click depth with clear contrast.
- Announce saved consent choices via role="status".

## Alternatives

- [Privacy Settings](privacy-settings.md) — Managing broader in-account privacy and history controls.
- [Modal Dialog](modal-dialog.md) — Blocking access until mandatory legal acceptance is completed.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/cookie-consent-banner)
