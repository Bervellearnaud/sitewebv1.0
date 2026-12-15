# -*- coding: utf-8 -*-
"""Composants HTML partages (en-tete, pied de page, metadonnees, icones)."""

import json
from html import escape as e

from site_data import CONFIG, CATEGORIES

ICONS = {
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9S14.5 18.4 12 21c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3Z"/>',
    "code": '<path d="m8 8-4 4 4 4m8-8 4 4-4 4M14 4l-4 16"/>',
    "cart": '<circle cx="9" cy="20" r="1.4"/><circle cx="18" cy="20" r="1.4"/><path d="M3 4h2l2.2 10.4a2 2 0 0 0 2 1.6h7.7a2 2 0 0 0 2-1.6L21 8H6"/>',
    "network": '<rect x="9" y="2.5" width="6" height="5" rx="1"/><rect x="2" y="16.5" width="6" height="5" rx="1"/><rect x="16" y="16.5" width="6" height="5" rx="1"/><path d="M12 7.5v5M5 16.5v-4h14v4"/>',
    "camera": '<rect x="2.5" y="6" width="14" height="12" rx="2"/><circle cx="9.5" cy="12" r="3"/><path d="m16.5 10 5-2.5v9L16.5 14"/>',
    "server": '<rect x="3" y="3" width="18" height="7" rx="1.5"/><rect x="3" y="14" width="18" height="7" rx="1.5"/><path d="M7 6.5h.01M7 17.5h.01M11 6.5h6M11 17.5h6"/>',
    "trend": '<path d="M3 17 9 11l4 4 8-8"/><path d="M15 7h6v6"/><path d="M3 21h18"/>',
    "chart": '<path d="M4 20V4M4 20h16"/><rect x="7" y="12" width="3" height="5" rx="1"/><rect x="12" y="8" width="3" height="9" rx="1"/><rect x="17" y="5" width="3" height="12" rx="1"/>',
    "pin": '<path d="M20 10c0 5-8 11-8 11S4 15 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.6"/>',
    "layers": '<path d="m12 3 9 5-9 5-9-5 9-5Z"/><path d="m3 12 9 5 9-5M3 16l9 5 9-5"/>',
    "check": '<path d="m4.5 12.5 5 5 10-11"/>',
    "shield": '<path d="M12 2.5 20 6v5.5c0 5-3.4 8.6-8 10-4.6-1.4-8-5-8-10V6l8-3.5Z"/><path d="m8.5 12 2.3 2.3 4.7-5"/>',
    "arrow": '<path d="M4 12h15m-6-6 6 6-6 6"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "close": '<path d="m6 6 12 12M18 6 6 18"/>',
    "chevron": '<path d="m6 9 6 6 6-6"/>',
    "mail": '<rect x="2.5" y="5" width="19" height="14" rx="2"/><path d="m3.5 6.5 8.5 6 8.5-6"/>',
    "phone": '<path d="M6.5 3h3l1.5 4-2 1.5a12 12 0 0 0 6.5 6.5l1.5-2 4 1.5v3a2 2 0 0 1-2.2 2A16.5 16.5 0 0 1 4.5 5.2 2 2 0 0 1 6.5 3Z"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
    "users": '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c.6-3.2 3-5 6-5s5.4 1.8 6 5"/><path d="M16 5.2a3 3 0 0 1 0 5.6M17.5 15c2.1.5 3.3 2.2 3.5 4.4"/>',
    "spark": '<path d="m12 2 1.9 6.1L20 10l-6.1 1.9L12 18l-1.9-6.1L4 10l6.1-1.9L12 2Z"/><path d="m19 16 .8 2.2L22 19l-2.2.8L19 22l-.8-2.2L16 19l2.2-.8L19 16Z"/>',
    "eye": '<path d="M2.5 12S6 6 12 6s9.5 6 9.5 6-3.5 6-9.5 6-9.5-6-9.5-6Z"/><circle cx="12" cy="12" r="2.8"/>',
    "lock": '<rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
    "doc": '<path d="M6 2.5h8l4 4V21H6a2 2 0 0 1-2-2V4.5a2 2 0 0 1 2-2Z"/><path d="M14 2.5v4h4M8 12h8M8 16h8"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "search": '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5"/>',
}


