# Model Picker · 모델 선택

- Slug: `model-picker` · Kind: component · Category: `ai` (AI screens)
- Summary: Choosing which model answers.
- Summary (ko): 답할 모델 고르기

A model picker shows the current model's name on a small button that opens a menu with a one-line note on when to use each model. Saying what each is for, rather than listing names, makes the choice easier.

## When to use

- Models with different speed and quality can be chosen.
- A setting chosen before a conversation starts.
- There are three or four models.

## When not to use

- Internal choices people needn't know about (choose automatically).
- There's only one model.
- Models are priced differently and that isn't shown.

## Accessibility

- The button is aria-haspopup=menu, and its name includes the current model.
- Items announce the selection with menuitemradio and aria-checked.
- The arrow keys move, and closing with Esc returns focus to the button.
- The selection is marked with a check.

## Alternatives

- [Dropdown Menu](dropdown-menu.md) — An ordinary selection menu.
- [Segmented Control](segmented-control.md) — Always showing two or three choices.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/model-picker)
