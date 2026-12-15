# -*- coding: utf-8 -*-
"""Contenu et structure des pages du site TECHZEN."""

from html import escape as e

from site_data import CONFIG, SERVICES, CATEGORIES, PILLARS, PROCESS, HOME_FAQ, ABOUT_VALUES
from templates import (
    icon, absolute, cta_band, breadcrumb, service_card, article_card, faq_block, page_hero,
)
from content_seo import ARTICLES, KEYWORD_TARGETS, USER_KEYWORDS, PRIMARY_CITY


# ---------------------------------------------------------------------------
# Donnees structurees schema.org
# ---------------------------------------------------------------------------

def org_schema():
    return {
        "@context": "https://schema.org",
        "@type": "ProfessionalService",
        "@id": absolute("#organization"),
        "name": CONFIG["brand"],
        "description": "Agence digitale à Abidjan : sites web, applications web, e-commerce, réseaux, vidéosurveillance, serveurs, référencement et analyse de données.",
        "url": absolute(),
        "image": absolute("assets/img/og-image.png"),
        "email": CONFIG["email"],       # A REMPLACER
        "telephone": CONFIG["phone"],   # A REMPLACER
        "address": {
            "@type": "PostalAddress",
            "addressLocality": "Abidjan",
            "addressRegion": "Abidjan",
            "addressCountry": "CI",
        },
        "areaServed": {"@type": "Country", "name": "Côte d'Ivoire"},
        "knowsAbout": [s["short"] for s in SERVICES],
        "hasOfferCatalog": {
            "@type": "OfferCatalog",
            "name": "Prestations TECHZEN",
            "itemListElement": [
                {
                    "@type": "Offer",
                    "itemOffered": {
                        "@type": "Service",
                        "name": s["short"],
                        "url": absolute(f"services/{s['slug']}.html"),
                    },
                }
                for s in SERVICES
            ],
        },
        "slogan": CONFIG["mission"],
    }


def website_schema():
    return {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": CONFIG["brand"],
        "url": absolute(),
        "inLanguage": "fr",
        "publisher": {"@id": absolute("#organization")},
    }


def faq_schema(items):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in items
        ],
    }


def breadcrumb_schema(root, items):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": i + 1,
                "name": label,
                "item": absolute(path) if path else absolute(),
            }
            for i, (label, path) in enumerate(items)
        ],
    }


def service_schema(service):
    return {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": service["h1"],
        "serviceType": service["short"],
        "description": service["description"],
        "url": absolute(f"services/{service['slug']}.html"),
        "provider": {"@id": absolute("#organization")},
        "areaServed": {"@type": "Country", "name": "Côte d'Ivoire"},
    }


# ---------------------------------------------------------------------------
# Accueil
# ---------------------------------------------------------------------------

