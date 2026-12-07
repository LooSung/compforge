# Resume Prompt · 이어서 하기 안내

- Slug: `resume-prompt` · Kind: component · Category: `leave-return` (Leaving and returning)
- Summary: Showing where you stopped and your progress, and continuing at once.
- Summary (ko): 멈춘 곳과 진행률을 보여 주고 바로 이어 가게 하기

A resume prompt is a card that tells returning people what they were doing and how far they got, and continues with one button. It shows the progress, and keeps the choices to start over or close.

## When to use

- Content consumed in parts, such as courses, videos, or long articles.
- There's an unfinished post or order.
- People reopen the app after a while.

## When not to use

- First-time visitors (use a welcome screen).
- There's nothing to resume.
- You'd show it again every time after it's closed.

## Accessibility

- The progress element is named with the title and percentage.
- The close button has a text name.
- The whole card is a named section.

## Alternatives

- [Welcome Screen / Modal](welcome-screen.md) — Greeting first-time visitors.
- [Progress Bar](progress-bar.md) — Showing progress only.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/resume-prompt)
