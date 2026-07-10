"""Render tests for the shared topbar macro + packaged assets."""
import os

from jinja2 import Environment, FileSystemLoader

import scmaine_chrome


def _render(**kwargs):
    env = Environment(loader=FileSystemLoader(scmaine_chrome.template_dir()), autoescape=True)
    macro = env.get_template("scmaine_chrome/topbar.html").module.topbar
    return str(macro(**kwargs))


def test_packaged_assets_exist():
    assert os.path.isfile(os.path.join(scmaine_chrome.template_dir(), "scmaine_chrome", "topbar.html"))
    assert os.path.isfile(os.path.join(scmaine_chrome.static_dir(), "topbar.css"))
    fonts = os.path.join(scmaine_chrome.static_dir(), "fonts")
    assert os.path.isdir(fonts)
    woff2 = [f for f in os.listdir(fonts) if f.endswith(".woff2")]
    assert len(woff2) >= 6, woff2  # Fraunces + Figtree + IBM Plex Mono weights


def test_brand_and_active_tab():
    html = _render(
        brand_href="https://triage.example",
        brand_target="_blank",
        tabs=[
            {"label": "Qualify", "href": "/qualify?date=2026-07-09", "active": True},
            {"label": "Stand up", "href": "https://triage.example/standup/board", "target": "_blank", "badge": "New"},
            {"label": "Board", "href": "https://triage.example/board", "target": "_blank"},
        ],
    )
    assert '<header class="topbar">' in html
    assert '<a href="https://triage.example" class="brand" target="_blank" rel="noopener">Triage</a>' in html
    assert 'class="topbar__link is-active" href="/qualify?date=2026-07-09"' in html
    assert 'href="https://triage.example/board" target="_blank" rel="noopener"' in html
    assert '<span class="topbar__new">New</span>' in html


def test_disabled_tab_renders_soon_pill():
    html = _render(
        brand_href="/",
        tabs=[{"label": "Stand up", "disabled": True, "badge": "Coming soon", "title": "coming soon"}],
    )
    assert 'class="topbar__link is-disabled"' in html
    assert '<span class="soon">Coming soon</span>' in html


def test_user_chip_and_logout():
    html = _render(
        brand_href="/",
        tabs=[],
        user={"display_name": "Sylvia"},
        csrf_token="tok123",
        logout_action="/logout",
    )
    assert '<span class="user-ava">S</span>Sylvia' in html
    assert 'action="/logout"' in html
    assert 'value="tok123"' in html


def test_feedback_button():
    html = _render(
        brand_href="/",
        tabs=[{"label": "Board", "href": "/board", "active": True}],
        feedback={"hx_get": "/feedback/form", "target": "#feedback-host", "swap": "innerHTML"},
    )
    assert 'class="fb-btn"' in html
    assert 'hx-get="/feedback/form"' in html
    assert 'hx-target="#feedback-host"' in html


def test_empty_tabs_render_brand_only():
    html = _render(brand_href="/", tabs=[])
    assert 'class="brand"' in html
    assert "<nav" not in html
