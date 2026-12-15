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
from content_seo import (KEYWORD_PLAN, PRIMARY_KEYWORDS, USER_KEYWORDS,
                            KEYWORD_TARGETS, PRIMARY_CITY, TARGET_SCOPE, CITY_GROUPS, ARTICLES)
import pages
import pages_seo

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
        [pages.home(), pages.services_hub(), pages.about(), pages.contact(), pages.legal(),
         pages_seo.resources_hub(), pages_seo.zones_page(), pages_seo.faq_page()]
        + [pages.service_detail(service) for service in SERVICES]
        + [pages_seo.article_page(article) for article in pages_seo.ARTICLES]
        + [pages.not_found()]
    )


def priority(path):
    if not path:
        return "1.0"
    if path == "services.html":
        return "0.9"
    if path.startswith("services/"):
        return "0.8"
    if path == "ressources.html" or path.startswith("ressources/"):
        return "0.7"
    if path in ("zones-intervention.html", "faq.html"):
        return "0.6"
    if path in ("a-propos.html", "contact.html"):
        return "0.6"
    return "0.4"


def keyword_report():
    """Genere le plan de mots-cles a partir de content_seo.py."""
    lines = [
        "# TECHZEN — plan de mots-clés et suivi des positions",
        "",
        "> Document généré automatiquement par `python3 scripts/build.py`.",
        "> Source unique : `scripts/content_seo.py` (`USER_KEYWORDS`, `KEYWORD_TARGETS`, `KEYWORD_PLAN`, `PRIMARY_KEYWORDS`, `CITY_GROUPS`).",
        "",
        "## 1. Ce qu'il faut savoir avant de parler de « premiers sur Google »",
        "",
        "**Aucune position ne peut être garantie.** Google rappelle qu'il n'existe pas de méthode pour classer un site premier, que les résultats dépendent de la requête, du lieu et de l'appareil, et qu'il faut généralement plusieurs semaines pour mesurer l'effet d'une modification. Ce document ne fixe donc pas de promesse de classement : il associe à chaque requête une page dédiée, un contenu utile et un suivi mesurable.",
        "",
        "Sources officielles : [SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide), [Influencing title links](https://developers.google.com/search/docs/appearance/title-link), [Search Essentials](https://developers.google.com/search/docs/essentials), [Creating helpful, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content), [Link best practices](https://developers.google.com/search/docs/crawling-indexing/links-crawlable).",
        "",
        f"## 2. Vos {len(USER_KEYWORDS)} mots-clés : un terme = une page",
        "",
        "Ces termes ont été fournis par le client. Chacun figure **dans le `<title>` et le `<h1>`** de sa page cible ; `check_site.py` le vérifie à chaque génération.",
        "",
        "| Terme demandé | Page cible |",
        "| --- | --- |",
    ]
    for kw in USER_KEYWORDS:
        lines.append(f"| `{kw}` | `{KEYWORD_TARGETS[kw]}` |")
    lines += [
        "",
        f"## 3. Villes cibles : {TARGET_SCOPE}",
        "",
        f"Ville prioritaire : **{PRIMARY_CITY}**. Les autres villes sont couvertes, sans créer de page par ville (pratique de « doorway pages » / contenu mince). Une seule page forte, `zones-intervention.html`, regroupe les secteurs avec un contenu distinct et une liste de villes couvertes.",
        "",
        "| Secteur | Villes couvertes |",
        "| --- | --- |",
    ]
    for group in CITY_GROUPS:
        lines.append(f"| {group['zone']} | {', '.join(group['cities'])} |")
    lines += [
        "",
        "Les prestations **site internet, application, data, base de données, boutique en ligne et référencement** sont réalisables à distance dans n'importe quelle ville. Les prestations **réseaux, caméra / vidéo surveillance, logiciel et serveur** donnent lieu à un déplacement planifié, étudié au cas par cas.",
        "",
        "## 4. Cartographie complète des requêtes suivies",
        "",
        "| Mot-clé ciblé | Page | Intention | Priorité |",
        "| --- | --- | --- | --- |",
    ]
    for row in KEYWORD_PLAN:
        lines.append(f"| {row['keyword']} | `{row['page']}` | {row['intent']} | {row['priority']} |")
    lines += [
        "",
        "Règles appliquées : une requête principale par page, présence du mot-clé dans le `<title>` et le `<h1>`, titre unique et concis, description unique, une seule page par intention (pas de cannibalisation), maillage interne avec des ancres descriptives.",
        "",
        "## 5. Ce qui a été ajouté au site pour ces requêtes",
        "",
        "- 8 pages de prestation, titres et H1 alignés sur vos termes exacts (`site internet`, `application`, `reseaux`, `data`, `boutique en ligne`, `caméra`, `vidéo surveillance`, `logiciel`, `serveur`, `référencement`).",
        f"- `ressources/` : {len(ARTICLES)} guides de fond, dont **`base-de-donnees-entreprise-abidjan.html`** créé spécialement pour le terme « base de données ».",
        "- `services.html` : section « Vos mots-clés » reliant chaque terme à sa page (maillage interne avec ancres descriptives).",
        "- `zones-intervention.html` : **une seule page locale solide** avec un contenu distinct par secteur, plutôt qu'une série de pages quasi identiques (contenu mince).",
        "- `faq.html` : questions regroupées par thème avec données structurées `FAQPage`.",
        "- `contact.html`, `a-propos.html`, `services.html` : titres recentrés sur les requêtes visées.",
        "- Données structurées : `ProfessionalService` avec `hasOfferCatalog`, `BlogPosting` pour les guides, `FAQPage`, `BreadcrumbList`.",
        "- Maillage interne : accueil → guides, guides → prestations, prestations → guides liés, pied de page → ressources / zones / FAQ.",
        "",
        "## 6. Contrôle automatique",
        "",
        "```bash",
        "python3 scripts/check_site.py",
        "```",
        "",
        f"Le script vérifie pour chaque page : terme cible présent dans le titre **et** le `<h1>`, longueur du titre et de la description, unicité des métadonnées, un seul `<h1>`, canonical, données structurées, liens internes valides, absence de page orpheline, cohérence avec `sitemap.xml`. Il vérifie en plus que les {len(USER_KEYWORDS)} termes fournis sont portés par leur page cible et que la ville prioritaire figure sur la page zones.",
        "",
        "## 7. Suivi mensuel dans Google Search Console",
        "",
        "| Mois | Requêtes avec impressions | Clics | CTR moyen | Position moyenne | Pages indexées | Demandes de devis |",
        "| --- | --- | --- | --- | --- | --- | --- |",
        "| M1 | | | | | | |",
        "| M2 | | | | | | |",
        "| M3 | | | | | | |",
        "",
        "Méthode : rapport **Performances → Recherche**, filtre pays = Côte d'Ivoire et appareil = mobile ; exporter le CSV chaque mois. Une page avec beaucoup d'impressions mais peu de clics doit voir son `<title>` et sa description retravaillés. Une requête en position 8–15 mérite un contenu complémentaire et des liens internes supplémentaires.",
        "",
        "## 8. Prochaines actions recommandées",
        "",
        "1. Domaine canonique confirme : `https://www.techzen.ci` (hebergement TPEcloud). Creer la propriete de domaine Search Console et verifier les redirections `http` -> `https` et `techzen.ci` -> `www.techzen.ci`.",
        "2. Créer la propriété de domaine dans Google Search Console et soumettre `sitemap.xml`.",
        "3. Optimiser la fiche **Google Business Profile** (catégorie, photos réelles, avis, zone de service).",
        "4. Publier un nouveau guide par mois sur une question client réelle, et ajouter des études de cas avec résultats vérifiables.",
        "5. Obtenir des liens locaux légitimes (institutions, partenaires, presse économique ivoirienne).",
        "6. Ne jamais acheter de liens, bourrer les titres de mots-clés ou publier des pages dupliquées par ville.",
        "",
        "## 9. À adapter avec vous",
        "",
        f"Liste de mots-clés **validée par le client** : {', '.join('`' + kw + '`' for kw in USER_KEYWORDS)}. Cible géographique : {TARGET_SCOPE}.",
        "",
        "Pour aller plus loin, il manque encore : le domaine définitif (`www` / sans `www`), les vraies coordonnées, des photos réelles, 2–3 études de cas avec chiffres vérifiables, et une fiche Google Business Profile optimisée. Si un terme ou une ville doit passer en priorité, dites-le : je réorganise les titres, le maillage interne et les pages sans recréer de doublons.",
        "",
    ]
    return "\n".join(lines)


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
            published=spec.get("published"),
            og_type=spec.get("og_type", "website"),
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
    write("SEO-MOTS-CLES.md", keyword_report())

    print(f"✓ {len(specs)} pages HTML generees")
    print(f"✓ sitemap.xml : {len(public)} URLS publiques")
    print(f"✓ robots.txt, site.webmanifest, favicon.svg")
    print(f"✓ domaine utilise : {CONFIG['site_url']}")
    if CONFIG["site_url"] != "https://www.techzen.ci":
        print("  ⚠️  domaine different du canonique confirme (https://www.techzen.ci) : verifier les redirections")


def main():
    parser = argparse.ArgumentParser(description="Genere le site statique TECHZEN")
    parser.add_argument("--domain", default=CONFIG["site_url"], help="URL de base du site (sans slash final)")
    args = parser.parse_args()
    build(args.domain)


if __name__ == "__main__":
    main()
