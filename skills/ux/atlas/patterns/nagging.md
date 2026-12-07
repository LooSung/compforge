# Nagging · 반복 요청

- Slug: `nagging` · Kind: concept · Category: `dark-patterns` (Dark patterns)
- Summary: Requests that keep coming back after you close them.
- Summary (ko): 닫아도 계속 뜨는 요청

Nagging shows requests to turn on notifications, rate the app, or sign up again on every screen after people decline, until they give in. The right way is to ask once, offer Don't ask again, and remember that choice.

## Origin

Colin M. Gray and colleagues popularized it as a distinct dark pattern type in their 2018 CHI paper, describing interfaces that repeatedly interrupt tasks with the same request.

## When to use

- You decide how often to ask for permissions, ratings, or upgrades.
- You decide how long to remember a refusal.
- You review the choices in request popups.

## When not to use

- There's only Later and no way to decline.
- You'd show it again on another screen every time it's closed.
- You'd clear the refusal record with every app update.

## Accessibility

- Open requests as dialogs that close with Esc.
- Make Don't ask again a real button.
- Return focus to where it was after closing.
- Don't interrupt work with sudden popups.

## Alternatives

- [Permission Priming](permission-priming.md) — Asking once at the moment it's needed.
- [Confirmshaming](confirmshaming.md) — Pressuring with decline wording.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/nagging)
