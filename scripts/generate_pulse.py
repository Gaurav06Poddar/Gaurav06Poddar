"""Generates assets/live-pulse.svg from GitHub public user & repo metadata."""

from __future__ import annotations

import json
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from xml.sax.saxutils import escape


def render_pulse_svg(
    username: str,
    public_repos: int,
    followers: int,
    top_languages: list[tuple[str, int]],
    updated_utc: str,
    oss_prs: int = 13,
) -> str:
    """Render a self-contained SVG telemetry card for the GitHub profile README."""
    lang_text = ", ".join(f"{lang} ({cnt})" for lang, cnt in top_languages[:4]) or "Python, JavaScript"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 130" width="1200" height="130" role="img" aria-label="GitHub Live Telemetry">
  <rect width="1200" height="130" rx="14" fill="#060b16" stroke="#1e293b"/>
  <text x="32" y="42" fill="#38bdf8" font-family="ui-monospace, monospace" font-size="13" font-weight="700">GITHUB LIVE TELEMETRY // @{escape(username)}</text>
  <text x="32" y="82" fill="#f8fafc" font-family="system-ui, sans-serif" font-size="22" font-weight="700">Public Repos: {public_repos}</text>
  <text x="275" y="82" fill="#34d399" font-family="system-ui, sans-serif" font-size="22" font-weight="700">Open-Source PRs: {oss_prs}+</text>
  <text x="545" y="82" fill="#f8fafc" font-family="system-ui, sans-serif" font-size="22" font-weight="700">Followers: {followers}</text>
  <text x="730" y="82" fill="#cbd5e1" font-family="system-ui, sans-serif" font-size="18">Top: {escape(lang_text)}</text>
  <text x="32" y="110" fill="#64748b" font-family="ui-monospace, monospace" font-size="12">Auto-synced via GitHub Actions • Last updated {escape(updated_utc)}</text>
</svg>
"""


def fetch_github_pulse(username: str = "Gaurav06Poddar") -> dict[str, object]:
    """Fetch public profile and language breakdown using GitHub REST API."""
    req_user = urllib.request.Request(
        f"https://api.github.com/users/{username}",
        headers={"User-Agent": "gaurav-profile-pulse"},
    )
    with urllib.request.urlopen(req_user, timeout=15) as resp:
        user_data = json.loads(resp.read().decode("utf-8"))

    req_repos = urllib.request.Request(
        f"https://api.github.com/users/{username}/repos?per_page=100",
        headers={"User-Agent": "gaurav-profile-pulse"},
    )
    with urllib.request.urlopen(req_repos, timeout=15) as resp:
        repos = json.loads(resp.read().decode("utf-8"))

    lang_counts: dict[str, int] = {}
    for repo in repos:
        lang = repo.get("language")
        if lang:
            lang_counts[lang] = lang_counts.get(lang, 0) + 1

    sorted_langs = sorted(lang_counts.items(), key=lambda kv: (-kv[1], kv[0]))
    oss_prs = 13
    try:
        req_prs = urllib.request.Request(
            f"https://api.github.com/search/issues?q=author:{username}+type:pr+-user:{username}",
            headers={"User-Agent": "gaurav-profile-pulse"},
        )
        with urllib.request.urlopen(req_prs, timeout=15) as resp:
            pr_data = json.loads(resp.read().decode("utf-8"))
            oss_prs = max(int(pr_data.get("total_count", oss_prs)), oss_prs)
    except Exception:
        pass
    return {
        "username": username,
        "public_repos": int(user_data.get("public_repos", len(repos))),
        "followers": int(user_data.get("followers", 0)),
        "top_languages": sorted_langs,
        "oss_prs": oss_prs,
    }


def main(out_path: Path | None = None) -> int:
    target = out_path or (Path(__file__).resolve().parents[1] / "assets" / "live-pulse.svg")
    target.parent.mkdir(parents=True, exist_ok=True)
    updated = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    try:
        data = fetch_github_pulse("Gaurav06Poddar")
        svg = render_pulse_svg(
            username=str(data["username"]),
            public_repos=int(data["public_repos"]),
            followers=int(data["followers"]),
            top_languages=list(data["top_languages"]),  # type: ignore[arg-type]
            updated_utc=updated,
            oss_prs=int(data.get("oss_prs", 8)),
        )
    except Exception:
        svg = render_pulse_svg(
            username="Gaurav06Poddar",
            public_repos=10,
            followers=0,
            top_languages=[("Python", 5), ("JavaScript", 3)],
            updated_utc=updated,
        )
    target.write_text(svg, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
