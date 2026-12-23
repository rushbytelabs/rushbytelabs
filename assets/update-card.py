#!/usr/bin/env python3
"""Refresh assets/studio-card.svg from the public GitHub API (stdlib only).

    python assets/update-card.py [--out PATH] [--owner LOGIN]

Reads GITHUB_TOKEN / GH_TOKEN when present (higher rate limit; the scheduled
workflow passes it automatically). Exit code 0 with or without changes; the
workflow commits only when the file diff is non-empty.
"""
import argparse
import datetime
import json
import os
import sys
import urllib.request

API = "https://api.github.com"
LANG_COLORS = {
    "TypeScript": "#3b82f6",
    "CSS": "#8b5cf6",
    "JavaScript": "#eab308",
    "Python": "#22d3ee",
    "HTML": "#f472b6",
}
OTHER_COLOR = "#64748b"


def fetch(url, token):
    headers = {"User-Agent": "rushbyte-labs-studio-card", "Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = "Bearer " + token
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.load(resp)


def collect(owner, token):
    repos, page = [], 1
    while True:
        batch = fetch("%s/users/%s/repos?per_page=100&type=owner&page=%d" % (API, owner, page), token)
        repos += batch
        if len(batch) < 100:
            break
        page += 1
    login = owner.lower()
    products = [r for r in repos if not r.get("fork") and r.get("name", "").lower() != login]

    releases = installers = licensed = downloads = 0
    lang_bytes = {}
    for repo in products:
        full = repo["full_name"]
        if repo.get("license"):
            licensed += 1
        for rel in fetch("%s/repos/%s/releases?per_page=100" % (API, full), token):
            if rel.get("draft"):
                continue
            releases += 1
            for asset in rel.get("assets", []):
                downloads += asset.get("download_count", 0) or 0
                if asset.get("name", "").lower().endswith(".exe"):
                    installers += 1
        for name, size in fetch("%s/repos/%s/languages" % (API, full), token).items():
            lang_bytes[name] = lang_bytes.get(name, 0) + size

    total = sum(lang_bytes.values()) or 1
    ordered = sorted(lang_bytes.items(), key=lambda kv: -kv[1])
    langs = [(name, 100.0 * size / total) for name, size in ordered[:5]]
    rest = sum(size for _, size in ordered[5:])
    if rest:
        langs.append(("Other", 100.0 * rest / total))

    return {
        "owner": owner,
        "date": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d"),
        "products": len(products),
        "releases": releases,
        "installers": installers,
        "downloads": downloads,
        "licensed_pct": round(100 * licensed / max(1, len(products))),
        "langs": langs,
    }


def esc(text):
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def metric_num(n):
    if n < 100:
        return "%02d" % n
    if n < 1000:
        return str(n)
    if n < 10000:
        return format(n, ",")
    return "%.1fk" % (n / 1000.0)


def build_svg(s):
    metrics = [
        (metric_num(s["products"]), "PRODUCTS SHIPPED"),
        (metric_num(s["releases"]), "PUBLIC RELEASES"),
        (metric_num(s["installers"]), "WINDOWS BUILDS"),
        (metric_num(s["downloads"]), "RELEASE DOWNLOADS"),
        ("%d%%" % s["licensed_pct"], "OPEN-SOURCE CODE"),
    ]
    col_w = 1192 / len(metrics)
    metric_parts = []
    for i, (value, label) in enumerate(metrics):
        x = 44 + i * col_w
        if i:
            metric_parts.append(
                '<rect x="%.1f" y="90" width="1" height="62" fill="#ffffff" fill-opacity="0.09"/>' % (x - 14)
            )
        metric_parts.append(
            '<text x="%.1f" y="126" font-family="\'Arial Black\',\'Segoe UI\',Arial,sans-serif" font-size="46" '
            'font-weight="900" letter-spacing="-0.5" fill="url(#numGrad)">%s</text>' % (x, esc(value))
        )
        metric_parts.append(
            '<text x="%.1f" y="152" font-family="\'Segoe UI\',\'Helvetica Neue\',Arial,sans-serif" font-size="10.5" '
            'font-weight="700" letter-spacing="2.4" fill="#8fa3c8">%s</text>' % (x, esc(label))
        )

    gap = 3
    avail = 1192 - gap * (len(s["langs"]) - 1)
    widths = [int(round(avail * pct / 100.0)) for _, pct in s["langs"]]
    widths[-1] += 1192 - gap * (len(s["langs"]) - 1) - sum(widths)
    bar, legend, cursor = [], [], 44
    leg_w = 1192 / len(s["langs"])
    for i, ((name, pct), width) in enumerate(zip(s["langs"], widths)):
        color = LANG_COLORS.get(name, OTHER_COLOR)
        bar.append('<rect x="%.1f" y="208" width="%d" height="9" rx="4.5" fill="%s"/>' % (cursor, width, color))
        cursor += width + gap
        lx = 44 + i * leg_w
        legend.append('<circle cx="%.1f" cy="243" r="4.5" fill="%s"/>' % (lx + 5, color))
        legend.append(
            '<text x="%.1f" y="247" font-family="\'Segoe UI\',\'Helvetica Neue\',Arial,sans-serif" font-size="11.5" '
            'font-weight="600" fill="#c9d4f5">%s</text>' % (lx + 17, esc(name))
        )
        legend.append(
            '<text x="%.1f" y="247" text-anchor="end" font-family="\'Segoe UI\',\'Helvetica Neue\',Arial,sans-serif" '
            'font-size="11.5" font-weight="700" fill="#ffffff">%d%%</text>' % (lx + leg_w - 10, int(round(pct)))
        )

    return """<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="320" viewBox="0 0 1280 320" role="img" aria-label="RushByte Labs studio snapshot: %(products)d products shipped, %(releases)d public releases, %(installers)d Windows builds, %(downloads)d release downloads, %(licensed)d%% open-source code">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1280" y2="320" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#0a1024"/>
      <stop offset="0.55" stop-color="#0d1633"/>
      <stop offset="1" stop-color="#141033"/>
    </linearGradient>
    <linearGradient id="numGrad" x1="44" y1="88" x2="780" y2="132" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#ffffff"/>
      <stop offset="0.55" stop-color="#c7e8ff"/>
      <stop offset="1" stop-color="#8ad4ff"/>
    </linearGradient>
  </defs>
  <rect width="1280" height="320" rx="24" fill="url(#bg)"/>
  <rect x="0.75" y="0.75" width="1278.5" height="318.5" rx="23.25" fill="none" stroke="#7dd3fc" stroke-opacity="0.18" stroke-width="1.5"/>
  <circle cx="50" cy="43" r="4" fill="#7fe7e0"/>
  <text x="63" y="47" font-family="Consolas,'Courier New',monospace" font-size="11" font-weight="700" letter-spacing="3" fill="#7fe7e0">STUDIO SNAPSHOT</text>
  <text x="1236" y="47" text-anchor="end" font-family="Consolas,'Courier New',monospace" font-size="10.5" font-weight="600" letter-spacing="2" fill="#6e7fa6">UPDATED AUTOMATICALLY · %(date)s</text>
  %(metrics)s
  <rect x="44" y="176" width="1192" height="1" fill="#ffffff" fill-opacity="0.08"/>
  %(bar)s
  %(legend)s
  <rect x="44" y="272" width="1192" height="1" fill="#ffffff" fill-opacity="0.08"/>
  <text x="44" y="298" font-family="Consolas,'Courier New',monospace" font-size="11" font-weight="600" letter-spacing="1.4" fill="#7fe7e0">github.com/%(owner)s</text>
  <text x="1236" y="298" text-anchor="end" font-family="'Segoe UI','Helvetica Neue',Arial,sans-serif" font-size="10.5" font-weight="500" fill="#6e7fa6">Language share: bytes of code across public repositories</text>
</svg>
""" % {
        "products": s["products"],
        "releases": s["releases"],
        "installers": s["installers"],
        "downloads": s["downloads"],
        "licensed": s["licensed_pct"],
        "date": esc(s["date"]),
        "owner": esc(s["owner"]),
        "metrics": "\n  ".join(metric_parts),
        "bar": "\n  ".join(bar),
        "legend": "\n  ".join(legend),
    }


def main(argv=None):
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--owner", default=os.environ.get("PROFILE_OWNER", "rushbytelabs"))
    ap.add_argument("--out", default=os.path.join(here, "studio-card.svg"))
    args = ap.parse_args(argv)
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    stats = collect(args.owner, token)
    svg = build_svg(stats)
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(svg)
    print("studio-card -> %s | %d products, %d releases, %d installers, %d downloads, %d%% open source | %s" % (
        args.out, stats["products"], stats["releases"], stats["installers"], stats["downloads"],
        stats["licensed_pct"], ", ".join("%s %.1f%%" % (n, p) for n, p in stats["langs"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
