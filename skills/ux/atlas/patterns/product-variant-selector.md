# Product Variant Selector · 상품 옵션 조합 선택기

- Slug: `product-variant-selector` · Kind: component · Category: `checkout` (Orders and payment)
- Summary: Choosing colour and size against each combination's stock, updating the buy button.
- Summary (ko): 색상·사이즈 조합의 재고에 맞춰 옵션을 고르고 구매 버튼 상태를 갱신

A product variant selector combines options such as colour and size. Sizes sold out in the chosen colour are marked in words and disabled; when a colour change makes the chosen size unavailable, the size is released with an explanation instead of being swapped silently.

## When to use

- Stock depends on a combination of two or more options, such as colour, size or capacity.
- Some combinations sell out, so a chosen option can become invalid.
- People should see which combinations are possible before pressing buy.

## When not to use

- There is only one option (a radio group or segmented control is enough).
- There are dozens of combinations, too many for chips (choose step by step in drop-downs).
- Stock is always plentiful, so nothing ever sells out.

## Accessibility

- Make colour and size radio groups, each in a fieldset with a legend, and show the colour name in text beside the swatches.
- Mark sold-out sizes with the words "Sold out", not strikethrough alone, and disable them.
- Announce why a choice was released with role="status".
- Disable the buy button without a size and label it with what is needed, such as "Choose a size".

## Alternatives

- [Low Stock Indicator](low-stock-indicator.md) — Warning that few units are left.
- [Cart](cart.md) — Checking quantity and price after adding the chosen variant.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/product-variant-selector)
