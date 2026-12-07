# Navigation Rail · 네비게이션 레일

- Slug: `navigation-rail` · Kind: component · Category: `navigation` (Navigation)
- Summary: A slim vertical icon rail for medium viewports and tablets.
- Summary (ko): 태블릿·중간 화면 왼쪽에 얇게 고정해 주요 목적지를 전환하는 세로 아이콘 레일

Navigation rail sits along the left edge between mobile bottom tabs and full desktop sidebars, switching 3 to 7 top-level destinations while leaving generous room for content.

## When to use

- Placing a slim vertical navigation strip along the left edge on tablets and medium-width desktops.
- Keeping 3 to 7 top-level destinations always visible while preserving generous horizontal space for content.
- Bridging mobile bottom tab bars and full desktop sidebars in a responsive navigation layout.

## When not to use

- Deep nested menus with long labels (use a full Sidebar Navigation instead).
- Narrow portrait smartphones where a Bottom Tab Bar is easier to reach with a thumb.

## Accessibility

- Wrap the rail in a &lt;nav> landmark with a concise aria-label.
- Mark the active destination with aria-current="page" and pair every icon with a visible text label.
- Expose badge counts in accessible text rather than relying on tiny visual numbers alone.

## Alternatives

- [Bottom Tab Bar](bottom-tab-bar.md) — Switching top-level sections with one hand on phones.
- [Sidebar Navigation](sidebar-navigation.md) — Showing grouped, multi-level navigation on wide screens.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/navigation-rail)
