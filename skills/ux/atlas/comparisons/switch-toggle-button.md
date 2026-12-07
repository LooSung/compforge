# Switch / Toggle Button

[Switch](../patterns/switch.md) vs [Toggle Button](../patterns/toggle-button.md) · Selection and components

- Decide: Is it a device or account setting? — If it is → Switch; If it is a tool or view option → Toggle Button
- Question (ko): 설정을 켜는 건가요, 도구를 눌러 두는 건가요?

Turning a setting on and off versus keeping a tool pressed, as in an editor toolbar.

- Try: Turn on Wi-Fi and press Bold, and compare how each shows its state.

## Shared

- Both flip between on and off with a press.
- The new state applies immediately.

## Differences

| Label | Switch | Toggle Button |
| --- | --- | --- |
| Meaning | A setting is on | The button stays pressed |
| Look | A sliding knob | A filled button |
| Announced as | On/off (role=switch) | Pressed (aria-pressed) |
| Example | Wi-Fi, notifications | Bold, italic, mute |
