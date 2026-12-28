# Palette Kit

Turn a brand color or a mood into a full color palette, with dark mode, CSS variables and WCAG contrast checks.

[![CI](https://github.com/garag0l/palette-kit/actions/workflows/ci.yml/badge.svg)](https://github.com/garag0l/palette-kit/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/readme-dark.svg">
  <img src="docs/readme-light.svg" width="760" alt="Six colors generated from the word sunset, with their hex codes">
</picture>

```bash
npx skills add garag0l/palette-kit
```

That adds it to Claude Code and other coding agents as a skill. [Other ways to install](#install)

A Claude skill that turns "what colors should I use?" into a palette you can actually ship. Give it a hex code you already have, or just a vibe, and get every role a site or app needs — not three swatches you still have to build around.

## Why this exists

Picking colors is two hard problems wearing one coat: choosing colors that go together, and making sure the result is readable. A language model asked for "a nice palette" will happily hand you five hex codes with light-gray text on a white background — harmonious and unusable.

This splits it. The generator does the color theory and the math: it derives secondary and accent colors from a real harmony, tints the neutrals with the brand hue so they belong, builds a dark-mode set, and runs **WCAG contrast checks** on every pair that gets used. Claude does the judgement — which vibe, which scheme, how to wire it into your project. You get a palette that's coherent *and* accessible, in one step.

## What you get

For every palette:

- **Brand** — primary, secondary, accent, on a scheme you pick (analogous, complementary, triadic, split, monochrome).
- **Neutrals** — background, surface, border, text, muted text, tinted with the brand hue.
- **Dark mode** — matching background, surface and text.
- **Semantic** — success, warning, danger, info.
- **Accessibility** — WCAG contrast ratio and AA/AAA level for each real pairing, with `primary-content` auto-set to black or white for readability.
- **Outputs** — a human report, CSS `:root` variables, a JSON token set, or an SVG swatch sheet.

## Install

The skill sits at the repository root, so a clone drops straight into your skills directory.

### Claude Code

```bash
# all projects
git clone https://github.com/garag0l/palette-kit.git ~/.claude/skills/palette-kit
# one project, from inside it
git clone https://github.com/garag0l/palette-kit.git .claude/skills/palette-kit
```

### Claude.app and Claude Desktop

Download this repository as a ZIP (**Code → Download ZIP**) and upload it as a skill under **Settings → Capabilities → Skills**.

### Other agents

Open Agent Skills format: a folder with `SKILL.md`, a Markdown reference and one dependency-free Python script. Copy it into your agent's skills directory.

## Usage

Just ask:

```
Give me a color palette for a calm meditation app.
Build a palette around #2563eb for my dashboard.
I need accessible colors for a finance site — something trustworthy.
```

The generator also runs on its own, with Python 3 and no packages (CI tests 3.11 and 3.13):

```bash
python3 scripts/palette.py --seed "#6d28d9"                 # report with contrast checks
python3 scripts/palette.py --vibe sunset --scheme triadic
python3 scripts/palette.py --seed "#2563eb" --css           # CSS :root variables
python3 scripts/palette.py --vibe forest --svg palette.svg  # swatch sheet
python3 scripts/palette.py --seed "#2563eb" --json          # roles + accessibility
```

Vibes: sunset, ocean, forest, corporate, cyberpunk, pastel, earth, mint, rose, slate, gold, grape, coral, teal, mono.

## What's inside

| File | Purpose |
|---|---|
| [`SKILL.md`](SKILL.md) | The workflow: generate, read the a11y report, match output to the task |
| [`references/color-theory.md`](references/color-theory.md) | How roles, schemes, neutrals and the WCAG checks are derived |
| [`scripts/palette.py`](scripts/palette.py) | The offline generator |
| [`examples/`](examples) | Generated swatch sheets and a CSS sample |

## How it's tested

19 tests cover the color math — hex/RGB/HSL round-trips, the WCAG contrast formula (black on white is exactly 21:1), the AA/AAA thresholds, and black-vs-white text selection — plus palette assembly (every role present and a valid hex, body text clears AA, scheme actually changes the accent, a bad seed is rejected) and the outputs (CSS has `:root` vars, the SVG is valid XML with no duplicate attributes). CI runs the suite on Linux and Windows, then generates a palette in every scheme and asserts the SVG parses.

```bash
python3 -m unittest discover -s tests
```

Limits: this makes a coherent, accessible starting palette — it does not know your brand's personality or your competitors' colors. Treat it as a strong first draft to react to, and adjust the seed or scheme to taste. The contrast math is sRGB WCAG 2.1; it does not model color-blindness simulation.

## Contributing

Issues and pull requests welcome: a vibe to add, a scheme, a better neutral ramp, a colorblind-safe check. Keep the script standard-library-only and offline.

## More from Murat Bekgi

- [readme-hero](https://github.com/garag0l/readme-hero): animated terminal for a README
- [squeegee](https://github.com/garag0l/squeegee): before and after images for a README
- [sincerely](https://github.com/garag0l/sincerely): does this sound like AI?

I'm a penetration tester and write about security at [muratbekgi.com](https://muratbekgi.com).

## License

[MIT](LICENSE). By [Murat Bekgi](https://muratbekgi.com).

If this saved you from fighting a color picker, a star helps other people find it.
