"""Make the QR code for a guide.

    pip install segno
    python tools/make_qr.py garmin-vivoactive-5
    python tools/make_qr.py my-guide --base https://example.com/

Writes qr/<guide>.svg (for print, any size) and qr/<guide>.png (for screens).
The address in a printed code can never change, so keep the folder name for good.
"""
import argparse
import pathlib
import sys

import segno

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://carlospcharlie.github.io/the-future-of-instructions/"

p = argparse.ArgumentParser()
p.add_argument("guide", help="folder name inside guides/")
p.add_argument("--base", default=BASE, help="address where the site is published")
a = p.parse_args()

if not (ROOT / "guides" / a.guide / "index.html").exists():
    sys.exit(f"guides/{a.guide}/index.html does not exist")

url = f"{a.base.rstrip('/')}/guides/{a.guide}/"
code = segno.make(url, error="q")  # still scans with about a quarter of it damaged
out = ROOT / "qr"
out.mkdir(exist_ok=True)
code.save(out / f"{a.guide}.svg", scale=10, border=4)
code.save(out / f"{a.guide}.png", scale=16, border=4)
print(url)
