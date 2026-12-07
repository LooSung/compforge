# Autocomplete / Search Suggestion

[Autocomplete](../patterns/combobox.md) vs [Search Suggestion](../patterns/search-suggestions.md) · Input and forms

- Decide: Does it complete what the user is typing? — If so → Autocomplete; If it suggests other searches → Search Suggestion
- Question (ko): 입력 중인 단어를 완성할까, 관련 검색어를 제안할까?

Completing the query being typed versus suggesting related or popular searches.

- Try: Compare queries completed as you type with related searches on the results screen.

## Shared

- Shows a list of search terms below the search field.
- Choosing one searches for it.
- The arrow keys move through the list.

## Differences

| Label | Autocomplete | Search Suggestion |
| --- | --- | --- |
| Shows | While typing | Before typing, or with the results |
| Based on | Words that start with what was typed | Related or popular searches |
| Updates | With each character | By screen or over time |
| Example | wirel → wireless earbuds | People also search for |
