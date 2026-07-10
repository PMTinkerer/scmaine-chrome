"""scmaine-chrome — shared cross-app UI chrome (the topbar) for the SCMaine
Triage and Qualify (guest-comms) apps.

Both apps are deployed independently but must present one identical header. This
package is the single source of truth: a Jinja macro (`templates/scmaine_chrome/
topbar.html`) plus a self-contained stylesheet + fonts (`static/`). Each host app
wires the two directories in and passes its own tab data.

Host wiring (FastAPI + Jinja2 example):

    import scmaine_chrome
    from jinja2 import ChoiceLoader, FileSystemLoader
    env.loader = ChoiceLoader([env.loader, FileSystemLoader(scmaine_chrome.template_dir())])
    app.mount("/chrome-static", StaticFiles(directory=scmaine_chrome.static_dir()), name="chrome")

Template:

    {% from "scmaine_chrome/topbar.html" import topbar %}
    <link rel="stylesheet" href="/chrome-static/topbar.css">
    {{ topbar(brand_href="/", tabs=[...]) }}
"""
import os

__version__ = "0.1.0"

_HERE = os.path.dirname(os.path.abspath(__file__))


def template_dir() -> str:
    """Absolute path to add to a host app's Jinja loader search path.

    Returns:
        The directory holding ``scmaine_chrome/topbar.html`` (import it as
        ``{% from "scmaine_chrome/topbar.html" import topbar %}``).
    """
    return os.path.join(_HERE, "templates")


def static_dir() -> str:
    """Absolute path to mount as static assets.

    Returns:
        The directory holding ``topbar.css`` and ``fonts/`` — mount it and link
        ``<mount>/topbar.css``; the stylesheet's relative font URLs resolve
        against the same mount.
    """
    return os.path.join(_HERE, "static")
