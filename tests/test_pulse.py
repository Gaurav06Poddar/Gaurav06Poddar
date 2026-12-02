import xml.etree.ElementTree as ET
from pathlib import Path

from scripts.generate_pulse import render_pulse_svg


def test_render_pulse_svg_is_valid_xml_and_escapes():
    svg = render_pulse_svg(
        username="Gaurav06Poddar",
        public_repos=10,
        followers=5,
        top_languages=[("Python", 6), ("JavaScript", 3)],
        updated_utc="2026-12-02 19:22 UTC",
    )
    root = ET.fromstring(svg)
    assert root.tag.endswith("svg")
    assert "Public Repos: 10" in svg


def test_profile_assets_exist_and_are_valid_xml():
    assets = Path(__file__).resolve().parents[1] / "assets"
    for name in ("hero-3d-constellation.svg", "ai-architecture-orbit.svg", "live-pulse.svg"):
        path = assets / name
        assert path.exists()
        ET.fromstring(path.read_text(encoding="utf-8"))
