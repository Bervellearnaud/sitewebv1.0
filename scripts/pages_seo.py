# -*- coding: utf-8 -*-
"""Nouvelles pages SEO : ressources, articles de fond, zones et FAQ complete."""

from html import escape as e

from site_data import CONFIG, SERVICES
from content_seo import ARTICLES, ZONES, FAQ_GROUPS, CITY_GROUPS, CITY_NOTE, PRIMARY_CITY, TARGET_SCOPE
from templates import icon, absolute, cta_band, breadcrumb, faq_block, page_hero, article_card, service_card
from pages import breadcrumb_schema, faq_schema


def service_by_slug(slug):
    return next(s for s in SERVICES if s["slug"] == slug)


def article_schema(article):
    return {
        "@context": "https://schema.org",
        "@type": "BlogPosting",
        "headline": article["h1"],
        "description": article["description"],
        "inLanguage": "fr",
        "datePublished": article["date"],
        "dateModified": article["date"],
        "keywords": article["keyword"],
        "image": absolute("assets/img/og-image.png"),
        "author": {"@type": "Organization", "name": CONFIG["brand"], "url": absolute()},
        "publisher": {"@id": absolute("#organization")},
        "mainEntityOfPage": {
            "@type": "WebPage",
            "@id": absolute(f"ressources/{article['slug']}.html"),
        },
    }


