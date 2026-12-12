#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Genere le site statique TECHZEN (HTML pur + CSS + JS, aucune dependance).

Usage :
    python3 scripts/build.py
    python3 scripts/build.py --domain https://www.mon-domaine.ci

Le domaine par defaut est une VALEUR PROVISOIRE definie dans site_data.py.
Regenerez toujours le site avec votre vrai domaine avant la mise en ligne :
les balises canonical, Open Graph, le sitemap et robots.txt en dependent.
"""

import argparse
import json
import pathlib

import templates
from site_data import CONFIG, SERVICES
import pages

ROOT = pathlib.Path(__file__).resolve().parent.parent
templates.SERVICES_FOOTER = SERVICES

FAVICON_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <rect width="64" height="64" rx="14" fill="#0b1220"/>
  <path d="M32 7 54 19.5v25L32 57 10 44.5v-25L32 7Z" fill="none" stroke="#f4761b" stroke-width="3.5"/>
  <path d="M20 24h24M32 24v19" stroke="#ffffff" stroke-width="5" stroke-linecap="round"/>
</svg>
"""


def write(relative, content):
    target = ROOT / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    return relative


def all_specs():
    return (
        [pages.home(), pages.services_hub(), pages.about(), pages.contact(), pages.legal()]
        + [pages.service_detail(service) for service in SERVICES]
        + [pages.not_found()]
    )


def priority(path):
    if not path:
        return "1.0"
    if path == "services.html":
        return "0.9"
    if path.startswith("services/"):
        return "0.8"
    if path in ("a-propos.html", "contact.html"):
        return "0.6"
    return "0.4"


def build(domain):
    CONFIG["site_url"] = domain.rstrip("/")
    specs = all_specs()

    for spec in specs:
        html = templates.page(
            spec["root"],
            spec["path"],
            spec["title"],
            spec["description"],
            spec["body"],
            active=spec["active"],
            jsonld=spec["jsonld"],
            noindex=spec.get("noindex", False),
            body_class=spec.get("body_class", ""),
        )
        write(spec["file"], html)

    public = [s["path"] for s in specs if not s.get("noindex")]
    sitemap_lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for path in public:
        sitemap_lines += [
            "  <url>",
            f"    <loc>{templates.absolute(path)}</loc>",
            f"    <lastmod>{CONFIG['lastmod']}</lastmod>",
            "    <changefreq>monthly</changefreq>",
            f"    <priority>{priority(path)}</priority>",
            "  </url>",
        ]
    sitemap_lines.append("</urlset>")
    write("sitemap.xml", "\n".join(sitemap_lines) + "\n")

    write(
        "robots.txt",
        "# TECHZEN — autorise l'exploration de toutes les pages publiques\n"
        "User-agent: *\n"
        "Allow: /\n"
        "Disallow: /scripts/\n"
        "Disallow: /deploy/\n"
        "Disallow: /api/\n"
        "\n"
        f"Sitemap: {templates.absolute('sitemap.xml')}\n",
    )

    manifest = {
        "name": "TECHZEN — Agence digitale à Abidjan",
        "short_name": "TECHZEN",
        "description": CONFIG["mission"],
        "lang": "fr",
        "start_url": "/",
        "scope": "/",
        "display": "standalone",
        "background_color": "#0b1220",
        "theme_color": "#0b1220",
        "icons": [
            {"src": "/assets/img/favicon-192.png", "sizes": "192x192", "type": "image/png"},
            {"src": "/assets/img/favicon-512.png", "sizes": "512x512", "type": "image/png"},
        ],
    }
    write("site.webmanifest", json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    write("assets/img/favicon.svg", FAVICON_SVG)

    print(f"✓ {len(specs)} pages HTML generees")
    print(f"✓ sitemap.xml : {len(public)} URLS publiques")
    print(f"✓ robots.txt, site.webmanifest, favicon.svg")
    print(f"✓ domaine utilise : {CONFIG['site_url']}")
    if CONFIG["site_url"] == "https://www.techzen.ci":
        print("  ⚠️  techzen.ci est confirme ; validez le choix www / sans www avec --domain")


def main():
    parser = argparse.ArgumentParser(description="Genere le site statique TECHZEN")
    parser.add_argument("--domain", default=CONFIG["site_url"], help="URL de base du site (sans slash final)")
    args = parser.parse_args()
    build(args.domain)


if __name__ == "__main__":
    main()
