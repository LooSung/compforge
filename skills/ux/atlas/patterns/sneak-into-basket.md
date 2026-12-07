# Sneak into Basket · 장바구니 몰래 담기

- Slug: `sneak-into-basket` · Kind: concept · Category: `dark-patterns` (Dark patterns)
- Summary: Adding products or options to the cart without consent.
- Summary (ko): 동의 없이 상품이나 옵션을 장바구니에 추가

Sneak into basket puts insurance, donations, or paid options people didn't choose into the cart in advance, so they're paid for unless noticed. The right way is to show extras as unchecked choices.

## Origin

Harry Brignull listed it as a dark pattern type in 2010. The EU Consumer Rights Directive (2011) also bars charging for extra items added without the buyer's explicit consent.

## When to use

- You review extra items in the cart or checkout.
- You set the standard for recommending add-ons.
- You find items that change the total.

## When not to use

- You'd add extra items in advance.
- You'd announce automatic additions only in small print.
- You'd make removing them hard.

## Accessibility

- Extra items start as unchecked checkboxes.
- Update the total in words whenever it changes.
- Don't hide automatic additions in small gray text.
- A label makes the whole sentence clickable.

## Alternatives

- [Hidden Costs](hidden-costs.md) — Charges added at the end.
- [Pre-checked Opt-in](pre-checked-opt-in.md) — Turning on optional consent in advance.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/sneak-into-basket)