def resources_hub(root=""):
    crumbs = [("Accueil", "index.html"), ("Ressources", None)]
    cards = "".join(article_card(a, root) for a in ARTICLES)
    extra = f"""<div class="link-cards">
  <a class="link-card" href="{root}zones-intervention.html">
    <span class="link-card__icon">{icon('pin')}</span>
    <h3>Où intervenons-nous ?</h3>
    <p>Abidjan, ses communes et les autres villes de Côte d'Ivoire : le détail de nos zones d'intervention.</p>
    <span class="link-card__link">Voir les zones {icon('arrow')}</span>
  </a>
  <a class="link-card" href="{root}faq.html">
    <span class="link-card__icon">{icon('users')}</span>
    <h3>Toutes les questions fréquentes</h3>
    <p>Délais, devis, maintenance, référencement : les réponses détaillées par prestation.</p>
    <span class="link-card__link">Lire la FAQ {icon('arrow')}</span>
  </a>
  <a class="link-card" href="{root}contact.html#devis">
    <span class="link-card__icon">{icon('mail')}</span>
    <h3>Demander un devis</h3>
    <p>Un premier échange gratuit pour cadrer votre besoin, puis une proposition écrite.</p>
    <span class="link-card__link">Nous contacter {icon('arrow')}</span>
  </a>
</div>"""
    body = f"""{breadcrumb(root, crumbs)}
{page_hero("Ressources & guides pratiques", "Des guides pratiques pour les entreprises ivoiriennes", "Budget, choix d'un prestataire, e-commerce, vidéosurveillance, visibilité locale : des réponses concrètes, rédigées par notre équipe à Abidjan, sans jargon ni promesse invérifiable.")}
<section class="section" aria-labelledby="guides-title">
  <div class="container">
    <div class="section__head">
      <div><p class="eyebrow">{icon('doc')} Nos guides</p><h2 id="guides-title">Comprendre avant de se lancer</h2></div>
      <p class="section__intro">Chaque guide répond à une question que l'on nous pose réellement. Les pages de prestation détaillent ensuite le périmètre et les livrables.</p>
    </div>
    <div class="article-grid">{cards}</div>
  </div>
</section>
<section class="section section--soft" aria-labelledby="other-title">
  <div class="container">
    <div class="section__head"><div><p class="eyebrow">{icon('layers')} Pour aller plus loin</p><h2 id="other-title">Les autres pages utiles</h2></div></div>
    {extra}
  </div>
</section>
{cta_band(root, "Besoin d'un conseil sur votre projet ?", "Nos guides posent le cadre ; un échange permet de l'appliquer à votre entreprise et à vos contraintes.")}"""
    return {
        "path": "ressources.html",
        "file": "ressources.html",
        "root": root,
        "title": "Guides pratiques digital à Abidjan | Ressources TECHZEN",
        "description": "Guides pratiques de TECHZEN à Abidjan : coût d'un site internet, choisir une agence, e-commerce, base de données, caméras et référencement local.",
        "body": body,
        "jsonld": [
            {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Ressources & guides pratiques TECHZEN", "url": absolute("ressources.html")},
            breadcrumb_schema(root, [("Accueil", ""), ("Ressources", "ressources.html")]),
        ],
        "active": "resources",
    }


def article_page(article, root="../"):
    path = f"ressources/{article['slug']}.html"
    crumbs = [("Accueil", "index.html"), ("Ressources", "ressources.html"), (article["category"], None)]

    toc = "".join(
        f'<li><a href="#section-{i}">{e(s["h2"])}</a></li>'
        for i, s in enumerate(article["sections"], 1)
    )

    sections = []
    for i, section in enumerate(article["sections"], 1):
        paras = "".join(f"<p>{e(p)}</p>" for p in section["paras"])
        bullets = ""
        if section.get("bullets"):
            bullets = '<ul class="check-list">' + "".join(
                f"<li>{icon('check')} <span>{e(b)}</span></li>" for b in section["bullets"]
            ) + "</ul>"
        links = ""
        if section.get("links"):
            links = '<p class="article__links">' + " ".join(
                f'À lire aussi : <a href="{root}{href}">{e(label)}</a>.' for label, href in section["links"]
            ) + "</p>"
        sections.append(
            f'<section class="article__section" id="section-{i}"><h2>{e(section["h2"])}</h2>'
            f'{paras}{bullets}{links}</section>'
        )

    related_articles = [a for a in ARTICLES if a["slug"] != article["slug"]][:2]
    related_html = "".join(article_card(a, root) for a in related_articles)
    services_html = "".join(
        service_card(service_by_slug(slug), root) for slug in article["related_services"]
    )

    body = f"""{breadcrumb(root, crumbs)}
{page_hero(article['category'], article['h1'], article['lead'], note=f"Publié le {article['date']} · {article['read_time']} de lecture · Équipe TECHZEN, Abidjan")}
<section class="section article-section">
  <div class="container article-layout">
    <article class="article">
      {''.join(sections)}
      <p class="article__signature">Rédigé par l'équipe TECHZEN, agence digitale basée à Abidjan. Ces contenus sont fournis à titre informatif et doivent être adaptés à votre contexte.</p>
    </article>
    <aside class="article-aside" aria-label="Sommaire et contact">
      <div class="toc">
        <h2>Sommaire</h2>
        <ol>{toc}</ol>
      </div>
      <div class="aside-card aside-card--compact">
        <span class="aside-card__icon">{icon('mail')}</span>
        <h2>Une question précise ?</h2>
        <p>Décrivez-nous votre situation : nous vous répondons concrètement, sans engagement.</p>
        <a class="btn btn--light btn--sm" href="{root}contact.html#devis">Demander un devis {icon('arrow')}</a>
      </div>
    </aside>
  </div>
</section>

<section class="section section--soft" aria-labelledby="article-faq-title">
  <div class="container faq-layout">
    <div class="faq-layout__intro">
      <p class="eyebrow">{icon('users')} Questions fréquentes</p>
      <h2 id="article-faq-title">À propos de ce sujet</h2>
      <p>Les trois questions qui reviennent le plus souvent lors de nos échanges avec les entreprises ivoiriennes.</p>
      <a class="text-link" href="{root}faq.html">Voir toutes les questions {icon('arrow')}</a>
    </div>
    {faq_block(article['faq'], accordion=True)}
  </div>
</section>

<section class="section" aria-labelledby="article-services-title">
  <div class="container">
    <div class="section__head">
      <div><p class="eyebrow">{icon('layers')} Nos prestations liées</p><h2 id="article-services-title">Passer de la réflexion à l'action</h2></div>
    </div>
    <div class="services-grid services-grid--two">{services_html}</div>
  </div>
</section>

<section class="section section--soft" aria-labelledby="article-more-title">
  <div class="container">
    <div class="section__head"><div><p class="eyebrow">{icon('doc')} Poursuivre la lecture</p><h2 id="article-more-title">Autres guides utiles</h2></div></div>
    <div class="article-grid">{related_html}</div>
  </div>
</section>

{cta_band(root, "Envie d'en parler avec notre équipe ?", "Nous reprenons ces principes et les appliquons à votre activité, vos délais et votre budget.")}"""

    return {
        "path": path,
        "file": path,
        "root": root,
        "title": article["title"],
        "description": article["description"],
        "body": body,
        "jsonld": [
            article_schema(article),
            faq_schema(article["faq"]),
            breadcrumb_schema(root, [("Accueil", ""), ("Ressources", "ressources.html"), (article["h1"], path)]),
        ],
        "active": "resources",
        "published": article["date"],
        "og_type": "article",
    }


def zones_page(root=""):
    crumbs = [("Accueil", "index.html"), ("Zones d'intervention", None)]
    city_cards = []
    for group in CITY_GROUPS:
        city_list = "".join(f"<li>{e(city)}</li>" for city in group["cities"])
        city_cards.append(
            f"""<article class="city-group">
  <h3>{e(group['zone'])}</h3>
  <p>{e(group['text'])}</p>
  <ul class="city-group__list">{city_list}</ul>
</article>"""
        )

    cards = []
    for zone in ZONES:
        links = " ".join(
            f'<a class="zone-card__link" href="{root}services/{slug}.html">{e(service_by_slug(slug)["short"])} {icon("arrow")}</a>'
            for slug in zone["services"]
        )
        cards.append(
            f"""<article class="zone-card">
  <p class="zone-card__kind">{e(zone['kind'])}</p>
  <h2>{e(zone['name'])}</h2>
  <p>{e(zone['text'])}</p>
  <div class="zone-card__links">{links}</div>
</article>"""
        )

    body = f"""{breadcrumb(root, crumbs)}
{page_hero("Zones d'intervention", "Zones d'intervention : agence digitale à Abidjan et en Côte d'Ivoire", "Nos équipes interviennent sur site à Abidjan et dans ses environs pour les installations, et à distance dans tout le pays pour le web, le référencement et la donnée.")}
<section class="section" aria-labelledby="zones-title">
  <div class="container">
    <div class="section__head">
      <div><p class="eyebrow">{icon('pin')} Où nous trouver</p><h2 id="zones-title">Un ancrage local, des prestations adaptées</h2></div>
      <p class="section__intro">Chaque secteur a ses contraintes : immeubles de bureaux, entrepôts, commerces de passage ou sites éloignés. Nous commençons toujours par un état des lieux avant de proposer une intervention.</p>
    </div>
    <div class="zone-grid">{''.join(cards)}</div>
  </div>
</section>
<section class="section section--soft" aria-labelledby="cities-title">
  <div class="container">
    <div class="section__head">
      <div><p class="eyebrow">{icon('globe')} Toutes les villes</p><h2 id="cities-title">Toutes les villes de Côte d'Ivoire, {e(PRIMARY_CITY)} en priorité</h2></div>
      <p class="section__intro">{e(TARGET_SCOPE)}. Le développement web, la data, les bases de données et le référencement se font à distance ; les installations de réseaux, caméras, logiciels et serveurs sont planifiées par zone géographique.</p>
    </div>
    <div class="city-groups">{''.join(city_cards)}</div>
    <p class="city-note">{e(CITY_NOTE)}</p>
  </div>
</section>
<section class="section" aria-labelledby="zones-method-title">
  <div class="container split">
    <div>
      <p class="eyebrow">{icon('clock')} Comment ça se passe</p>
      <h2 id="zones-method-title">Un déplacement préparé, pas improvisé</h2>
      <p>Pour les prestations matérielles, un premier échange permet de décrire vos locaux, le nombre de postes, l'usage prévu et vos horaires. Nous envoyons la liste des points à vérifier avant la visite, puis un planning et un devis.</p>
      <p>Pour les prestations à distance, les ateliers se déroulent en visioconférence et les livrables sont partagés au fur et à mesure. Dans tous les cas, vous gardez la propriété de vos accès et de vos données.</p>
    </div>
    <ul class="check-list">
      <li>{icon('check')} Premier échange gratuit, sans engagement</li>
      <li>{icon('check')} État des lieux et devis détaillé avant travaux</li>
      <li>{icon('check')} Planning communiqué à l'avance</li>
      <li>{icon('check')} Documentation et formation à la livraison</li>
    </ul>
  </div>
</section>
{cta_band(root, "Vous êtes en dehors d'Abidjan ?", "Décrivez-nous votre site et vos besoins : nous étudions le déplacement ou la réalisation à distance, selon la prestation.")}"""
    return {
        "path": "zones-intervention.html",
        "file": "zones-intervention.html",
        "root": root,
        "title": "Zones d'intervention : agence web à Abidjan et en Côte d'Ivoire | TECHZEN",
        "description": "TECHZEN intervient à Abidjan (Plateau, Cocody, Yopougon, Marcory…) et dans toute la Côte d'Ivoire : réseaux, caméras, sites web, référencement et données.",
        "body": body,
        "jsonld": [
            {"@context": "https://schema.org", "@type": "WebPage", "name": "Zones d'intervention TECHZEN", "url": absolute("zones-intervention.html"), "about": {"@id": absolute("#organization")}},
            breadcrumb_schema(root, [("Accueil", ""), ("Zones d'intervention", "zones-intervention.html")]),
        ],
        "active": "",
    }


def faq_page(root=""):
    crumbs = [("Accueil", "index.html"), ("Questions fréquentes", None)]
    nav = "".join(
        f'<li><a href="#faq-group-{i}">{e(title)}</a></li>'
        for i, (title, _) in enumerate(FAQ_GROUPS, 1)
    )
    groups = []
    all_questions = []
    for i, (title, questions) in enumerate(FAQ_GROUPS, 1):
        groups.append(
            f'<section class="faq-group" id="faq-group-{i}" aria-labelledby="faq-group-title-{i}">'
            f'<h2 id="faq-group-title-{i}">{e(title)}</h2>{faq_block(questions)}</section>'
        )
        all_questions.extend(questions)

    body = f"""{breadcrumb(root, crumbs)}
{page_hero("Questions fréquentes", "FAQ : toutes les réponses sur nos prestations et notre méthode", "Délais, devis, maintenance, hébergement, référencement, sécurité : retrouvez les réponses que nous donnons lors des premiers échanges, regroupées par sujet.")}
<section class="section" aria-label="Sommaire des questions">
  <div class="container">
    <nav class="faq-nav" aria-label="Accès rapide par thème"><h2 class="sr-only">Thèmes</h2><ul>{nav}</ul></nav>
    {''.join(groups)}
  </div>
</section>
{cta_band(root, "Il manque une réponse ?", "Écrivez-nous : nous répondons à votre situation précise, sans engagement et sans langage technique inutile.")}"""
    return {
        "path": "faq.html",
        "file": "faq.html",
        "root": root,
        "title": "FAQ : agence digitale à Abidjan — vos questions | TECHZEN",
        "description": "Toutes les questions fréquentes sur TECHZEN à Abidjan : délais, devis, maintenance, référencement, réseaux, vidéosurveillance, e-commerce et analyse de données.",
        "body": body,
        "jsonld": [
            faq_schema(all_questions),
            breadcrumb_schema(root, [("Accueil", ""), ("Questions fréquentes", "faq.html")]),
        ],
        "active": "",
    }
