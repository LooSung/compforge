# Footer · 푸터

- Slug: `footer` · Kind: component · Category: `navigation` (Navigation)
- Summary: Site links and company details at the end of the page.
- Summary (ko): 페이지 끝의 사이트 링크, 회사 정보 모음

A footer gathers terms and help links, the company's business details and the copyright at the very bottom of the page. Long business details stay folded until someone opens them.

## When to use

- Links every page needs, such as terms, privacy policy and help.
- Business details the law asks you to publish.
- Showing where to go next to people who read to the end.

## When not to use

- Hiding menus people use often (keep them in the top navigation).
- Below an infinite scroll list (people never reach the end, so they never see it).
- Task screens in an app (move it to settings or an about screen).

## Accessibility

- Use the footer element so screen readers can jump to the contentinfo landmark.
- Name the link list's nav so it is not confused with the top navigation.
- The folded business details button reports its state with aria-expanded.

## Alternatives

- [Navbar](navbar.md) — Keeping frequent menus at the top.
- [Load More](load-more.md) — Letting people reach the footer below a long list.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/footer)