def home(root=""):
    hero_visual = """<div class="hero__visual" aria-hidden="true">
  <div class="mock-window">
    <div class="mock-window__bar"><span></span><span></span><span></span><i>votre-entreprise.ci</i></div>
    <div class="mock-window__body">
      <div class="mock-hero"></div>
      <div class="mock-lines"><i></i><i></i><i></i></div>
      <div class="mock-cards"><span></span><span></span><span></span></div>
    </div>
  </div>
  <div class="mock-badge mock-badge--top"><span class="mock-badge__icon">◈</span><div><strong>Pensé pour le mobile</strong><small>Rapide, même en 4G</small></div></div>
  <div class="mock-badge mock-badge--bottom">
    <div class="mock-bars"><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
    <div><strong>Visible localement</strong><small>SEO &amp; Search Console</small></div>
  </div>
</div>"""

    trust = [
        ("spark", "8 expertises complémentaires"),
        ("pin", "Basée à Abidjan"),
        ("doc", "Cadrage, documentation, formation"),
        ("lock", "Vos accès et vos données restent à vous"),
    ]
    trust_html = "".join(
        f'<li>{icon(k)} <span>{e(t)}</span></li>' for k, t in trust
    )

    cards = "".join(service_card(s, root) for s in SERVICES)
    guides = "".join(article_card(a, root) for a in ARTICLES[:3])

    pillars_html = "".join(
        f"""<article class="pillar">
  <span class="pillar__icon">{icon(k)}</span>
  <h3>{e(t)}</h3>
  <p>{e(d)}</p>
</article>""" for k, t, d in PILLARS
    )

    process_html = "".join(
        f"""<li class="step">
  <span class="step__num">{n}</span>
  <h3>{e(t)}</h3>
  <p>{e(d)}</p>
</li>""" for n, t, d in PROCESS
    )

    body = f"""<section class="hero">
  <div class="container hero__inner">
    <div class="hero__content">
      <p class="eyebrow eyebrow--light">{icon('spark')} {e(CONFIG['baseline'])} · Côte d'Ivoire</p>
      <h1>Agence digitale à Abidjan : nous digitalisons les entreprises de Côte d'Ivoire</h1>
      <p class="hero__lead">Sites web, applications, e-commerce, réseaux, vidéosurveillance, serveurs, référencement et analyse de données : <strong>une seule équipe à Abidjan</strong> pour construire, connecter et faire grandir votre activité.</p>
      <div class="hero__actions">
        <a class="btn btn--primary" href="{root}contact.html#devis">Demander un devis {icon('arrow')}</a>
        <a class="btn btn--ghost-light" href="{root}services.html">Découvrir nos services</a>
      </div>
      <p class="hero__note">{icon('check')} Premier échange gratuit · Devis détaillé · Vous restez propriétaire de vos outils</p>
    </div>
    {hero_visual}
  </div>
</section>

<section class="trust" aria-label="Points forts de TECHZEN"><div class="container"><ul class="trust__inner">{trust_html}</ul></div></section>

<section class="section" id="services" aria-labelledby="services-title">
  <div class="container">
    <div class="section__head">
      <div>
        <p class="eyebrow">{icon('layers')} Nos expertises</p>
        <h2 id="services-title">Une agence, huit métiers complémentaires</h2>
      </div>
      <p class="section__intro">De la première page web à l'infrastructure réseau, du référencement au pilotage par les données : nous couvrons l'ensemble de votre transformation digitale, avec un interlocuteur unique.</p>
    </div>
    <div class="services-grid">{cards}</div>
    <p class="section__more"><a href="{root}services.html">Voir le détail de toutes nos prestations {icon('arrow')}</a></p>
  </div>
</section>

<section class="mission" aria-labelledby="mission-title">
  <div class="container mission__inner">
    <div>
      <p class="eyebrow eyebrow--light">Notre raison d'être</p>
      <h2 id="mission-title">Digitaliser toutes les entreprises du pays</h2>
    </div>
    <div class="mission__text">
      <p>De la petite boutique de quartier à la PME industrielle, chaque organisation ivoirienne peut gagner du temps, mieux servir ses clients et sécuriser son activité grâce au numérique — à condition que les outils soient adaptés à sa réalité.</p>
      <p>C'est pourquoi nous travaillons sur l'ensemble de la chaîne : présence en ligne, outils internes, infrastructure, visibilité et données. Un projet cohérent, plutôt qu'une juxtaposition de prestataires.</p>
    </div>
  </div>
</section>

<section class="section section--soft" aria-labelledby="why-title">
  <div class="container">
    <div class="section__head">
      <div>
        <p class="eyebrow">{icon('check')} Pourquoi TECHZEN</p>
        <h2 id="why-title">Une méthode simple, des livrables concrets</h2>
      </div>
      <p class="section__intro">Nous privilégions la clarté : ce qui sera fait, dans quel ordre, avec quels résultats et quels documents à la livraison.</p>
    </div>
    <div class="pillars-grid">{pillars_html}</div>
  </div>
</section>

<section class="section" id="methode" aria-labelledby="process-title">
  <div class="container">
    <div class="section__head section__head--center">
      <div>
        <p class="eyebrow">{icon('clock')} Notre méthode</p>
        <h2 id="process-title">Quatre étapes, du besoin au suivi</h2>
      </div>
    </div>
    <ol class="steps">{process_html}</ol>
  </div>
</section>

<section class="section" aria-labelledby="guides-title">
  <div class="container">
    <div class="section__head">
      <div>
        <p class="eyebrow">{icon('doc')} Ressources</p>
        <h2 id="guides-title">Des guides pour décider en connaissance de cause</h2>
      </div>
      <p class="section__intro">Budget, choix d'un prestataire, paiements en ligne, visibilité locale : nos réponses concrètes aux questions que se posent les entreprises ivoiriennes.</p>
    </div>
    <div class="article-grid">{guides}</div>
    <p class="section__more"><a href="{root}ressources.html">Voir tous les guides pratiques {icon('arrow')}</a></p>
  </div>
</section>

<section class="section section--soft" id="faq" aria-labelledby="faq-title">
  <div class="container faq-layout">
    <div class="faq-layout__intro">
      <p class="eyebrow">{icon('users')} Questions fréquentes</p>
      <h2 id="faq-title">Ce que l'on nous demande souvent</h2>
      <p>Une question sur le déroulé d'un projet, les délais ou le référencement ? Voici nos réponses, sans langue de bois.</p>
      <a class="text-link" href="{root}contact.html#devis">Poser une autre question {icon('arrow')}</a>
    </div>
    {faq_block(HOME_FAQ, accordion=True)}
  </div>
</section>

{cta_band(root)}"""

    return {
        "path": "",
        "file": "index.html",
        "root": root,
        "title": "TECHZEN — Agence digitale à Abidjan | Sites web, réseaux & SEO",
        "description": "TECHZEN, agence digitale à Abidjan : sites web, applications, e-commerce, réseaux, vidéosurveillance, serveurs, référencement et data en Côte d'Ivoire.",
        "body": body,
        "jsonld": [org_schema(), website_schema(), faq_schema(HOME_FAQ)],
        "active": "home",
    }


