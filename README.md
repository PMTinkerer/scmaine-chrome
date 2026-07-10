# scmaine-chrome

The shared cross-app UI **chrome** — the topbar/header — for the SCMaine
**Triage** and **Qualify** (guest-comms-intelligence) apps.

The two apps deploy independently but must read as one tool: identical header,
same fonts, same styling. This package is the single source of truth so the
header is edited **once** here and both apps pick it up (pin by commit SHA and
bump). It replaces the previous hand-maintained replica, which drifted.

## What's inside

- `scmaine_chrome/templates/scmaine_chrome/topbar.html` — a Jinja macro `topbar(...)`.
  The **markup + styling is shared**; each app passes its own **tab data** (which
  tab is active, where each links), so Triage shows its tabs active while Qualify
  shows Qualify active.
- `scmaine_chrome/static/topbar.css` — self-contained Zen topbar CSS + `@font-face`.
- `scmaine_chrome/static/fonts/` — self-hosted Fraunces / Figtree / IBM Plex Mono
  (latin subset, woff2). No CDN.

## Install

```bash
# Local dev (live edits reflected immediately):
pip install -e /Users/lucasknowles/scmaine-chrome

# CI / Railway / production (pin to a commit SHA):
pip install "scmaine-chrome @ git+https://github.com/PMTinkerer/scmaine-chrome.git@<sha>"
```

## Use (FastAPI + Jinja2)

```python
import scmaine_chrome
from jinja2 import ChoiceLoader, FileSystemLoader
from fastapi.staticfiles import StaticFiles

# add the package templates to the Jinja search path
templates.env.loader = ChoiceLoader([
    templates.env.loader,
    FileSystemLoader(scmaine_chrome.template_dir()),
])
# serve the package static assets
app.mount("/chrome-static", StaticFiles(directory=scmaine_chrome.static_dir()), name="chrome")
```

```jinja
{% from "scmaine_chrome/topbar.html" import topbar %}
<link rel="stylesheet" href="/chrome-static/topbar.css">
{{ topbar(
     brand_href=triage_app_url, brand_target="_blank",
     tabs=[
       {"label": "Qualify", "href": "/qualify", "active": True},
       {"label": "Stand up", "href": triage_app_url ~ "/standup/board", "target": "_blank", "badge": "New"},
       {"label": "Live", "href": triage_app_url ~ "/live", "target": "_blank", "badge": "New"},
       {"label": "Board", "href": triage_app_url ~ "/board", "target": "_blank"},
     ]) }}
```

## Editing the header

Change the macro and/or `topbar.css` here, commit, then bump the pinned SHA in
each consuming app's `requirements.txt`. Both apps update on their next deploy.
