# 404 Page · 찾을 수 없는 페이지

- Slug: `not-found-page` · Kind: component · Category: `empty-error` (Empty states and errors)
- Summary: A way back when the address is wrong.
- Summary (ko): 주소가 틀렸을 때 돌아갈 길

A 404 page explains in plain words what happened when people land on an address that doesn't exist, and offers a way on through search or the home page. The next step comes before the error code.

## Origin

404 is the HTTP status code a web server returns when it can't find a page at the requested address, which is why this screen is commonly called a 404 page.

## When to use

- People arrive at a page whose address changed or that was deleted.
- Many people come from outside links or old bookmarks.
- There's a way to find it again within the site.

## When not to use

- The page can't be viewed for lack of permission (use permission denied).
- The service is under maintenance (use a maintenance page).
- You know the new address (redirect straight to it).

## Accessibility

- The title ("Page not found") is read first, with the number 404 as supporting information.
- The search form uses role="search" and a hidden label so people can search right away.
- Keep the site header and footer so there are ways to go elsewhere.
- The server really returns a 404 status code so search engines and assistive technology can tell.

## Alternatives

- [Permission Denied](permission-denied.md) — The page exists but can't be viewed.
- [Error State](error-state.md) — Only part of a page failed to load.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/not-found-page)