# ---------------------------------------------------------------------------
# Page hub des services
# ---------------------------------------------------------------------------

def services_hub(root=""):
    filters = ['<button class="filter is-active" type="button" data-filter="all" aria-pressed="true">Tout voir</button>']
    filters += [
        f'<button class="filter" type="button" data-filter="{c["id"]}" aria-pressed="false">{e(c["label"])}</button>'
        for c in CATEGORIES
    ]
    cards = "".join(service_card(s, root, "service-card--filterable") for s in SERVICES)
    crumbs = [("Accueil", "index.html"), ("Services", None)]
    keyword_labels = {
        "site internet": "Un site clair, rapide et visible sur Google.",
        "application": "Un outil métier adapté à vos processus.",
        "reseaux": "Câblage, Wi-Fi et sécurité de votre infrastructure.",
        "data": "Des indicateurs fiables pour décider plus vite.",
        "base de données": "Concevoir, sauvegarder et sécuriser vos données.",
        "boutique en ligne": "Vendre avec un catalogue et un tunnel simple.",
        "caméra": "Choisir et positionner le bon matériel.",
        "vidéo surveillance": "Des images exploitables et un accès sécurisé.",
        "logiciel": "Installer et paramétrer vos outils métier.",
        "serveur": "Héberger, sauvegarder et superviser.",
        "référencement": "Être trouvé sur les requêtes locales utiles.",
    }
    keyword_links = "".join(
        f'<a class="keyword-chip" href="{root}{KEYWORD_TARGETS[kw]}"><strong>{e(kw)}</strong>'
        f'<span>{e(keyword_labels[kw])}</span>{icon("arrow")}</a>'
        for kw in USER_KEYWORDS
    )
    body = f"""{breadcrumb(root, crumbs)}
{page_hero("Nos services", "Nos services digitaux à Abidjan : huit expertises pour votre entreprise", "Choisissez une prestation pour découvrir le détail des livrables, notre façon de travailler et les réponses aux questions les plus fréquentes.")}
<section class="section" aria-labelledby="list-title">
  <div class="container">
    <h2 class="sr-only" id="list-title">Liste des services</h2>
    <div class="filters" role="group" aria-label="Filtrer les services par catégorie">{''.join(filters)}</div>
    <div class="services-grid" data-service-grid>{cards}</div>
    <p class="filter-empty" data-filter-empty hidden>Aucun service dans cette catégorie.</p>
  </div>
</section>
<section class="section section--soft" aria-labelledby="combo-title">
  <div class="container split">
    <div>
      <p class="eyebrow">{icon('layers')} Une vision d'ensemble</p>
      <h2 id="combo-title">Vos outils fonctionnent mieux ensemble</h2>
      <p>Un site e-commerce gagne à être relié à vos stocks, un réseau bien dimensionné rend vos applications plus fiables, et un référencement solide commence dès la conception des pages. Nos expertises se combinent selon vos priorités, sans changer d'interlocuteur.</p>
      <p>Vous ne savez pas par où commencer ? Nous réalisons un premier état des lieux et vous proposons un ordre de priorité réaliste, en tenant compte de votre budget et de vos équipes.</p>
    </div>
    <ul class="check-list">
      <li>{icon('check')} Un audit de l'existant avant toute recommandation</li>
      <li>{icon('check')} Un devis par lot, pour avancer à votre rythme</li>
      <li>{icon('check')} Une documentation remise à chaque livraison</li>
      <li>{icon('check')} La possibilité d'un contrat de maintenance</li>
    </ul>
  </div>
</section>
<section class="section" aria-labelledby="keywords-title">
  <div class="container">
    <div class="section__head">
      <div>
        <p class="eyebrow">{icon('search')} Vos mots-clés</p>
        <h2 id="keywords-title">Ce que vous cherchez, et la page qui y répond</h2>
      </div>
      <p class="section__intro">Site internet, application, réseaux, data, base de données, boutique en ligne, caméra, vidéo surveillance, logiciel, serveur, référencement : un terme, une page dédiée, à {e(PRIMARY_CITY)} et dans toutes les villes de Côte d'Ivoire.</p>
    </div>
    <div class="keyword-grid">{keyword_links}</div>
    <p class="section__more"><a href="{root}zones-intervention.html">Voir toutes nos villes d'intervention {icon('arrow')}</a></p>
  </div>
</section>

{cta_band(root, "Un besoin qui touche à plusieurs métiers ?", "Décrivez-nous votre contexte : nous vous proposons un plan d'action et un devis par étapes.")}"""
    return {
        "path": "services.html",
        "file": "services.html",
        "root": root,
        "title": "Nos 8 services digitaux à Abidjan | TECHZEN",
        "description": "Les 8 services digitaux de TECHZEN à Abidjan : site web, application web, e-commerce, réseau, vidéosurveillance, serveurs, référencement et données.",
        "body": body,
        "jsonld": [breadcrumb_schema(root, [("Accueil", ""), ("Services", "services.html")])],
        "active": "services",
    }


