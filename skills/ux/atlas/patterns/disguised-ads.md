# Disguised Ads · 위장 광고

- Slug: `disguised-ads` · Kind: concept · Category: `dark-patterns` (Dark patterns)
- Summary: Ads that look like content.
- Summary (ko): 콘텐츠처럼 보이는 광고

Disguised ads dress up as a download button or an article so people press them, mistaking them for a real feature. The right way is to label ads as ads and clearly separate them from real features in look and position.

## Origin

Harry Brignull named it as a dark pattern type in 2010. The US Federal Trade Commission also issued native advertising guidelines in 2015 requiring ads to be clearly separated from content and controls.

## When to use

- Ad slots and feature buttons share a screen.
- You set the rules for labeling ads.
- You check whether main buttons get lost among ads.

## When not to use

- You'd make ads look the same as real buttons.
- You'd hide the ad label in tiny print.
- You'd mix ads into content lists without telling them apart.

## Accessibility

- Put the word Ad on the ad area.
- Put specific information, such as the file size, in the real feature button's name.
- Keep ad links and feature buttons distinguishable for screen readers too.
- Keep ads away from feature buttons.

## Alternatives

- [Button](button.md) — A button hierarchy that makes the main action clear.
- [Card Grid](card-grid.md) — Laying out content and ads separately.
- [Visual Interference](visual-interference.md) — When the product skews the visual weight of its own choices instead of disguising an ad.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/disguised-ads)
