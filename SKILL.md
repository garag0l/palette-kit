---
name: palette-kit
description: "Generate a cohesive, accessibility-checked color palette from a seed hex color or a one-word vibe. Produces brand colors (primary, secondary, accent) on a chosen harmony (analogous, complementary, triadic, split, monochrome), tinted neutrals, a dark-mode set, and semantic colors (success, warning, danger, info) -- each with a WCAG contrast check against where it is used, plus ready-to-paste CSS variables and an SVG swatch sheet. Bundles an offline, standard-library generator. Use whenever someone asks for a color palette or color scheme, 'pick colors for my site/app/brand', 'colors that go with #hex', a palette for a mood or theme, help choosing accessible colors, CSS color variables, or design tokens for colors."
---

# Palette kit

You turn a starting point -- a brand color someone already has, or just a mood -- into a full,
usable color palette: not three swatches, but every role a site or app needs, checked for contrast
so the result is actually readable.

## 1. Generate, don't hand-pick hex codes

Run the generator on a seed color or a vibe:

```bash
python3 scripts/palette.py --seed "#6d28d9"                 # from a brand color
python3 scripts/palette.py --vibe sunset --scheme triadic   # from a mood
python3 scripts/palette.py --seed "#2563eb" --css           # CSS :root variables
python3 scripts/palette.py --vibe forest --svg palette.svg  # a swatch sheet to show
python3 scripts/palette.py --seed "#2563eb" --json          # roles + a11y, for tooling
```

It outputs brand colors on the chosen harmony, tinted neutrals, a dark-mode set, semantic colors,
and a **WCAG contrast report** for the pairs that matter. Start from this. Eyeballing hex codes is
how palettes end up with text nobody can read on the background.

Vibes available: sunset, ocean, forest, corporate, cyberpunk, pastel, earth, mint, rose, slate,
gold, grape, coral, teal, mono. Schemes: analogous (default), complementary, triadic, split,
monochrome. `references/color-theory.md` explains what each does.

## 2. Read the accessibility report, and fix fails

Every palette comes with contrast ratios. If a pair is marked `fail`, it is not usable as-is --
tell the user and fix it, don't ship it quietly. Options: darken the text role, lighten the
background, or regenerate with a different lightness. Body text on background should clear AA
(4.5:1); aim for AAA (7:1) where you can.

## 3. Match the output to what they're doing

- Building a site or component: give them the **CSS variables** and show how to use them
  (`color: var(--color-text); background: var(--color-background);`).
- Pitching a look: give them the **SVG swatch sheet** to drop into a doc or deck.
- Wiring a design system or Tailwind theme: give them the **JSON** and map the roles into their
  token file.

If they want a different feel, change the `--scheme` or the seed and regenerate rather than nudging
individual swatches -- the whole point is that the colors stay related.

## 4. Be honest about taste

The generator gets you a coherent, accessible starting palette fast. It does not know the brand's
personality or the competition's colors. Say that: this is a strong first palette to react to, and
the final call on feel is theirs. Offer to adjust hue, saturation or scheme once they've seen it.

## Note

This is a generator, not a brand strategy. It makes no network calls. Pair it with a logo or UI
task when the palette feeds into a larger design.