# ---------------------------------------------------------------------------
# Pages detail d'un service
# ---------------------------------------------------------------------------

def service_detail(service, root="../"):
    slug = service["slug"]
    path = f"services/{slug}.html"
    crumbs = [("Accueil", "index.html"), ("Services", "services.html"), (service["short"], None)]

    deliverables = "".join(
        f"""<li class="deliverable">{icon('check')}<div><h3>{e(t)}</h3><p>{e(d)}</p></div></li>"""
        for t, d in service["deliverables"]
    )
    steps = "".join(
        f"""<li class="timeline__item"><span class="timeline__dot"></span><h3>{e(t)}</h3><p>{e(d)}</p></li>"""
        for t, d in service["steps"]
    )
    intro = "".join(f"<p>{e(p)}</p>" for p in service["intro"])

    same = [s for s in SERVICES if s["category"] == service["category"] and s["slug"] != slug]
    others = [s for s in SERVICES if s not in same and s["slug"] != slug]
    related = (same + others)[:2]
    related_html = "".join(service_card(s, root) for s in related)
    related_guides = [a for a in ARTICLES if slug in a["related_services"]][:2]
    guides_block = ""
    if related_guides:
        guides_block = f"""<section class="section section--soft" aria-labelledby="guides-title">
  <div class="container">
    <div class="section__head">
      <div>
        <p class="eyebrow">{icon('doc')} Pour aller plus loin</p>
        <h2 id="guides-title">Nos guides sur le sujet</h2>
      </div>
      <p class="section__intro">Des réponses concrètes aux questions que nous recevons le plus souvent avant un projet.</p>
    </div>
    <div class="article-grid">{''.join(article_card(a, root) for a in related_guides)}</div>
  </div>
</section>

"""

    actions = (
        f'<div class="page-hero__actions">'
        f'<a class="btn btn--primary" href="{root}contact.html#devis">Demander un devis {icon("arrow")}</a>'
        f'<a class="btn btn--outline" href="{root}services.html">Tous les services</a></div>'
    )

    body = f"""{breadcrumb(root, crumbs)}
{page_hero(service['eyebrow'], service['h1'], service['lead'], actions, note="Devis personnalisé · Accompagnement de A à Z · Basés à Abidjan")}
<section class="section" aria-labelledby="intro-title">
  <div class="container split split--prose">
    <div class="prose">
      <p class="eyebrow">{icon('eye')} Comprendre votre besoin</p>
      <h2 id="intro-title">Une prestation pensée pour le terrain ivoirien</h2>
      {intro}
    </div>
    <aside class="aside-card" aria-label="En bref">
      <h2>En bref</h2>
      <ul class="check-list">
        <li>{icon('check')} Interlocuteur unique basé à Abidjan</li>
        <li>{icon('check')} Périmètre et devis détaillés avant le démarrage</li>
        <li>{icon('check')} Livraison documentée et formation incluse</li>
        <li>{icon('check')} Maintenance et évolutions possibles</li>
      </ul>
      <a class="text-link" href="{root}contact.html#devis">Parler de mon projet {icon('arrow')}</a>
    </aside>
  </div>
</section>

<section class="section section--soft" aria-labelledby="deliverables-title">
  <div class="container">
    <div class="section__head">
      <div>
        <p class="eyebrow">{icon('doc')} Ce qui est livré</p>
        <h2 id="deliverables-title">Le détail de la prestation</h2>
      </div>
      <p class="section__intro">Le périmètre exact est ajusté avec vous lors du cadrage. Voici les briques que nous prévoyons systématiquement.</p>
    </div>
    <ul class="deliverables">{deliverables}</ul>
  </div>
</section>

<section class="section" aria-labelledby="steps-title">
  <div class="container">
    <div class="section__head">
      <div>
        <p class="eyebrow">{icon('clock')} Déroulé</p>
        <h2 id="steps-title">Comment avance le projet</h2>
      </div>
    </div>
    <ol class="timeline">{steps}</ol>
  </div>
</section>

<section class="section section--soft" aria-labelledby="faq-title">
  <div class="container faq-layout">
    <div class="faq-layout__intro">
      <p class="eyebrow">{icon('users')} Questions fréquentes</p>
      <h2 id="faq-title">Vos questions sur cette prestation</h2>
      <p>Une précision manque ? Écrivez-nous, nous répondons concrètement à votre situation.</p>
      <a class="text-link" href="{root}contact.html#devis">Nous contacter {icon('arrow')}</a>
    </div>
    {faq_block(service['faq'], accordion=True)}
  </div>
</section>

<section class="section" aria-labelledby="related-title">
  <div class="container">
    <div class="section__head">
      <div>
        <p class="eyebrow">{icon('layers')} Pour aller plus loin</p>
        <h2 id="related-title">Ces expertises se complètent</h2>
      </div>
    </div>
    <div class="services-grid services-grid--two">{related_html}</div>
  </div>
</section>

{guides_block}{cta_band(root, "Besoin de cette prestation ?", "Décrivez-nous votre contexte et vos objectifs : nous vous répondons avec une proposition claire et un devis détaillé.")}"""

    return {
        "path": path,
        "file": f"services/{slug}.html",
        "root": root,
        "title": service["title"],
        "description": service["description"],
        "body": body,
        "jsonld": [
            service_schema(service),
            faq_schema(service["faq"]),
            breadcrumb_schema(root, [("Accueil", ""), ("Services", "services.html"), (service["short"], path)]),
        ],
        "active": "services",
    }


