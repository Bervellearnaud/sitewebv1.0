#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Controles SEO/qualite sur le site genere.

    python3 scripts/check_site.py

Verifie : liens internes et fichiers references, unicite et longueur des
metadonnees, presence du mot-cle principal dans le titre et le H1, un seul H1,
canonical, donnees structurees, pages orphelines, sitemap et robots.txt.
"""

import re
import sys
import pathlib
import unicodedata
from html.parser import HTMLParser
from urllib.parse import urlparse

from content_seo import PRIMARY_KEYWORDS, USER_KEYWORDS, KEYWORD_TARGETS, PRIMARY_CITY

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOMAIN = re.search(r"Sitemap: (\S+)", (ROOT / "robots.txt").read_text(encoding="utf-8")).group(1)
BASE = DOMAIN.rsplit("/sitemap.xml", 1)[0]


def norm(value):
    """Minuscules, sans accents, espaces normalises (comparaison de mots-cles)."""
    decomposed = unicodedata.normalize("NFD", value.lower())
    stripped = "".join(c for c in decomposed if unicodedata.category(c) != "Mn")
    return " ".join(stripped.split())


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = ""
        self.description = ""
        self.canonical = ""
        self.robots = ""
        self.h1 = 0
        self.h1_text = ""
        self.links = []
        self.assets = []
        self.jsonld = 0
        self.in_title = False
        self.in_h1 = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self.in_title = True
        if tag == "h1":
            self.h1 += 1
            self.in_h1 = True
        if tag == "meta":
            if a.get("name", "").lower() == "description":
                self.description = a.get("content", "")
            if a.get("name", "").lower() == "robots":
                self.robots = a.get("content", "")
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical = a.get("href", "")
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])
        ref = a.get("href") or a.get("src")
        if tag in ("link", "script", "img") and ref:
            self.assets.append(ref)
        if tag == "script" and a.get("type") == "application/ld+json":
            self.jsonld += 1

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        if tag == "h1":
            self.in_h1 = False

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if self.in_h1:
            self.h1_text += data


def main():
    errors, warnings = [], []
    pages = (
        sorted(ROOT.glob("*.html"))
        + sorted((ROOT / "services").glob("*.html"))
        + sorted((ROOT / "ressources").glob("*.html"))
    )
    titles, descriptions, canonicals = {}, {}, {}
    incoming = set()
    all_titles, all_h1s = [], []

    for page in pages:
        rel = page.relative_to(ROOT).as_posix()
        parser = PageParser()
        parser.feed(page.read_text(encoding="utf-8"))

        if parser.h1 != 1:
            errors.append(f"{rel} : {parser.h1} balise(s) <h1> (1 attendue)")
        if not parser.title.strip():
            errors.append(f"{rel} : <title> manquant")
        elif len(parser.title) > 80:
            warnings.append(f"{rel} : titre de {len(parser.title)} caracteres (> 80)")
        elif len(parser.title) < 25:
            warnings.append(f"{rel} : titre tres court ({len(parser.title)} caracteres)")
        if not parser.description.strip():
            errors.append(f"{rel} : meta description manquante")
        elif len(parser.description) > 165:
            warnings.append(f"{rel} : description de {len(parser.description)} caracteres (> 165)")
        elif len(parser.description) < 90:
            warnings.append(f"{rel} : description courte ({len(parser.description)} caracteres)")
        if not parser.canonical.startswith(BASE):
            errors.append(f"{rel} : canonical absente ou incoherente avec {BASE}")
        if parser.jsonld == 0 and rel != "404.html":
            warnings.append(f"{rel} : aucune donnee structuree JSON-LD")
        if rel == "404.html" and "noindex" not in parser.robots:
            errors.append("404.html devrait etre en noindex")

        variants = PRIMARY_KEYWORDS.get(rel)
        if variants:
            variants = variants if isinstance(variants, list) else [variants]
            if not any(norm(v) in norm(parser.title) for v in variants):
                errors.append(f"{rel} : aucun des termes {variants} dans le <title>")
            if not any(norm(v) in norm(parser.h1_text) for v in variants):
                errors.append(f"{rel} : aucun des termes {variants} dans le <h1>")

        all_titles.append((rel, norm(parser.title)))
        all_h1s.append((rel, norm(parser.h1_text)))

        for key, value, store in (("title", parser.title, titles), ("description", parser.description, descriptions), ("canonical", parser.canonical, canonicals)):
            if value in store:
                errors.append(f"{rel} : {key} duplique avec {store[value]}")
            store[value] = rel

        for ref in parser.links + parser.assets:
            if ref.startswith(("http://", "https://", "mailto:", "tel:", "#", "data:")):
                continue
            clean = ref.split("#", 1)[0].split("?", 1)[0]
            if not clean:
                continue
            target = (page.parent / clean).resolve()
            if not target.exists():
                errors.append(f"{rel} : lien ou fichier introuvable -> {ref}")
            elif target.suffix in (".html", "") and target != page:
                try:
                    incoming.add(target.relative_to(ROOT).as_posix())
                except ValueError:
                    pass

    for page in pages:
        rel = page.relative_to(ROOT).as_posix()
        if rel in ("index.html", "404.html"):
            continue
        if rel not in incoming:
            errors.append(f"{rel} : page orpheline (aucun lien interne entrant)")

    # Chaque mot-cle fourni par le client doit etre porte par sa page cible,
    # dans le titre ET le titre principal, et present quelque part sur le site.
    for keyword, target in KEYWORD_TARGETS.items():
        key = norm(keyword)
        title_hits = [rel for rel, text in all_titles if key in text]
        h1_hits = [rel for rel, text in all_h1s if key in text]
        if target not in title_hits:
            errors.append(f"mot-cle client '{keyword}' : absent du <title> de {target}")
        if target not in h1_hits:
            errors.append(f"mot-cle client '{keyword}' : absent du <h1> de {target}")
        if not title_hits:
            errors.append(f"mot-cle client '{keyword}' : absent de tous les <title>")
        if not h1_hits:
            errors.append(f"mot-cle client '{keyword}' : absent de tous les <h1>")

    zones = (ROOT / "zones-intervention.html")
    if zones.exists() and norm(PRIMARY_CITY) not in norm(zones.read_text(encoding="utf-8")):
        errors.append(f"zones-intervention.html : ville prioritaire {PRIMARY_CITY} absente")

    # Gardes-fous pour l'hebergement mutualise (TPEcloud / LiteSpeed).
    api_htaccess = ROOT / "api" / ".htaccess"
    if not api_htaccess.exists():
        errors.append("api/.htaccess : fichier absent")
    elif re.search(r"^\s*Options\b", api_htaccess.read_text(encoding="utf-8"), re.M | re.I):
        errors.append("api/.htaccess : directive 'Options' interdite sur un mutualise LiteSpeed (erreur 500 sur /api/)")
    if not (ROOT / "api" / "index.html").exists():
        errors.append("api/index.html : absent (empeche le listage du repertoire sans directive Options)")

    sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    locs = re.findall(r"<loc>(.*?)</loc>", sitemap)
    for loc in locs:
        parsed = urlparse(loc)
        if not parsed.netloc or not parsed.path:
            errors.append(f"sitemap.xml : URL invalide {loc}")
            continue
        path = ROOT / parsed.path.lstrip("/")
        if parsed.path in ("/", ""):
            path = ROOT / "index.html"
        if not path.exists():
            errors.append(f"sitemap.xml : page absente pour {loc}")
    for page in pages:
        if page.name == "404.html":
            continue
        expected = f"{BASE}/" + ("" if page.name == "index.html" else page.relative_to(ROOT).as_posix())
        if expected not in locs:
            errors.append(f"sitemap.xml : {expected} absent")

    print(f"Pages analysees : {len(pages)} | URLs dans le sitemap : {len(locs)} | termes client verifies : {len(USER_KEYWORDS)}")
    print(f"Domaine de reference : {BASE}")
    for warning in warnings:
        print("  ⚠ " + warning)
    for error in errors:
        print("  ✗ " + error)
    if errors:
        print(f"\n{len(errors)} erreur(s) — corriger avant mise en ligne.")
        return 1
    print(f"\n✓ Aucune erreur bloquante ({len(warnings)} avertissement(s)).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
