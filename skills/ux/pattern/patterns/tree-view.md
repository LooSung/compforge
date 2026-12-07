# Tree View · 트리 뷰

- Slug: `tree-view` · Kind: component · Category: `disclosure` (Disclosure)
- Summary: A nested list, like folders.
- Summary (ko): 폴더처럼 중첩된 목록

A tree view shows folders within folders as an indented list, and people open only the branches they need. It handles deep data such as file explorers and org charts.

## When to use

- Structures of unknown depth, such as files and folders.
- People need to move across several levels to choose items.
- You show the position within the whole structure too.

## When not to use

- Menus with only one or two levels (use a sidebar or an accordion).
- Mobile screens (a list that moves screen by screen is easier).
- Lists where order matters.

## Accessibility

- Use a WAI-ARIA tree: role="tree", treeitem, and group with aria-level.
- The whole tree is one Tab stop; ↑/↓ move, → expands or enters, and ← collapses or goes to the parent.
- Folders announce their state with aria-expanded and files with aria-selected.
- Home and End move to the first and last items.

## Alternatives

- [Sidebar Navigation](sidebar-navigation.md) — Shallow structures such as app menus.
- [Accordion](accordion.md) — Folding a single level.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/tree-view)
