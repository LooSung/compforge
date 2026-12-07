# Marquee · 흐르는 글자

- Slug: `marquee` · Kind: component · Category: `text-motion` (Text motion)
- Summary: A strip that scrolls sideways without end.
- Summary (ko): 옆으로 끝없이 흘러가는 띠

A marquee scrolls short phrases such as free shipping or ships today endlessly sideways in a strip. The list is repeated twice for a seamless loop, and it pauses on hover or with a pause button.

## Origin

Named after the marquee above a theater entrance, where show names scrolled across. Early HTML even had a tag of the same name, &lt;marquee>.

## When to use

- Several short, less important phrases, such as shipping or perks.
- Listing logos or client names.
- A thin strip at the very top of the page.

## When not to use

- Announcements people must read (use a banner).
- Lists with many pressable links.
- Between paragraphs of body text, where it disrupts reading.

## Accessibility

- The second copy of the list is aria-hidden, so screen readers hear it once.
- It stops on hover or when focus enters, and there's a pause button (WCAG 2.2.2).
- With reduced motion, it doesn't scroll and wraps to show everything.
- Name the whole strip with aria-label.

## Alternatives

- [Alert Banner](alert-banner.md) — Announcements people must read.
- [Carousel](carousel.md) — Content people flick through themselves.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/marquee)
