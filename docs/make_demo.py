#!/usr/bin/env python3
"""Regenerate docs/demo.svg from a real run of the generator.

    python3 docs/make_demo.py

Standard library only. The SVG is exactly what `palette.py --vibe sunset --svg` writes.
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "demo.svg")

if __name__ == "__main__":
    subprocess.run([sys.executable, "scripts/palette.py", "--vibe", "sunset",
                    "--scheme", "analogous", "--svg", OUT], cwd=ROOT, check=True)