# ---------------------------------------------------------------------------
# A propos
# ---------------------------------------------------------------------------

def about(root=""):
    crumbs = [("Accueil", "index.html"), ("À propos", None)]
    values = "".join(
        f'<article class="pillar"><span class="pillar__icon">{icon("shield")}</span><h3>{e(t)}</h3><p>{e(d)}</p></article>'
        for t, d in ABOUT_VALUES
    )
    body = f"""{breadcrumb(root, crumbs)}
{page_hero("À propos", "Une agence digitale ivoirienne, ancrée à Abidjan", "TECHZEN accompagne les entreprises de Côte d'Ivoire dans leur transformation numérique, du premier site web à l'infrastructure et au pilotage par les données.", note="Notre objectif : digitaliser toutes les entreprises du pays")}
<section class="section" aria-labelledby="story-title">
  <div class="container split split--prose">
    <div class="prose">
      <p class="eyebrow">{icon('pin')} Qui sommes-nous</p>
      <h2 id="story-title">Un partenaire de proximité, pas un prestataire distant</h2>
      <p>TECHZEN est une agence digitale basée à Abidjan. Nous travaillons avec des entreprises ivoiriennes de tailles et de secteurs variés, avec une même conviction : le numérique n'est utile que lorsqu'il répond à un besoin réel et qu'il peut être pris en main par les équipes sur place.</p>
      <p>C'est pourquoi nos interventions couvrent à la fois le web, les systèmes d'information, l'infrastructure réseau et la visibilité en ligne. Un site sans infrastructure fiable, ou un outil interne que personne ne sait utiliser, ne rend pas service longtemps.</p>
      <p>Nous intervenons à Abidjan et dans le reste du pays : en présentiel pour les installations et les ateliers, à distance pour le développement, le référencement et l'analyse de données.</p>
    </div>
    <aside class="aside-card" aria-label="Notre objectif">
      <span class="aside-card__icon">{icon('spark')}</span>
      <h2>Notre objectif</h2>
      <p class="aside-card__lead">Digitaliser toutes les entreprises du pays.</p>
      <p>Concrètement : rendre des outils professionnels accessibles aux PME, former les équipes et construire des solutions durables plutôt que des dépendances techniques.</p>
    </aside>
  </div>
</section>

<section class="section section--soft" aria-labelledby="values-title">
  <div class="container">
    <div class="section__head">
      <div>
        <p class="eyebrow">{icon('check')} Nos engagements</p>
        <h2 id="values-title">Ce qui guide notre façon de travailler</h2>
      </div>
    </div>
    <div class="pillars-grid">{values}</div>
  </div>
</section>

<section class="section" aria-labelledby="honesty-title">
  <div class="container split">
    <div>
      <p class="eyebrow">{icon('eye')} Transparence</p>
      <h2 id="honesty-title">Ce que nous ne promettons pas</h2>
      <p>Le secteur du digital regorge de promesses invérifiables. Nous préférons poser un cadre honnête dès le départ : c'est la base d'une collaboration durable.</p>
    </div>
    <ul class="check-list check-list--cross">
      <li>{icon('close')} Nous ne garantissons pas la première place sur Google : personne ne peut le faire.</li>
      <li>{icon('close')} Nous ne livrons pas un projet sans documentation ni formation.</li>
      <li>{icon('close')} Nous ne conservons pas vos noms de domaine, accès ou données en otage.</li>
      <li>{icon('close')} Nous ne recommandons pas une technologie dont vous n'avez pas besoin.</li>
    </ul>
  </div>
</section>

{cta_band(root, "Faisons connaissance", "Un échange sans engagement pour découvrir votre activité et voir si nous pouvons vous aider.")}"""
    return {
        "path": "a-propos.html",
        "file": "a-propos.html",
        "root": root,
        "title": "À propos — Agence digitale ivoirienne à Abidjan | TECHZEN",
        "description": "Découvrez TECHZEN, agence digitale ivoirienne basée à Abidjan : notre objectif, notre méthode, nos engagements et notre zone d'intervention en Côte d'Ivoire.",
        "body": body,
        "jsonld": [breadcrumb_schema(root, [("Accueil", ""), ("À propos", "a-propos.html")])],
        "active": "about",
    }


