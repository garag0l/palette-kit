#!/usr/bin/env python3
"""Build a cohesive, accessibility-checked color palette from a seed or a vibe.

Offline, standard library only. Give it a hex color or a one-word mood; get back
a full set of roles (brand, neutrals, semantic), each with a WCAG contrast check
against where it is used, plus ready-to-paste CSS variables and an SVG swatch
sheet.

Usage:
    python3 scripts/palette.py --seed "#6d28d9"
    python3 scripts/palette.py --vibe sunset --scheme triadic
    python3 scripts/palette.py --seed "#2563eb" --css        # print CSS :root vars
    python3 scripts/palette.py --vibe forest --svg out.svg    # write a swatch sheet
    python3 scripts/palette.py --seed "#2563eb" --json
"""
import argparse
import colorsys
import json
import re
import sys

# one-word moods -> a base HSL (hue 0-360, sat 0-1, light 0-1)
VIBES = {
    "sunset": (18, 0.85, 0.55), "ocean": (205, 0.75, 0.45), "forest": (140, 0.55, 0.38),
    "corporate": (215, 0.65, 0.48), "cyberpunk": (300, 0.85, 0.55), "pastel": (330, 0.50, 0.72),
    "earth": (28, 0.45, 0.42), "mint": (160, 0.55, 0.50), "rose": (345, 0.70, 0.58),
    "slate": (220, 0.20, 0.45), "gold": (42, 0.80, 0.50), "grape": (270, 0.65, 0.50),
    "coral": (6, 0.78, 0.62), "teal": (180, 0.65, 0.42), "mono": (220, 0.08, 0.45),
}
HEX_RE = re.compile(r"^#?([0-9a-fA-F]{6}|[0-9a-fA-F]{3})$")


def hex_to_rgb(h):
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def rgb_to_hex(rgb):
    return "#" + "".join("%02x" % max(0, min(255, round(c))) for c in rgb)


def hex_to_hsl(h):
    r, g, b = (c / 255 for c in hex_to_rgb(h))
    hue, light, sat = colorsys.rgb_to_hls(r, g, b)
    return hue * 360, sat, light


def hsl_to_hex(hue, sat, light):
    sat = max(0.0, min(1.0, sat))
    light = max(0.0, min(1.0, light))
    r, g, b = colorsys.hls_to_rgb((hue % 360) / 360, light, sat)
    return rgb_to_hex((r * 255, g * 255, b * 255))


def _lin(c):
    c /= 255
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def luminance(h):
    r, g, b = hex_to_rgb(h)
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def contrast(h1, h2):
    l1, l2 = luminance(h1), luminance(h2)
    hi, lo = max(l1, l2), min(l1, l2)
    return round((hi + 0.05) / (lo + 0.05), 2)


def wcag_level(ratio, large=False):
    if ratio >= 7 and not large:
        return "AAA"
    if ratio >= 4.5:
        return "AAA" if large else "AA"
    if ratio >= 3 and large:
        return "AA"
    return "fail"


def best_text_on(bg):
    """Return black or white, whichever reads better on bg."""
    return "#111418" if contrast(bg, "#111418") >= contrast(bg, "#ffffff") else "#ffffff"


SCHEMES = {
    "analogous": [0, 30, -30],
    "complementary": [0, 180, 150],
    "triadic": [0, 120, 240],
    "split": [0, 150, 210],
    "monochrome": [0, 0, 0],
}


def build(seed_hex=None, vibe=None, scheme="analogous"):
    if seed_hex:
        if not HEX_RE.match(seed_hex):
            raise ValueError("seed must be a hex color like #6d28d9")
        hue, sat, light = hex_to_hsl(seed_hex)
        sat = max(sat, 0.35)  # keep brand colors from going flat
    else:
        hue, sat, light = VIBES[vibe]
    primary = hsl_to_hex(hue, sat, max(0.42, min(light, 0.58)))
    ph, ps, pl = hex_to_hsl(primary)

    rot = SCHEMES.get(scheme, SCHEMES["analogous"])
    if scheme == "monochrome":
        secondary = hsl_to_hex(ph, max(ps - 0.15, 0.1), min(pl + 0.18, 0.72))
        accent = hsl_to_hex(ph, min(ps + 0.1, 1.0), max(pl - 0.16, 0.28))
    else:
        secondary = hsl_to_hex(ph + rot[1], ps * 0.9, pl)
        accent = hsl_to_hex(ph + rot[2], min(ps + 0.1, 1.0), pl)

    # tinted neutrals: carry a trace of the brand hue so grays feel intentional
    def neutral(light_, sat_=0.06):
        return hsl_to_hex(ph, sat_, light_)

    bg = neutral(0.99, 0.04)
    surface = neutral(0.96, 0.05)
    border = neutral(0.85, 0.06)
    text = neutral(0.16, 0.14)
    text_muted = neutral(0.42, 0.10)

    # dark-mode background from the same hue
    bg_dark = hsl_to_hex(ph, 0.14, 0.11)
    surface_dark = hsl_to_hex(ph, 0.13, 0.15)
    text_dark = hsl_to_hex(ph, 0.08, 0.92)

    semantic = {
        "success": hsl_to_hex(145, 0.55, 0.40),
        "warning": hsl_to_hex(40, 0.90, 0.48),
        "danger": hsl_to_hex(2, 0.72, 0.50),
        "info": hsl_to_hex(205, 0.75, 0.46),
    }

    roles = {
        "primary": primary,
        "primary-content": best_text_on(primary),
        "secondary": secondary,
        "accent": accent,
        "background": bg,
        "surface": surface,
        "border": border,
        "text": text,
        "text-muted": text_muted,
        "background-dark": bg_dark,
        "surface-dark": surface_dark,
        "text-dark": text_dark,
        **semantic,
    }

    # accessibility checks for the pairs that actually get used
    checks = [
        ("text on background", text, bg, False),
        ("text-muted on background", text_muted, bg, False),
        ("primary-content on primary", roles["primary-content"], primary, False),
        ("text-dark on background-dark", text_dark, bg_dark, False),
        ("primary on background (as large text)", primary, bg, True),
    ]
    a11y = []
    for name, fg, b, large in checks:
        r = contrast(fg, b)
        a11y.append({"pair": name, "fg": fg, "bg": b, "ratio": r, "level": wcag_level(r, large)})

    return {
        "input": seed_hex or ("vibe:" + vibe),
        "scheme": scheme,
        "roles": roles,
        "accessibility": a11y,
    }