def icon(name, extra=""):
    """Icone SVG inline, decorative par defaut."""
    return (
        f'<svg class="icon {extra}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        f'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" '
        f'focusable="false">{ICONS.get(name, ICONS["check"])}</svg>'
    )


def asset(path, root=""):
    return f"{root}assets/{path}"


def absolute(path=""):
    base = CONFIG["site_url"].rstrip("/")
    return f"{base}/{path}" if path else f"{base}/"


def jsonld_script(data):
    payload = json.dumps(data, ensure_ascii=False, indent=2).replace("<", "\\u003c")
    return f'<script type="application/ld+json">\n{payload}\n</script>'


def head(root, path, title, description, jsonld=None, noindex=False, og_type="website", published=None):
    """Balises <head> completes : SEO, partage social, donnees structurees."""
    canonical = absolute(path)
    robots = "noindex,follow" if noindex else "index,follow,max-image-preview:large"
    ld = "\n".join(jsonld_script(item) for item in (jsonld or []))
    article_meta = ""
    if published:
        article_meta = (
            f'<meta property="article:published_time" content="{e(published)}">\n'
            f'<meta property="article:modified_time" content="{e(published)}">\n'
        )
    return f"""<!doctype html>
<html lang="{CONFIG['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<meta name="robots" content="{robots}">
<meta name="author" content="{e(CONFIG['brand'])}">
<link rel="canonical" href="{e(canonical)}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{e(CONFIG['brand'])}">
<meta property="og:locale" content="{CONFIG['locale']}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{e(canonical)}">
<meta property="og:image" content="{absolute('assets/img/og-image.png')}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(description)}">
<meta name="twitter:image" content="{absolute('assets/img/og-image.png')}">
{article_meta}<meta name="theme-color" content="#0b1220">
<link rel="icon" href="{asset('img/favicon.svg', root)}" type="image/svg+xml">
<link rel="apple-touch-icon" href="{asset('img/apple-touch-icon.png', root)}">
<link rel="manifest" href="{root}site.webmanifest">
<link rel="stylesheet" href="{asset('css/styles.css', root)}">
<script defer src="{asset('js/main.js', root)}"></script>
{ld}
<!-- A REMPLACER avant mise en ligne : domaine, e-mail, telephone, raison sociale. Voir README.md. -->
</head>
"""


def brand(root):
    return f"""<a class="brand" href="{root}index.html" aria-label="TECHZEN — accueil">
  <span class="brand__mark" aria-hidden="true">
    <svg viewBox="0 0 40 40" fill="none"><path d="M20 2.5 35 11v18L20 37.5 5 29V11L20 2.5Z" stroke="currentColor" stroke-width="2"/><path d="M12 15h16M20 15v12" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></svg>
  </span>
  <span class="brand__name">TECH<span>ZEN</span></span>
</a>"""


def services_dropdown(root):
    """Menu deroulant des 8 prestations, regroupees par categorie."""
    groups = []
    for category in CATEGORIES:
        links = "".join(
            f'<li><a href="{root}services/{s["slug"]}.html">{icon(s["icon"])}<span>{e(s["short"])}</span></a></li>'
            for s in SERVICES_FOOTER if s["category"] == category["id"]
        )
        groups.append(
            f'<li class="nav__dropdown__group"><p class="nav__dropdown__label">{e(category["label"])}</p><ul>{links}</ul></li>'
        )
    return (
        '<ul class="nav__dropdown" id="services-menu" data-dropdown-menu hidden>\n'
        + "".join(groups)
        + f'<li class="nav__dropdown__all"><a href="{root}services.html">Voir tous les services {icon("arrow")}</a></li>\n'
        + "</ul>"
    )


def topbar():
    """Bandeau de contact : adresse e-mail visible et cliquable sur chaque page."""
    return f"""<div class="topbar">
  <div class="container topbar__inner">
    <span class="topbar__place">{icon('pin')} {e(CONFIG['address'])}</span>
    <a class="topbar__mail" href="mailto:{CONFIG['email']}">{icon('mail')} {e(CONFIG['email'])}</a>
  </div>
</div>"""


