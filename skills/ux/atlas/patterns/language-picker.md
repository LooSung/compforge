# Language Picker · 언어 선택

- Slug: `language-picker` · Kind: component · Category: `settings` (Settings and permissions)
- Summary: A list that writes each language in itself and finds it in any language.
- Summary (ko): 각 언어를 그 언어로 적고 어느 말로도 찾게 하는 목록

A language picker writes each language's name in that language, with its name in the current language beside it. Searching works with either name, so people can find their way back even after switching to a language they can't read.

## When to use

- Several languages are supported.
- People must find their way back from a language switched by mistake.
- There are so many languages that search is needed.

## When not to use

- There are only two languages (use a toggle link).
- You'd show languages as flags.
- You'd force a language based on location alone.

## Accessibility

- Each language name has a lang attribute, so it's pronounced in that language.
- The search field is type="search", and a message is read when nothing matches.
- Options are radio buttons, moved through with the arrow keys.

## Alternatives

- [Combobox](combobox.md) — Choosing from a list while typing.
- [Radio Group](radio-group.md) — When there are few options.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/language-picker)