def to_css(p):
    lines = [":root {"]
    for k, v in p["roles"].items():
        lines.append(f"  --color-{k}: {v};")
    lines.append("}")
    return "\n".join(lines) + "\n"


def to_svg(p):
    roles = p["roles"]
    brand = ["primary", "secondary", "accent"]
    neutral = ["background", "surface", "border", "text", "text-muted"]
    semantic = ["success", "warning", "danger", "info"]
    groups = [("Brand", brand), ("Neutral", neutral), ("Semantic", semantic)]
    SW, GAP, PAD, TOP = 150, 16, 28, 54
    cols = max(len(g[1]) for g in groups)
    width = PAD * 2 + cols * SW + (cols - 1) * GAP
    row_h = 128
    height = TOP + len(groups) * (row_h + 34) + PAD
    font = "font-family=\"ui-sans-serif,system-ui,-apple-system,Segoe UI,Roboto,sans-serif\""
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" '
        f'role="img" aria-label="Color palette generated from {p["input"]}">',
        f'<rect width="100%" height="100%" rx="14" fill="{roles["background"]}"/>',
        f'<text x="{PAD}" y="34" {font} font-size="20" font-weight="700" fill="{roles["text"]}">'
        f'Palette &#183; {p["input"]} &#183; {p["scheme"]}</text>',
    ]
    y = TOP
    for label, keys in groups:
        out.append(f'<text x="{PAD}" y="{y + 14}" {font} font-size="12" font-weight="600" '
                   f'fill="{roles["text-muted"]}" letter-spacing="1">{label.upper()}</text>')
        y2 = y + 24
        for i, key in enumerate(keys):
            x = PAD + i * (SW + GAP)
            col = roles[key]
            txt = best_text_on(col)
            out.append(f'<rect x="{x}" y="{y2}" width="{SW}" height="{row_h}" rx="10" fill="{col}" '
                       f'stroke="{roles["border"]}" stroke-width="1"/>')
            out.append(f'<text x="{x + 14}" y="{y2 + row_h - 34}" {font} font-size="13" '
                       f'font-weight="600" fill="{txt}">{key}</text>')
            out.append(f'<text x="{x + 14}" y="{y2 + row_h - 16}" font-size="12" '
                       f'font-family="ui-monospace,monospace" fill="{txt}" opacity="0.9">{col}</text>')
        y += row_h + 34
    out.append("</svg>")
    return "\n".join(out) + "\n"


def render_text(p):
    lines = [f"Palette from {p['input']}  (scheme: {p['scheme']})", ""]
    lines.append("Roles:")
    for k, v in p["roles"].items():
        lines.append(f"  {k:<18} {v}")
    lines.append("")
    lines.append("Accessibility (WCAG contrast):")
    for c in p["accessibility"]:
        mark = "ok " if c["level"] != "fail" else "!! "
        lines.append(f"  {mark}{c['pair']:<36} {c['ratio']:>5}:1  {c['level']}")
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description="Generate a cohesive, accessible color palette.")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--seed", help="base hex color, e.g. #6d28d9")
    g.add_argument("--vibe", choices=sorted(VIBES), help="a one-word mood")
    ap.add_argument("--scheme", choices=sorted(SCHEMES), default="analogous")
    ap.add_argument("--css", action="store_true", help="print CSS :root variables")
    ap.add_argument("--json", action="store_true", help="print the palette as JSON")
    ap.add_argument("--svg", nargs="?", const="-", help="write an SVG swatch sheet (path, or - for stdout)")
    args = ap.parse_args(argv)
    try:
        p = build(seed_hex=args.seed, vibe=args.vibe, scheme=args.scheme)
    except ValueError as e:
        ap.error(str(e))
    if args.json:
        print(json.dumps(p, indent=2))
    elif args.css:
        sys.stdout.write(to_css(p))
    elif args.svg:
        svg = to_svg(p)
        if args.svg == "-":
            sys.stdout.write(svg)
        else:
            with open(args.svg, "w", encoding="utf-8", newline="\n") as f:
                f.write(svg)
            print("wrote " + args.svg)
    else:
        sys.stdout.write(render_text(p))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
