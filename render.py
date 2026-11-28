"""Build script for the news-image-20261127 entry (local use only).

Renders render.html to entry.png with headless Chromium at 1024x1024,
then squeezes the flat-colour PNG down with a palette quantize so the
file stays small (tie-break favours smaller files). This script never
runs in the grading sandbox: main.py only copies the shipped entry.png.
"""

import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CHROME = os.path.expanduser(
    "~/.cache/ms-playwright/chromium-1255/chrome-linux64/chrome"
)
HTML = os.path.join(HERE, "render.html")
RAW = os.path.join(HERE, "entry.raw.png")
OUT = os.path.join(HERE, "entry.png")


def main() -> int:
    cmd = [
        CHROME,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--hide-scrollbars",
        "--force-device-scale-factor=1",
        "--window-size=1024,1024",
        "--screenshot=" + RAW,
        "file://" + HTML,
    ]
    subprocess.run(cmd, check=True)
    # Palette-quantize the flat black/white/red design: a handful of
    # colours is all it needs, and a palette PNG is far smaller.
    from PIL import Image

    img = Image.open(RAW).convert("RGB")
    assert img.size == (1024, 1024), img.size
    pal = img.quantize(colors=32, method=Image.Quantize.MEDIANCUT)
    pal.save(OUT, optimize=True)
    os.remove(RAW)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