# ---------------------------------------------------------------------------
# Contact
# ---------------------------------------------------------------------------

def contact(root=""):
    crumbs = [("Accueil", "index.html"), ("Contact & devis", None)]
    options = "".join(f'<option value="{e(s["short"])}">{e(s["short"])}</option>' for s in SERVICES)
    zones = ["Plateau", "Cocody", "Yopougon", "Marcory", "Treichville", "Adjamé", "Port-Bouët", "Bingerville"]
    zone_html = "".join(f"<li>{e(z)}</li>" for z in zones)
    body = f"""{breadcrumb(root, crumbs)}
{page_hero("Contact & devis", "Devis site web à Abidjan : parlons de votre projet digital", "Racontez-nous votre besoin, même s'il n'est encore qu'une idée. Nous vous répondons avec des questions, une proposition et un devis détaillé.")}
<section class="section" id="devis" aria-labelledby="contact-title">
  <div class="container contact-grid">
    <div class="contact-info">
      <h2 id="contact-title">Nos coordonnées</h2>
      <p>Un premier échange permet de cerner votre contexte et de définir ensemble la meilleure façon d'avancer.</p>
      <ul class="contact-info__list">
        <li><span class="contact-info__icon">{icon('mail')}</span><div><strong>E-mail</strong><a href="mailto:{CONFIG['email']}">{e(CONFIG['email'])}</a></div></li>
        <li><span class="contact-info__icon">{icon('phone')}</span><div><strong>Téléphone</strong><a href="{CONFIG['phone_href']}">{e(CONFIG['phone'])}</a></div></li>
        <li><span class="contact-info__icon">{icon('pin')}</span><div><strong>Adresse</strong><span>{e(CONFIG['address'])}</span></div></li>
        <li><span class="contact-info__icon">{icon('clock')}</span><div><strong>Disponibilité</strong><span>Sur rendez-vous, du lundi au vendredi</span></div></li>
      </ul>
      <!-- A REMPLACER : coordonnees reelles, horaires et lien de messagerie instantanee -->
      <div class="contact-info__zones">
        <h3>Zone d'intervention</h3>
        <p>Abidjan et ses communes, autres villes de Côte d'Ivoire sur étude, et prestations à distance dans tout le pays.</p>
        <ul>{zone_html}</ul>
      </div>
    </div>

    <div class="form-card">
      <h2>Demander un devis</h2>
      <p class="form-card__lead">Les champs marqués d'un astérisque sont obligatoires.</p>
      <form class="form" id="devis-form" data-email="{CONFIG['email']}" data-endpoint="{root}api/contact.php" novalidate>
        <div class="form__row">
          <div class="field">
            <label for="nom">Nom et prénom <span aria-hidden="true">*</span></label>
            <input id="nom" name="nom" type="text" autocomplete="name" required>
            <small class="field__error" data-error-for="nom"></small>
          </div>
          <div class="field">
            <label for="entreprise">Entreprise</label>
            <input id="entreprise" name="entreprise" type="text" autocomplete="organization">
          </div>
        </div>
        <div class="form__row">
          <div class="field">
            <label for="email">E-mail <span aria-hidden="true">*</span></label>
            <input id="email" name="email" type="email" autocomplete="email" required>
            <small class="field__error" data-error-for="email"></small>
          </div>
          <div class="field">
            <label for="telephone">Téléphone</label>
            <input id="telephone" name="telephone" type="tel" autocomplete="tel">
          </div>
        </div>
        <div class="field">
          <label for="service">Prestation recherchée</label>
          <select id="service" name="service">
            <option value="Non précisé">Je ne sais pas encore</option>
            {options}
            <option value="Autre">Autre projet</option>
          </select>
        </div>
        <div class="field">
          <label for="message">Votre projet <span aria-hidden="true">*</span></label>
          <textarea id="message" name="message" rows="5" required placeholder="Votre activité, votre besoin, vos délais, vos contraintes..."></textarea>
          <small class="field__error" data-error-for="message"></small>
        </div>
        <div class="field field--consent">
          <input id="consent" name="consent" type="checkbox" required>
          <label for="consent">J'accepte que ces informations soient utilisées uniquement pour répondre à ma demande. <span aria-hidden="true">*</span></label>
          <small class="field__error" data-error-for="consent"></small>
        </div>
        <div class="hp" aria-hidden="true">
          <label for="website">Ne pas remplir ce champ</label>
          <input id="website" name="website" type="text" tabindex="-1" autocomplete="off">
        </div>
        <button class="btn btn--primary btn--block" type="submit">Envoyer ma demande {icon('arrow')}</button>
        <p class="form__note">Votre message est envoyé par e-mail à {e(CONFIG['email'])}. Vos informations servent uniquement à vous recontacter et ne sont pas stockées sur le site. <a href="{root}mentions-legales.html">Mentions légales</a>.</p>
        <div class="form__feedback" id="form-feedback" role="status" aria-live="polite" hidden></div>
      </form>
    </div>
  </div>
</section>
<section class="section section--soft" aria-labelledby="reply-title">
  <div class="container">
    <div class="section__head section__head--center"><div><p class="eyebrow">{icon('clock')} Et ensuite ?</p><h2 id="reply-title">Ce qui se passe après votre message</h2></div></div>
    <ol class="steps">
      <li class="step"><span class="step__num">01</span><h3>Nous prenons connaissance</h3><p>Nous lisons votre demande et revenons vers vous avec les questions utiles.</p></li>
      <li class="step"><span class="step__num">02</span><h3>Un échange</h3><p>Un rendez-vous téléphonique ou en visio pour préciser vos objectifs et vos contraintes.</p></li>
      <li class="step"><span class="step__num">03</span><h3>Une proposition écrite</h3><p>Périmètre, calendrier, livrables et devis détaillé, sans engagement.</p></li>
    </ol>
  </div>
</section>"""
    return {
        "path": "contact.html",
        "file": "contact.html",
        "root": root,
        "title": "Devis site web à Abidjan | Contact TECHZEN",
        "description": "Contactez TECHZEN à Abidjan pour un devis : site web, application, e-commerce, réseau, vidéosurveillance, serveurs, référencement ou analyse de données.",
        "body": body,
        "jsonld": [
            {"@context": "https://schema.org", "@type": "ContactPage", "name": "Contact & devis — TECHZEN", "url": absolute("contact.html")},
            breadcrumb_schema(root, [("Accueil", ""), ("Contact & devis", "contact.html")]),
        ],
        "active": "contact",
    }


