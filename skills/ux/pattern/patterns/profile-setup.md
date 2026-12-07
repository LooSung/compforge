# Profile Setup · 프로필 설정

- Slug: `profile-setup` · Kind: component · Category: `onboarding` (First run)
- Summary: Choosing a nickname and photo for the first time.
- Summary (ko): 닉네임과 사진을 처음 정하기

Profile setup is the step right after sign-up for choosing a nickname and photo. Before a photo is picked, it shows the nickname's first letter; it states the length rule before typing, and people can skip with Later.

## When to use

- Services where your name is visible to others.
- Only a nickname and photo are needed.
- People can use it even if they skip.

## When not to use

- Services that don't need names.
- You'd also ask for information not needed now, such as a birthday or address.
- You'd block skipping.

## Accessibility

- Connect the nickname field to its label, and tie the rules and character count with aria-describedby.
- When it breaks the rules, announce it with aria-invalid.
- Photo selection is a file input wrapped in a label, so it opens with the keyboard.
- The avatar preview is decorative, so it's aria-hidden.

## Alternatives

- [Avatar](avatar.md) — Showing the profile photo.
- [Inline Validation](inline-validation.md) — Reporting input rules right away.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/profile-setup)
