# Cart · 장바구니

- Slug: `cart` · Kind: component · Category: `checkout` (Orders and payment)
- Summary: A cart that totals only the products you selected.
- Summary (ko): 고른 상품만 합계에 넣는 장바구니
- Compare: [Wishlist / Cart](../comparisons/wishlist-cart.md)

A cart lists saved products where people choose what to buy this time, change quantities, and remove items. The total and the order button count only the selected products, so the amount to pay is always visible.

## When to use

- Gathering several products to pay for at once.
- Buying some now and leaving the rest.
- Changing quantities before paying.

## When not to use

- Flows that buy a single product right away (use buy now).
- Collecting products to look at later (use a wishlist).
- You'd include unselected products in the total.

## Accessibility

- Each row's checkbox is named after the product.
- Select all becomes indeterminate when only some are chosen.
- Quantities and the total are read via aria-live when they change.

## Alternatives

- [Wishlist / Bookmark](wishlist-bookmark.md) — Collecting without buying.
- [Checkout Summary](checkout-summary.md) — Checking amounts right before payment.
- [Sneak into Basket](sneak-into-basket.md) — The dark pattern of slipping in unchosen items.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/cart)
