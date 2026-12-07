# Transaction History · 거래 내역

- Slug: `transaction-history` · Kind: component · Category: `finance` (Money and verification)
- Summary: Money in and out, grouped by date.
- Summary (ko): 날짜별로 묶은 입금과 출금 기록

A list of money coming in and going out, grouped by date. Money in and money out are told apart by sign and colour, and either can be shown on its own.

## When to use

- Showing the record of money coming into and going out of an account or wallet.
- Grouping by date so people can find when they spent what.
- Letting people see only money in or only money out.

## When not to use

- Accounting screens that sort and compare many columns (use a data table).
- General activity records that are not money (use an activity feed).
- When the details of each order matter (use expandable rows).

## Accessibility

- Put + and - before amounts so money in and out differ without colour.
- Dates are headings (h3) so people can jump by heading.
- The filter buttons use aria-pressed to say which view is on.

## Alternatives

- [Data Table](data-table.md) — Sorting and filtering many columns.
- [Activity Feed](activity-feed.md) — Showing activity other than money in time order.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/transaction-history)