def header(root, active=""):
    links = [
        ("Accueil", f"{root}index.html", "home"),
        ("Services", f"{root}services.html", "services"),
        ("Ressources", f"{root}ressources.html", "resources"),
        ("À propos", f"{root}a-propos.html", "about"),
        ("Contact", f"{root}contact.html", "contact"),
    ]
    items = []
    for label, href, key in links:
        css = " is-active" if active == key else ""
        aria = ' aria-current="page"' if active == key else ""
        if key == "services":
            items.append(
                '<li class="nav__item nav__item--dropdown" data-nav-dropdown>\n'
                '  <div class="nav__group">'
                f'<a class="nav__link{css}" href="{href}"{aria}>{label}</a>'
                '<button class="nav__dropdown-toggle" type="button" data-dropdown-toggle'
                ' aria-controls="services-menu" aria-expanded="false" aria-label="Afficher la liste des services">'
                f'{icon("chevron")}</button>\n'
                '  </div>\n'
                f'  {services_dropdown(root)}\n'
                '</li>'
            )
        else:
            items.append(f'<li class="nav__item"><a class="nav__link{css}" href="{href}"{aria}>{label}</a></li>')
    return f"""<a class="skip-link" href="#contenu">Aller au contenu</a>
{topbar()}
<header class="site-header" id="site-header">
  <div class="container site-header__inner">
    {brand(root)}
    <nav class="nav" id="primary-nav" aria-label="Navigation principale">
      <ul class="nav__list">{''.join(items)}</ul>
      <a class="btn btn--primary btn--sm nav__cta" href="{root}contact.html#devis">Demander un devis {icon('arrow')}</a>
    </nav>
    <button class="nav-toggle" type="button" aria-controls="primary-nav" aria-expanded="false" aria-label="Ouvrir le menu">
      <span class="nav-toggle__open">{icon('menu')}</span>
      <span class="nav-toggle__close">{icon('close')}</span>
    </button>
  </div>
</header>"""


def footer(root):
    service_links = "".join(
        f'<li><a href="{root}services/{s["slug"]}.html">{e(s["short"])}</a></li>'
        for s in SERVICES_FOOTER
    )
    return f"""<footer class="site-footer">
  <div class="container">
    <div class="footer__grid">
      <div class="footer__about">
        {brand(root)}
        <p class="footer__baseline">{e(CONFIG['baseline'])}.</p>
        <p class="footer__mission">Notre objectif : {e(CONFIG['mission'])}.</p>
        <p class="footer__place">{icon('pin')} {e(CONFIG['address'])}</p>
      </div>
      <div class="footer__col">
        <h2 class="footer__title">Nos expertises</h2>
        <ul class="footer__list">{service_links}</ul>
      </div>
      <div class="footer__col">
        <h2 class="footer__title">Navigation</h2>
        <ul class="footer__list">
          <li><a href="{root}index.html">Accueil</a></li>
          <li><a href="{root}services.html">Tous les services</a></li>
          <li><a href="{root}ressources.html">Ressources &amp; guides</a></li>
          <li><a href="{root}zones-intervention.html">Zones d'intervention</a></li>
          <li><a href="{root}faq.html">Questions fréquentes</a></li>
          <li><a href="{root}a-propos.html">À propos</a></li>
          <li><a href="{root}contact.html">Contact &amp; devis</a></li>
          <li><a href="{root}mentions-legales.html">Mentions légales</a></li>
        </ul>
      </div>
      <!-- A REMPLACER : coordonnees reelles avant publication -->
      <div class="footer__col footer__contact">
        <h2 class="footer__title">Nous joindre</h2>
        <ul class="footer__list">
          <li><a href="mailto:{CONFIG['email']}">{icon('mail')} {e(CONFIG['email'])}</a></li>
          <li><a href="{CONFIG['phone_href']}">{icon('phone')} {e(CONFIG['phone'])}</a></li>
          <li>{icon('clock')} Sur rendez-vous, du lundi au vendredi</li>
        </ul>
        <a class="footer__whatsapp" href="{root}contact.html#devis">Décrivez-nous votre projet {icon('arrow')}</a>
      </div>
    </div>
    <div class="footer__bottom">
      <p>© <span data-year>2026</span> {e(CONFIG['brand'])}. Tous droits réservés.</p>
      <p>Agence digitale à Abidjan · Côte d'Ivoire</p>
      <a href="{root}mentions-legales.html">Mentions légales &amp; confidentialité</a>
    </div>
  </div>
</footer>"""


