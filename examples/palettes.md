# Examples

Each SVG in this folder is a real run of `palette.py`. Reproduce them:

```bash
python3 scripts/palette.py --seed "#2563eb" --scheme complementary --svg examples/corporate-blue.svg
python3 scripts/palette.py --vibe forest --scheme analogous --svg examples/forest.svg
```

## CSS variables for `--seed "#6d28d9" --scheme triadic`

```css
:root {
  --color-primary: #6d28d9;
  --color-primary-content: #ffffff;
  --color-secondary: #d06f31;
  --color-accent: #1be66a;
  --color-background: #fcfcfd;
  --color-surface: #f5f4f5;
  --color-border: #d8d6db;
  --color-text: #28232f;
  --color-text-muted: #696076;
  --color-background-dark: #1b1820;
  --color-surface-dark: #25212b;
  --color-text-dark: #eae9ec;
  --color-success: #2e9e5d;
  --color-warning: #e99f0c;
  --color-danger: #db2a24;
  --color-info: #1d84cd;
}
```
