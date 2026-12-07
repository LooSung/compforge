# Image Cropper · 이미지 자르기

- Slug: `image-cropper` · Kind: component · Category: `special-input` (Special input)
- Summary: Framing a profile photo.
- Summary (ko): 프로필 사진 영역 맞추기

An image cropper lets people drag a photo and zoom it with a slider to choose what fits in a round frame. A small preview shows how it will actually look.

## When to use

- Images must be cut to a fixed ratio, such as profile photos or thumbnails.
- Faces sit in different places in uploaded photos.
- The result shows small, so it needs checking first.

## When not to use

- Photo editing is the main feature (use a dedicated editor).
- The original must be shown as is.
- Automatic face detection is enough.

## Accessibility

- The crop area takes focus and the arrow keys move the photo, so it works without a pointer.
- Zoom is a named range input.
- Movement is limited so the photo always fills the area.
- The darkened outside area is decorative, so it's aria-hidden.

## Alternatives

- [File Upload](file-upload.md) — The step before, choosing a photo.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/image-cropper)
