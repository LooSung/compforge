# UI pattern catalog

Vendored from [UI Pattern Atlas](https://github.com/ydj515/ui-pattern-atlas) at commit `8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4`.
MIT, Copyright (c) 2026 ydj515 - see [LICENSE](LICENSE).

The catalog contains 594 patterns/concepts and 65 comparisons.
Browse [categories](index/categories.tsv) and their per-category TSV indexes, or the
[comparison index](index/comparisons.tsv). Full guides live in `patterns/` and `comparisons/`.
Three comparison labels (Keyboard, Full-screen Page, Archive) lack catalog entries
upstream. They appear as plain text and their pattern slug cells are empty.
See [ui-patterns.md](../ui-patterns.md), next to this folder, for how agents use the catalog.

English guide text comes from `i18n/en`. Korean names, aliases, summaries, and
comparison questions come from TypeScript. JSON and TypeScript are rendered as
Markdown and TSV with wording unchanged. Each pattern links to its React demo
and component sources at the pinned commit. Those sources are not bundled.

Regenerate from a local clone, or append `--check` to verify the vendored files.

```sh
python3 scripts/atlas/import-ui-pattern-atlas.py --source <clone> [--check]
```
