"""Download the Zen font trio (latin subset) into scmaine_chrome/static/fonts/
and print the @font-face block (relative url()s) to paste into topbar.css.
Run once when (re)building the package; the woff2 files are committed."""
import urllib.request, re, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "scmaine_chrome", "static", "fonts")
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/125.0 Safari/537.36")
FAMILIES = [
    ("Fraunces", "Fraunces", "Fraunces:wght@500;600"),
    ("Figtree", "Figtree", "Figtree:wght@400;500;600;700"),
    ("IBM Plex Mono", "IBMPlexMono", "IBM+Plex+Mono:wght@400;500;600"),
]

def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=30).read()

BLOCK = re.compile(r"@font-face\s*\{([^}]*)\}", re.S)
FIELD = lambda n, css: (re.search(n + r"\s*:\s*([^;]+);", css) or [None, None])[1]
SRC = re.compile(r"url\((https://[^)]+\.woff2)\)")

faces = []
for fam, slug, spec in FAMILIES:
    css = get(f"https://fonts.googleapis.com/css2?family={spec}&display=swap").decode("utf-8", "ignore")
    for m in BLOCK.finditer(css):
        b = m.group(1)
        if "U+0000" not in (FIELD("unicode-range", b) or "U+0000"):
            continue  # latin-basic subset only
        w = (FIELD("font-weight", b) or "400").strip()
        um = SRC.search(b)
        if not um:
            continue
        fname = f"{slug}-{w}.woff2"
        with open(os.path.join(FONTS, fname), "wb") as f:
            f.write(get(um.group(1)))
        faces.append("@font-face{font-family:'%s';font-style:normal;font-weight:%s;"
                     "font-display:swap;src:url('fonts/%s') format('woff2');}" % (fam, w, fname))

print("\n".join(faces))
print(f"\n# {len(faces)} faces written to {FONTS}", file=sys.stderr)
