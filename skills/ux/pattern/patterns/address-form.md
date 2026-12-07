# Address Form · 배송지 입력

- Slug: `address-form` · Kind: component · Category: `checkout` (Orders and payment)
- Summary: Searching and choosing an address, then typing only the details.
- Summary (ko): 검색해서 고르고 상세 주소만 입력

An address form lets people search by street or building name, choose from the list, and type only the unit details. Choosing an address moves focus straight to the details field, and it can be saved as the default address.

## When to use

- Taking a delivery address.
- An exact address without typos is needed.
- The same address will be used again.

## When not to use

- Only choosing among saved addresses (use a list selection).
- Formats differ, as with overseas addresses.
- A location must be pinned on a map.

## Accessibility

- The search area is a form with role="search".
- Search results are a list of buttons, chosen with the keyboard.
- Choosing an address moves focus to the unit details field.
- When the search finds nothing, offer manual entry and move focus to the address field when it is chosen.

## Alternatives

- [Combobox](combobox.md) — An input for choosing one item from a list.
- [Checkout Summary](checkout-summary.md) — The payment step after the address.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/address-form)
