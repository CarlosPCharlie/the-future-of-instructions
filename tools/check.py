"""Check that every language of every guide has the same sections.

    python tools/check.py

Run it after editing text. It needs nothing installed.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
bad = []

for guide in sorted((ROOT / "guides").iterdir()):
    files = sorted((guide / "content").glob("*.md"))
    ids = {}
    for f in files:
        found = []
        for part in re.split(r"^## ", f.read_text(encoding="utf-8"), flags=re.M)[1:]:
            title = part.splitlines()[0]
            m = re.search(r"<!-- id: ([\w-]+) -->", part)
            if not m:
                bad.append(f"{f.relative_to(ROOT)}: “{title}” has no id line")
                continue
            found.append(m[1])
            if not re.search(r"^> \S", part, flags=re.M):
                bad.append(f"{f.relative_to(ROOT)}: “{title}” has no summary line (>)")
        for i in {x for x in found if found.count(x) > 1}:
            bad.append(f"{f.relative_to(ROOT)}: id “{i}” appears twice")
        ids[f] = set(found)
    everything = set().union(*ids.values()) if ids else set()
    for f, s in ids.items():
        for i in sorted(everything - s):
            bad.append(f"{f.relative_to(ROOT)}: section “{i}” is missing")
    print(f"{guide.name}: {len(files)} languages, {len(everything)} sections")

print("\n".join(bad) or "All good.")
sys.exit(bool(bad))
