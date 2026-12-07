# Image Hotspots · 이미지 핫스팟

- Slug: `image-hotspots` · Kind: component · Category: `card-gallery` (Cards and galleries)
- Summary: Pressing a marker on an image to open a note about that part.
- Summary (ko): 이미지 위 표시를 눌러 그 부분의 설명 열기

Image hotspots place markers on the parts of a photo or drawing worth explaining. Pressing a marker opens a short note beside it; pressing another swaps the note, so people learn where each part is along with what it does.

## When to use

- Specific parts of an image, such as a product photo, a floor plan or a store picture, each have their own explanation.
- Text alone cannot make clear which part it is about, so the note must appear at the part's position.
- Notes are short enough to float over the image briefly without hiding much of it.

## When not to use

- Notes are long or full of tables and links that do not fit in a small box over the image.
- So many markers are needed that the image is covered in dots (consider a list of close-up photos or an image gallery).
- Order matters more than position (use a step-by-step guide).

## Accessibility

- Make each marker a button named after the part, such as "Lens", and report its open state with aria-expanded.
- Place each note right after its marker so Tab moves from marker to note to the next marker.
- Close the note with Escape or its close button, and return focus to the marker afterwards.
- Give the image its own text alternative, and keep the key information in the page text so it makes sense without the markers.

## Alternatives

- [Popover](popover.md) — Showing a short note beside a button or icon rather than a picture.
- [Image Gallery](image-gallery.md) — Showing a separate close-up photo for each part works better.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/image-hotspots)
