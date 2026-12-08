# How the palette is built

A quick reference for the choices `palette.py` makes, so you can adjust them with intent.

## From seed or vibe to a primary

- A **seed** hex is read as HSL. Its hue sets the brand hue; saturation is floored at 0.35 so a
  muddy input doesn't produce a flat palette, and lightness is clamped to a usable 0.42–0.58 band
  so the primary works as a button or link color.
- A **vibe** maps a mood word to a starting hue/saturation/lightness (e.g. `sunset` → warm orange,
  `ocean` → mid blue, `forest` → deep green).

## Schemes (where secondary and accent come from)

Colors are related by rotating the hue wheel:

| Scheme | Secondary | Accent | Feel |
|---|---|---|---|
| `analogous` | +30° | −30° | calm, harmonious (default) |
| `complementary` | +180° | +150° | high contrast, energetic |
| `triadic` | +120° | +240° | balanced, vivid |
| `split` | +150° | +210° | contrast without the clash |
| `monochrome` | same hue, lighter | same hue, darker | restrained, single-color |

## Neutrals

Grays are **tinted** with a trace of the brand hue (saturation ~0.04–0.14) instead of pure gray,
so backgrounds, borders and text feel like part of the same family rather than bolted on. A
matching dark-mode background, surface and text are generated from the same hue.

## Semantic colors

`success`, `warning`, `danger` and `info` sit at conventional hues (green, amber, red, blue) so
users read them instantly, tuned in saturation and lightness to sit beside the brand colors.

## Accessibility (WCAG 2.1)

Contrast ratio ranges from 1:1 (identical) to 21:1 (black on white). The thresholds:

| Use | AA | AAA |
|---|---|---|
| Normal text | 4.5:1 | 7:1 |
| Large text (≥24px, or ≥19px bold) | 3:1 | 4.5:1 |
| UI components / graphics | 3:1 | — |

The tool reports the ratio and level for the pairs that actually get used (body text on
background, muted text on background, content on primary, dark-mode text), and picks the
`primary-content` color (black or white) as whichever reads better on the primary. A pair marked
`fail` needs attention: darken the text, lighten the background, or don't pair them.

The relative-luminance and contrast formulas follow the
[WCAG 2.1 definitions](https://www.w3.org/TR/WCAG21/#dfn-contrast-ratio).

## Using the output

- **CSS** (`--css`): drops `--color-*` custom properties into `:root`; reference them as
  `var(--color-primary)`.
- **SVG** (`--svg`): a labeled swatch sheet for a design doc or a README.
- **JSON** (`--json`): the roles and the accessibility report, for a build step or a design-token
  pipeline.