def page(root, path, title, description, body, active="", jsonld=None, noindex=False, body_class="", published=None, og_type="website"):
    """Assemble une page HTML complete."""
    cls = f' class="{body_class}"' if body_class else ""
    return (
        head(root, path, title, description, jsonld=jsonld, noindex=noindex, og_type=og_type, published=published)
        + f"<body{cls}>\n"
        + header(root, active)
        + f'<main id="contenu">\n{body}\n</main>\n'
        + footer(root)
        + "\n</body>\n</html>\n"
    )


def cta_band(root, title="Parlons de votre projet", text="Un premier échange gratuit pour cerner votre besoin, puis une proposition claire avec périmètre, calendrier et devis détaillé.", label="Demander un devis"):
    return f"""<section class="cta-band" aria-labelledby="cta-title">
  <div class="container cta-band__inner">
    <div>
      <p class="eyebrow eyebrow--light">{icon('spark')} Passons à l'action</p>
      <h2 id="cta-title">{e(title)}</h2>
      <p>{e(text)}</p>
    </div>
    <div class="cta-band__actions">
      <a class="btn btn--light" href="{root}contact.html#devis">{e(label)} {icon('arrow')}</a>
      <a class="btn btn--ghost-light" href="mailto:{CONFIG['email']}">{icon('mail')} {e(CONFIG['email'])}</a>
    </div>
  </div>
</section>"""


def breadcrumb(root, items):
    """items : liste de (libelle, chemin ou None)."""
    crumbs = []
    for i, (label, path) in enumerate(items):
        last = i == len(items) - 1
        if last or not path:
            crumbs.append(f'<li aria-current="page">{e(label)}</li>')
        else:
            crumbs.append(f'<li><a href="{root}{path}">{e(label)}</a>{icon("arrow", "breadcrumb__sep")}</li>')
    return f'<nav class="breadcrumb" aria-label="Fil d’Ariane"><div class="container"><ol>{"".join(crumbs)}</ol></div></nav>'


def service_card(service, root, extra_class=""):
    cat = next((c["label"] for c in CATEGORIES if c["id"] == service["category"]), "")
    return f"""<a class="service-card {extra_class}" href="{root}services/{service['slug']}.html" data-category="{service['category']}">
  <span class="service-card__icon">{icon(service['icon'])}</span>
  <span class="service-card__cat">{e(cat)}</span>
  <h3>{e(service['short'])}</h3>
  <p>{e(service['lead'])}</p>
  <span class="service-card__link">Découvrir la prestation {icon('arrow')}</span>
</a>"""


def article_card(article, root, extra_class=""):
    """Carte d'article avec ancre descriptive (maillage interne)."""
    return f"""<a class="article-card {extra_class}" href="{root}ressources/{article['slug']}.html">
  <span class="article-card__meta">{e(article['category'])} · {e(article['read_time'])} de lecture</span>
  <h3>{e(article['h1'])}</h3>
  <p>{e(article['lead'])}</p>
  <span class="article-card__link">Lire le guide {icon('arrow')}</span>
</a>"""


def faq_block(items, accordion=False):
    attr = ' data-accordion' if accordion else ""
    blocks = "".join(
        f"""<details class="faq__item">
  <summary><span>{e(q)}</span><span class="faq__toggle" aria-hidden="true">{icon('plus')}</span></summary>
  <div class="faq__answer"><p>{e(a)}</p></div>
</details>"""
        for q, a in items
    )
    return f'<div class="faq"{attr}>{blocks}</div>'


def page_hero(eyebrow, h1, lead, actions="", note=""):
    note_html = f'<p class="page-hero__note">{icon("check")} {e(note)}</p>' if note else ""
    return f"""<section class="page-hero">
  <div class="container page-hero__inner">
    <p class="eyebrow">{e(eyebrow)}</p>
    <h1>{e(h1)}</h1>
    <p class="page-hero__lead">{e(lead)}</p>
    {note_html}
    {actions}
  </div>
</section>"""


# Import circulaire evite : cette liste est remplie par build.py
SERVICES_FOOTER = []
