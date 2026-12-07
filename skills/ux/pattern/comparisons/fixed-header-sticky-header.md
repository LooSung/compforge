# Fixed Header / Sticky Header

[Fixed Header](../patterns/fixed-header.md) vs [Sticky Header](../patterns/sticky-header.md) · Navigation and layout

- Decide: Does the header start at the very top? — If so → Fixed Header; If it starts lower → Sticky Header
- Question (ko): 처음부터 상단에 붙일까, 스크롤 중 닿을 때 붙일까?

Staying pinned to the top edge from the start versus flowing in place until it reaches the top.

- Try: Scroll down both views and compare when the top bar pins to the top.

## Shared

- Stays at the top while scrolling.
- Keeps a title or main actions in view.
- Should stay short, since it covers content.

## Differences

| Label | Fixed Header | Sticky Header |
| --- | --- | --- |
| Sticks | From the start | When it reaches the top from its own place |
| Starts at | The top of the screen | Anywhere, even mid-content |
| Range | The whole page | Pushed away once its section ends |
| Example | Site header | Date dividers in a list |
