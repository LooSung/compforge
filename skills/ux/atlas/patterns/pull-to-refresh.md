# Pull to Refresh · 당겨서 새로고침

- Slug: `pull-to-refresh` · Kind: component · Category: `gesture` (Gestures)
- Summary: Pulling the top of a list down to fetch the latest items.
- Summary (ko): 목록 상단을 아래로 당겨 최신 항목을 요청

Pull to refresh reloads the data when people pull down and release while the scroll area is at the top. A refresh button runs the same request.

## Origin

Exactly what it says: pull to refresh. It's credited to Loren Brichter, who first put it in the Twitter app Tweetie 2 in 2009.

## When to use

- People update manually a news or notification list where the latest items stack at the top.

## When not to use

- A scrolled-down position must be kept, or the refresh gesture clashes with other gestures.

## Accessibility

- A refresh button runs the same action without the touch gesture.
- Announce progress and failure in a live region.

## Alternatives

- [Spinner](spinner.md) — Only showing that a request is waiting, without a gesture.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/pull-to-refresh)