# ---------------------------------------------------------------------------
# Mentions legales
# ---------------------------------------------------------------------------

def legal(root=""):
    crumbs = [("Accueil", "index.html"), ("Mentions légales", None)]
    body = f"""{breadcrumb(root, crumbs)}
{page_hero("Informations légales", "Mentions légales & confidentialité", "Informations relatives à l'éditeur du site, à l'hébergement et au traitement des données transmises via le formulaire de contact.")}
<section class="section">
  <div class="container prose prose--narrow">
    <!-- A REMPLACER : faire valider ces mentions par l'agence / un conseil avant publication -->
    <h2>Éditeur du site</h2>
    <p>Le site {e(CONFIG['site_url'])} est édité par <strong>{e(CONFIG['legal_name'])}</strong>, agence digitale établie à {e(CONFIG['address'])}.</p>
    <p>Contact : <a href="mailto:{CONFIG['email']}">{e(CONFIG['email'])}</a> · <a href="{CONFIG['phone_href']}">{e(CONFIG['phone'])}</a>.</p>
    <p>Directeur de la publication : à compléter. Numéro d'immatriculation et régime fiscal : à compléter selon la situation de l'entreprise.</p>

    <h2>Hébergement</h2>
    <p>{e(CONFIG['host'])}. Les coordonnées complètes de l'hébergeur, ainsi que le lieu d'hébergement des données, doivent être indiqués ici avant la mise en ligne.</p>

    <h2>Propriété intellectuelle</h2>
    <p>Les textes, éléments graphiques, photographies, logos et éléments de code présents sur ce site sont la propriété de TECHZEN ou de leurs titulaires respectifs. Toute reproduction ou représentation, totale ou partielle, sans autorisation écrite préalable est interdite.</p>

    <h2>Données personnelles</h2>
    <p>Le formulaire de contact transmet les informations saisies (nom, entreprise, adresse e-mail, téléphone, prestation recherchée et message) sous forme de courrier électronique à <a href="mailto:{CONFIG['email']}">{e(CONFIG['email'])}</a>, via le serveur de messagerie de l'agence. Aucune base de données n'est utilisée sur le site : les données ne sont pas conservées sur l'hébergement web, elles arrivent directement dans la boîte de réception de TECHZEN.</p>
    <p><strong>Finalité :</strong> répondre aux demandes de contact et établir des devis. <strong>Responsable de traitement :</strong> {e(CONFIG['legal_name'])}. <strong>Destinataires :</strong> l'équipe TECHZEN uniquement ; aucune revente ni transmission à des tiers à des fins commerciales. <strong>Durée de conservation :</strong> à préciser par l'agence selon sa politique de conservation des courriels. <strong>Vos droits :</strong> pour consulter, corriger ou supprimer vos données, écrivez à <a href="mailto:{CONFIG['email']}">{e(CONFIG['email'])}</a>.</p>

    <h2>Cookies et mesure d'audience</h2>
    <p>Ce site n'utilise aucun cookie publicitaire et aucun traceur tiers. Si un outil de mesure d'audience est ajouté ultérieurement, sa configuration et les possibilités de refus devront être décrites ici, conformément à la réglementation applicable en Côte d'Ivoire.</p>

    <h2>Disponibilité et responsabilité</h2>
    <p>TECHZEN s'efforce de maintenir le site accessible et à jour, sans garantie d'absence d'interruption. Les informations publiées ont une valeur informative et peuvent être modifiées ; elles ne constituent pas une offre contractuelle.</p>

    <p class="prose__warning">Ce document est un modèle fourni avec la maquette du site. Faites-le compléter et valider avant la publication.</p>
  </div>
</section>"""
    return {
        "path": "mentions-legales.html",
        "file": "mentions-legales.html",
        "root": root,
        "title": "Mentions légales & confidentialité | TECHZEN",
        "description": "Mentions légales, hébergement, propriété intellectuelle et politique de confidentialité du site de l'agence digitale TECHZEN à Abidjan.",
        "body": body,
        "jsonld": [breadcrumb_schema(root, [("Accueil", ""), ("Mentions légales", "mentions-legales.html")])],
        "active": "",
    }


def not_found(root=""):
    body = f"""<section class="error-page">
  <div class="container error-page__inner">
    <p class="error-page__code">404</p>
    <h1>Cette page n'existe pas</h1>
    <p>Le lien est peut-être obsolète ou l'adresse comporte une erreur. Voici quelques points de départ.</p>
    <div class="error-page__actions">
      <a class="btn btn--primary" href="{root}index.html">Retour à l'accueil {icon('arrow')}</a>
      <a class="btn btn--outline" href="{root}services.html">Voir nos services</a>
    </div>
    <ul class="error-page__links">
      <li><a href="{root}a-propos.html">À propos de TECHZEN</a></li>
      <li><a href="{root}contact.html">Demander un devis</a></li>
      <li><a href="{root}mentions-legales.html">Mentions légales</a></li>
    </ul>
  </div>
</section>"""
    return {
        "path": "404.html",
        "file": "404.html",
        "root": root,
        "title": "Page introuvable (404) | TECHZEN",
        "description": "La page demandée est introuvable sur le site de TECHZEN. Retrouvez nos services et nos coordonnées depuis cette page.",
        "body": body,
        "jsonld": [],
        "active": "",
        "noindex": True,
        "body_class": "page-404",
    }
