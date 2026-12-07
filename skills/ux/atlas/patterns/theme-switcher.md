# Theme Switcher · 화면 모드 선택

- Slug: `theme-switcher` · Kind: component · Category: `settings` (Settings and permissions)
- Summary: Three choices that say what the system setting is right now.
- Summary (ko): 시스템 설정이 지금 무엇인지 알려 주는 세 가지 선택

A theme switcher offers system, light, and dark as preview cards. When system is chosen, it also says which one is showing now, so people see the result of their choice at once.

## When to use

- Services that support dark mode.
- The default follows the device setting.
- You want to show how it looks before people choose.

## When not to use

- A single icon button switching light and dark is enough.
- There's only one theme.
- Settings other than color, such as text size.

## Accessibility

- Radio buttons grouped with fieldset and legend let the arrow keys move between them.
- The previews are decorative, so they're aria-hidden.
- The system setting's current state is read in words along with it.

## Alternatives

- [Segmented Control](segmented-control.md) — Choosing among short options in one row.
- [Radio Group](radio-group.md) — The basic form for choosing one option.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/theme-switcher)
