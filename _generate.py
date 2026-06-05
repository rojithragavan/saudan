#!/usr/bin/env python3
"""
Generator für die Saudan-Plus-Webseite — mit echten Inhalten von saudan.ch.
"""
import os
ROOT = os.path.dirname(os.path.abspath(__file__))


def nav_html(active="", depth=0):
    p = "../" * depth
    home = p + "index.html"

    def acls(key):
        return ' class="is-active"' if active == key else ""

    return f"""<header class="nav" id="nav">
  <div class="nav__inner">
    <a href="{home}" class="nav__logo" aria-label="Saudan AG">
      <img src="{p}assets/img/logo.svg" alt="Saudan AG" class="logo-img" />
    </a>

    <nav class="nav__links" aria-label="Hauptnavigation">

      <div class="nav__item has-dropdown">
        <button class="nav__trigger" type="button" aria-expanded="false"{acls('leistungen')}>
          Leistungen
          <svg class="nav__chev" viewBox="0 0 24 24" width="12" height="12" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9l6 6 6-6"/></svg>
        </button>
        <div class="dropdown" role="menu">
          <div class="dropdown__grid dropdown__grid--leistungen">
            <a class="dropdown__item" href="{p}sanitaer/index.html">
              <div class="dropdown__icon" style="background-image:url('{p}assets/img/services/sanitaer.jpg')"></div>
              <div><strong>Sanitär</strong><span>Bäder, Küchen, Wasseraufbereitung</span></div>
            </a>
            <a class="dropdown__item" href="{p}heizung/index.html">
              <div class="dropdown__icon" style="background-image:url('{p}assets/img/services/heizung.jpg')"></div>
              <div><strong>Heizung</strong><span>Wärmepumpe, Solar, Pellet</span></div>
            </a>
            <a class="dropdown__item" href="{p}spenglerei/index.html">
              <div class="dropdown__icon" style="background-image:url('{p}assets/img/services/spenglerei.jpg')"></div>
              <div><strong>Spenglerei</strong><span>Falzdach, Bleche, Kupfer</span></div>
            </a>
            <a class="dropdown__item" href="{p}flachdach/index.html">
              <div class="dropdown__icon" style="background-image:url('{p}assets/img/services/flachdach.jpg')"></div>
              <div><strong>Flachdach</strong><span>Abdichtung, Begrünung</span></div>
            </a>
          </div>
          <div class="dropdown__footer">
            <a href="{p}kundendienst/index.html" class="dropdown__link">→ 24h Kundendienst · Pikett 079 350 62 44</a>
          </div>
        </div>
      </div>

      <div class="nav__item has-dropdown">
        <button class="nav__trigger" type="button" aria-expanded="false"{acls('unternehmen')}>
          Unternehmen
          <svg class="nav__chev" viewBox="0 0 24 24" width="12" height="12" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9l6 6 6-6"/></svg>
        </button>
        <div class="dropdown" role="menu">
          <div class="dropdown__grid dropdown__grid--list">
            <a class="dropdown__item-simple" href="{p}unternehmen/index.html"><strong>Über uns</strong><span>Familienbetrieb seit 1947</span></a>
            <a class="dropdown__item-simple" href="{p}team/index.html"><strong>Team</strong><span>19 Mitarbeitende & Lernende</span></a>
            <a class="dropdown__item-simple" href="{p}referenzen/index.html"><strong>Referenzen</strong><span>Projekte aus allen Gewerken</span></a>
            <a class="dropdown__item-simple" href="{p}aktuelles/index.html"><strong>Aktuelles</strong><span>News & Projekt-Updates</span></a>
          </div>
        </div>
      </div>

      <div class="nav__item has-dropdown">
        <button class="nav__trigger" type="button" aria-expanded="false"{acls('karriere')}>
          Karriere
          <span class="nav__badge">9</span>
          <svg class="nav__chev" viewBox="0 0 24 24" width="12" height="12" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9l6 6 6-6"/></svg>
        </button>
        <div class="dropdown" role="menu">
          <div class="dropdown__grid dropdown__grid--list">
            <a class="dropdown__item-simple" href="{p}offene-stellen/index.html"><strong>Offene Stellen <em class="dropdown__count">4</em></strong><span>Spengler, Polybauer, Sanitär- & Heizungsmonteure</span></a>
            <a class="dropdown__item-simple" href="{p}lehrstellen/index.html"><strong>Lehrstellen <em class="dropdown__count">5</em></strong><span>Sanitär, Heizung, Spenglerei, Polybauer, Gebäudetechnikplaner</span></a>
          </div>
        </div>
      </div>

      <a href="{p}kontakt/index.html" class="nav__link"{acls('kontakt')}>Kontakt</a>
    </nav>

    <a href="tel:+41326282222" class="btn btn--primary nav__cta">Offerte anfragen</a>
    <button class="nav__burger" id="navBurger" aria-label="Menü öffnen">
      <span></span><span></span><span></span>
    </button>
  </div>
</header>"""


def footer_html(depth=0):
    p = "../" * depth
    return f"""<footer class="footer">
  <div class="container footer__inner">
    <div class="footer__brand">
      <img src="{p}assets/img/logo.svg" alt="Saudan AG" class="logo-img logo-img--lg" />
      <p>Sanitär · Heizung · Spenglerei · Flachdach<br/>Gebäudetechnik aus einer Hand seit 1947.</p>
      <div class="socials">
        <a href="https://www.linkedin.com/company/saudan-ag/" target="_blank" rel="noopener" aria-label="LinkedIn"><svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor"><path d="M4.98 3.5C4.98 4.88 3.87 6 2.5 6S0 4.88 0 3.5 1.12 1 2.5 1s2.48 1.12 2.48 2.5zM.22 8h4.56v14H.22V8zM7.4 8h4.37v1.92h.06c.61-1.15 2.1-2.36 4.33-2.36 4.63 0 5.49 3.05 5.49 7.02V22h-4.56v-6.62c0-1.58-.03-3.61-2.2-3.61-2.2 0-2.54 1.72-2.54 3.5V22H7.4V8z"/></svg></a>
        <a href="https://www.instagram.com/saudan_ag/" target="_blank" rel="noopener" aria-label="Instagram"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="18" cy="6" r="1" fill="currentColor"/></svg></a>
        <a href="https://www.tiktok.com/@saudan_ag" target="_blank" rel="noopener" aria-label="TikTok"><svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor"><path d="M19.59 6.69a4.83 4.83 0 0 1-3.77-4.25V2h-3.45v13.67a2.89 2.89 0 0 1-5.2 1.74 2.89 2.89 0 0 1 2.31-4.64 2.93 2.93 0 0 1 .88.13V9.4a6.84 6.84 0 0 0-.88-.05A6.33 6.33 0 0 0 5.8 20.1a6.34 6.34 0 0 0 10.86-4.43v-7a8.16 8.16 0 0 0 4.77 1.52v-3.4a4.85 4.85 0 0 1-1.84-.1z"/></svg></a>
        <a href="https://www.facebook.com/SaudanAG/" target="_blank" rel="noopener" aria-label="Facebook"><svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor"><path d="M22 12a10 10 0 1 0-11.56 9.88v-6.99H7.9V12h2.54V9.8c0-2.51 1.49-3.89 3.78-3.89 1.1 0 2.24.2 2.24.2v2.46h-1.26c-1.24 0-1.63.77-1.63 1.56V12h2.77l-.44 2.89h-2.33v6.99A10 10 0 0 0 22 12z"/></svg></a>
      </div>
    </div>
    <div class="footer__col">
      <h5>Leistungen</h5>
      <a href="{p}sanitaer/index.html">Sanitär</a>
      <a href="{p}heizung/index.html">Heizung</a>
      <a href="{p}spenglerei/index.html">Spenglerei</a>
      <a href="{p}flachdach/index.html">Flachdach</a>
      <a href="{p}kundendienst/index.html">Kundendienst · 24h</a>
    </div>
    <div class="footer__col">
      <h5>Unternehmen</h5>
      <a href="{p}unternehmen/index.html">Über uns</a>
      <a href="{p}team/index.html">Team</a>
      <a href="{p}referenzen/index.html">Referenzen</a>
      <a href="{p}aktuelles/index.html">Aktuelles</a>
    </div>
    <div class="footer__col">
      <h5>Karriere</h5>
      <a href="{p}offene-stellen/index.html">Offene Stellen</a>
      <a href="{p}lehrstellen/index.html">Lehrstellen</a>
    </div>
    <div class="footer__col">
      <h5>Kontakt</h5>
      <a href="tel:+41326282222">+41 32 628 22 22</a>
      <a href="tel:+41793506244">Pikett: 079 350 62 44</a>
      <a href="mailto:info@saudan.ch">info@saudan.ch</a>
      <span>Hunnenweg 2<br/>4502 Solothurn</span>
    </div>
  </div>
  <div class="footer__bottom">
    <div class="container footer__bottom-inner">
      <span>© <span id="year"></span> Saudan AG · Alle Rechte vorbehalten · gegründet 1947</span>
      <div>
        <a href="{p}datenschutz/index.html">Datenschutz</a>
        <a href="{p}kontakt/index.html">Impressum</a>
      </div>
    </div>
  </div>
</footer>"""


def page_template(title, description, active, depth, main_content):
    p = "../" * depth
    return f"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{title} — Saudan AG</title>
<meta name="description" content="{description}" />
<link rel="stylesheet" href="{p}assets/css/main.css" />
<link rel="stylesheet" href="{p}assets/css/plus.css" />
<link rel="icon" type="image/svg+xml" href="{p}assets/img/logo.svg" />
</head>
<body>

<div class="cursor-ring" id="cursorRing" aria-hidden="true"></div>

{nav_html(active=active, depth=depth)}

<main>
{main_content}
</main>

{footer_html(depth=depth)}

<script src="{p}assets/js/main.js"></script>
<script src="{p}assets/js/plus.js"></script>
</body>
</html>
"""


def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"  ✓ {path}")


# ===== Service Page Template =====
def service_page(slug, num, hero_eyebrow, hero_title, hero_lead, intro_html,
                 services, contacts, depth=1):
    p = "../" * depth
    services_html = "\n".join(
        f"""        <article class="srv-item" data-srv="{i+1}">
          <span class="srv-item__num">{i+1:02d}</span>
          <h3>{s}</h3>
        </article>"""
        for i, s in enumerate(services)
    )

    if len(contacts) == 1:
        c = contacts[0]
        contacts_html = f"""<article class="contact-person-card contact-person-card--single">
        <div class="contact-person-card__photo"><img src="{p}assets/img/team/{c['photo']}" alt="{c['name']}"></div>
        <div class="contact-person-card__info">
          <h4>{c['name']}</h4>
          <p class="role">{c['role']}</p>
          <div class="contact-person-card__actions">
            <a href="tel:{c.get('phone_tel', '+41326282222')}">📞 {c.get('phone', '+41 32 628 22 22')}</a>
            <a href="mailto:info@saudan.ch">✉ info@saudan.ch</a>
          </div>
        </div>
      </article>"""
    else:
        cards = "\n".join(
            f"""      <article class="contact-person-card">
        <div class="contact-person-card__photo"><img src="{p}assets/img/team/{c['photo']}" alt="{c['name']}"></div>
        <div class="contact-person-card__info">
          <h4>{c['name']}</h4>
          <p class="role">{c['role']}</p>
        </div>
      </article>"""
            for c in contacts
        )
        contacts_html = f'<div class="contact-person-grid">\n{cards}\n    </div>'

    return f"""<section class="page-hero">
  <div class="container page-hero__inner">
    <div class="page-hero__content">
      <span class="eyebrow"><span class="dot"></span> {hero_eyebrow}</span>
      <h1 class="page-hero__title">{hero_title}</h1>
      <p class="page-hero__lead">{hero_lead}</p>
      <div class="page-hero__ctas">
        <a href="{p}kontakt/index.html" class="btn btn--primary btn--lg">Offerte anfragen</a>
        <a href="tel:+41326282222" class="btn btn--ghost btn--lg">📞 032 628 22 22</a>
      </div>
    </div>
    <div class="page-hero__visual">
      <img src="{p}assets/img/services/{slug}.jpg" alt="{hero_title}" />
    </div>
  </div>
</section>

<section class="section section--light">
  <div class="container narrow">
    <div class="prose reveal">
      {intro_html}
    </div>
  </div>
</section>

<section class="section section--gray">
  <div class="container">
    <div class="section__head reveal">
      <span class="eyebrow"><span class="dot"></span> Leistungen {num}</span>
      <h2 class="section__title">Unser <span class="accent">Leistungsspektrum.</span></h2>
    </div>
    <div class="srv-grid">
{services_html}
    </div>
  </div>
</section>

<section class="section section--light">
  <div class="container">
    <div class="section__head reveal">
      <span class="eyebrow"><span class="dot"></span> Ansprechpartner</span>
      <h2 class="section__title">Reden wir über dein <span class="accent">Projekt.</span></h2>
    </div>
    {contacts_html}
  </div>
</section>

<section class="section section--dark">
  <div class="container emergency-cta reveal">
    <div>
      <span class="eyebrow eyebrow--light"><span class="dot"></span> 24-Stunden-Service</span>
      <h2 class="section__title section__title--light">Notfall? Wir sind <span class="accent">365 Tage</span> erreichbar.</h2>
      <p class="section__lead section__lead--light">Pikettnummer für Reparaturen und Wartungen — auch nachts, am Wochenende und an Feiertagen.</p>
    </div>
    <a href="tel:+41793506244" class="btn btn--primary btn--lg">📞 079 350 62 44</a>
  </div>
</section>
"""


# ===== Build all pages =====
pages = {}

# === Startseite (unverändert vom letzten Gen — mit gleichem Hero) ===
home = """<section class="hero">
  <div class="container hero__inner">
    <div class="hero__content">
      <span class="hero__badge reveal"><span class="dot"></span> Solothurn · Gegründet 1947</span>
      <h1 class="hero__title reveal">
        Handwerk mit
        <span class="accent">Herzblut</span> und Präzision.
      </h1>
      <p class="hero__lead reveal">
        Sanitär, Heizung, Spenglerei und Flachdach — Gebäudetechnik aus einer Hand. Über 75 Jahre Erfahrung,
        2'500 realisierte Projekte und ein Team von 40 Spezialisten.
      </p>
      <div class="hero__ctas reveal">
        <a href="kontakt/index.html" class="btn btn--primary btn--lg">Projekt besprechen</a>
        <a href="#leistungen" class="btn btn--ghost btn--lg">Leistungen ansehen</a>
      </div>
    </div>
    <div class="hero__visual reveal">
      <div class="hero__video">
        <video autoplay muted loop playsinline preload="metadata">
          <source src="assets/video/spotlight-flachdach-sven.mp4" type="video/mp4">
        </video>
        <div class="hero__video-badge"><strong>Saudan AG</strong><span>Sven · Flachdach-Team</span></div>
      </div>
    </div>
  </div>
  <div class="container hero__stats-wrap">
    <div class="hero__stats reveal">
      <div class="stat"><div class="stat__num" data-count="75">0</div><div class="stat__label">Jahre Erfahrung</div></div>
      <div class="stat"><div class="stat__num" data-count="2500">0</div><div class="stat__label">Realisierte Projekte</div></div>
      <div class="stat"><div class="stat__num" data-count="40">0</div><div class="stat__label">Spezialisten</div></div>
      <div class="stat"><div class="stat__num" data-count="4">0</div><div class="stat__label">Gewerke</div></div>
    </div>
  </div>
</section>

<section id="leistungen" class="section section--light">
  <div class="container">
    <div class="section__head reveal">
      <span class="eyebrow"><span class="dot"></span> Leistungen</span>
      <h2 class="section__title">Vier Gewerke. <span class="accent">Ein Partner.</span></h2>
      <p class="section__lead">Von der Planung bis zur Wartung — wir begleiten Sie über den gesamten Lebenszyklus Ihres Gebäudes.</p>
    </div>
    <div class="leistung-cards">
      <a class="leistung-card" href="sanitaer/index.html">
        <div class="leistung-card__media"><img src="assets/img/services/sanitaer.jpg" alt="Sanitär" loading="lazy"></div>
        <div class="leistung-card__body"><span class="leistung-card__num">01</span><h3>Sanitär</h3><p>Für die Freude am Wasser — Bäder, Küchen, Wasseraufbereitung und Industriebau.</p><span class="leistung-card__arrow">Mehr erfahren →</span></div>
      </a>
      <a class="leistung-card" href="heizung/index.html">
        <div class="leistung-card__media"><img src="assets/img/services/heizung.jpg" alt="Heizung" loading="lazy"></div>
        <div class="leistung-card__body"><span class="leistung-card__num">02</span><h3>Heizung</h3><p>Effizient heizen — Wärmepumpen, Pellet, Solar, Photovoltaik und mehr.</p><span class="leistung-card__arrow">Mehr erfahren →</span></div>
      </a>
      <a class="leistung-card" href="spenglerei/index.html">
        <div class="leistung-card__media"><img src="assets/img/services/spenglerei.jpg" alt="Spenglerei" loading="lazy"></div>
        <div class="leistung-card__body"><span class="leistung-card__num">03</span><h3>Spenglerei</h3><p>Bauspenglerei als Kunsthandwerk — Bleche, Rinnen, Falzdächer, Blitzschutz.</p><span class="leistung-card__arrow">Mehr erfahren →</span></div>
      </a>
      <a class="leistung-card" href="flachdach/index.html">
        <div class="leistung-card__media"><img src="assets/img/services/flachdach.jpg" alt="Flachdach" loading="lazy"></div>
        <div class="leistung-card__body"><span class="leistung-card__num">04</span><h3>Flachdach</h3><p>Das Dach als Fundament — Abdichtung, Sanierung und Begrünung.</p><span class="leistung-card__arrow">Mehr erfahren →</span></div>
      </a>
    </div>
  </div>
</section>

<section class="section section--gray">
  <div class="container">
    <div class="section__head reveal">
      <span class="eyebrow"><span class="dot"></span> Referenzen</span>
      <h2 class="section__title">Projekte, die <span class="accent">Bestand</span> haben.</h2>
      <p class="section__lead">Eine Auswahl unserer jüngsten Arbeiten in der Region Solothurn.</p>
    </div>
    <div class="ref-feature">
      <a class="ref-feature__card" href="referenzen/index.html">
        <div class="ref-feature__media"><img src="assets/img/references/hofgarten-1.jpg" alt="Hofgarten Bellach" loading="lazy"></div>
        <div class="ref-feature__body"><span class="ref-feature__tag">2024 · PV-Anlagen</span><h3>Zentrum Hofgarten Bellach</h3></div>
      </a>
      <a class="ref-feature__card" href="referenzen/index.html">
        <div class="ref-feature__media"><img src="assets/img/references/kurhaus-1.jpg" alt="Kurhaus Weissenstein" loading="lazy"></div>
        <div class="ref-feature__body"><span class="ref-feature__tag">2019 · Alle Gewerke</span><h3>Kurhaus Weissenstein</h3></div>
      </a>
      <a class="ref-feature__card" href="referenzen/index.html">
        <div class="ref-feature__media"><img src="assets/img/references/buergerspital-1.jpg" alt="Bürgerspital Solothurn" loading="lazy"></div>
        <div class="ref-feature__body"><span class="ref-feature__tag">2016-2020 · Sanitär</span><h3>Bürgerspital Solothurn</h3></div>
      </a>
    </div>
    <div class="section-cta reveal">
      <a href="referenzen/index.html" class="btn btn--ghost btn--lg">Alle Referenzen ansehen</a>
    </div>
  </div>
</section>

<section class="section section--dark">
  <div class="container two-col-flat reveal">
    <div>
      <span class="eyebrow eyebrow--light"><span class="dot"></span> Karriere</span>
      <h2 class="section__title section__title--light">Werde Teil unseres <span class="accent">Teams.</span></h2>
      <p class="section__lead section__lead--light">4 Stellen + 5 Lehrstellen 2024 — vom Lernenden bis zur Projektleitung.</p>
      <div class="contact-direct">
        <a href="offene-stellen/index.html" class="btn btn--primary btn--lg">Offene Stellen</a>
        <a href="lehrstellen/index.html" class="btn btn--ghost btn--lg btn--ghost-light">Lehrstellen</a>
      </div>
    </div>
    <div class="career-stats">
      <div><strong>40+</strong><span>Mitarbeitende</span></div>
      <div><strong>15</strong><span>Lernende</span></div>
      <div><strong>1947</strong><span>gegründet</span></div>
    </div>
  </div>
</section>
"""
pages["index.html"] = ("Saudan AG", "Sanitär, Heizung, Spenglerei und Flachdach aus einer Hand. Familienbetrieb in Solothurn seit 1947.", "home", 0, home)

# === Sanitär ===
pages["sanitaer/index.html"] = ("Sanitär",
    "Sanitär in Solothurn: Bäder, Küchen, Wasseraufbereitung, Industriebau. Saudan AG seit 1947.",
    "leistungen", 1,
    service_page("sanitaer", "01", "Leistung 01", 'Sanitär — für die Freude am <span class="accent">Wasser.</span>',
        "Wellness tut gut – jeden Tag. Wasser ist die Quelle für Lebensfreude, Vitalität und Gesundheit. Wir schaffen Ihren privaten Wellnessbereich, in dem Sie sich wohlfühlen.",
        """<p>Mit modernen Technologien und durchdachten Lichtkonzepten setzen wir Ihre Ideen um — vom kleinen Badumbau bis zum Industriebau. Unsere Spezialisten beraten, planen und installieren auf höchstem Niveau.</p>
<p>Für Reparaturen und Wartungen sind wir 24 Stunden erreichbar.</p>""",
        ["Planung", "Badezimmer & Küchen", "Badezimmerumbau", "Umbau & Sanierung Sanitäranlagen",
         "Enthärtanlagen", "Regennutzungsanlagen", "Wasserwärmer mit Solaranlagen",
         "Gas-Installationen", "Druckluftleitungen", "Industriebau"],
        [{"name": "Davide Vietri", "role": "Abteilungsleiter Sanitär", "photo": "davide.jpg"},
         {"name": "Dirk Möller", "role": "Projektleiter Sanitär", "photo": "dirk.jpg"},
         {"name": "Jan Hänzi", "role": "Projektleiter Sanitär", "photo": "jan.jpg"}],
        depth=1))

# === Heizung ===
pages["heizung/index.html"] = ("Heizung",
    "Heizung in Solothurn: Wärmepumpen, Pellet, Solar, Photovoltaik. Heizungssanierung mit Förderbeitrag.",
    "leistungen", 1,
    service_page("heizung", "02", "Leistung 02", 'Heizung — effizient, nachhaltig, <span class="accent">zukunftssicher.</span>',
        "Moderne Heizungssysteme senken Energiekosten, erhöhen den Wohnkomfort und sind umweltfreundlich. Wir sind Ihr erfahrener Partner für Neubauten, Umbauten und Sanierungen.",
        """<p>Wir planen und installieren Wärmepumpen, Pellet- und Holzheizungen, Gas- und Ölheizungen sowie Fernwärmeanschlüsse. Thermische Solaranlagen lassen sich gezielt zur Warmwasseraufbereitung oder Heizungsunterstützung integrieren.</p>
<p>Auch Photovoltaik gehört zu unseren Stärken: Strom aus Sonnenenergie — effizient, wirtschaftlich und zukunftssicher. Wir beraten zur passenden Lösung und kümmern uns um die Antragstellung von Förderbeiträgen.</p>""",
        ["Beratung & Planung", "Neue Heizungsanlagen", "Heizungssanierungen", "Wärmepumpen-Systeme",
         "Erneuerung Öl- & Gasheizungen", "Holz- & Pelletheizungen", "Fernwärmeanschlüsse",
         "Heizungsverteilung", "Photovoltaik-Anlagen", "24h-Service"],
        [{"name": "Rashen Wälchli", "role": "Projektleiter Sanitär / Heizung", "photo": "rashen.jpg"}],
        depth=1))

# === Spenglerei ===
pages["spenglerei/index.html"] = ("Spenglerei",
    "Spenglerei in Solothurn: Kamineinfassungen, Bleche, Falzdächer, Dachrinnen, Blitzschutzanlagen.",
    "leistungen", 1,
    service_page("spenglerei", "03", "Leistung 03", 'Spenglerei — kunsthandwerkliches <span class="accent">Metier.</span>',
        "Die Bauspenglerei ist ursprünglich ein kunsthandwerkliches Metier. Mit Sorgfalt bearbeiten wir Bleche und fertigen Verkleidungen, Dachränder, Rinnen, Ablaufrohre sowie komplexe Falzdächer an.",
        """<p>Jedes Projekt ist anders — und genau das macht den Reiz aus. Vom denkmalgeschützten Kupferzapfen bis zur modernen Aluminium-Fassade beherrschen wir alle gängigen Materialien und Techniken.</p>
<p>Eigene Werkstatt heisst kurze Wege, präzise Massarbeit und volle Qualitätskontrolle. Reparaturen und Wartungen erledigen wir auch im 24h-Service.</p>""",
        ["Planung", "Kamineinfassungen", "Lukarnen", "Bleche auf Mass", "Dachrinnen",
         "Ablaufrohre", "Falzdächer", "Zierelemente", "Blitzschutzanlagen", "24h-Service"],
        [{"name": "Daniel Gräf", "role": "Projektleiter Spenglerei / Flachdach",
          "photo": "daniel.jpg", "phone": "+41 32 628 22 26", "phone_tel": "+41326282226"}],
        depth=1))

# === Flachdach ===
pages["flachdach/index.html"] = ("Flachdach",
    "Flachdach & Dachbegrünung in Solothurn: Bitumen, Kunststoff, Abdichtung, Sanierung.",
    "leistungen", 1,
    service_page("flachdach", "04", "Leistung 04", 'Flachdach — das Dach als <span class="accent">Fundament.</span>',
        "Ein Dach schützt vor Witterung. Die richtigen Materialien halten Wind, Wetter und Kälte zuverlässig ab. Wir arbeiten mit hochwertigen Materialien nach aktuellem Stand der Technik.",
        """<p>Je nach klimatischen Bedingungen und Gebäudenutzung setzen wir die passenden Techniken ein. Undichte Stellen lokalisieren wir mittels Stromflussmessungen und dichten sie zuverlässig ab.</p>
<p>Dachsanierungen mit bituminöser Abdichtung oder Kunststofffolien gehören zu unseren Kernkompetenzen. Auch heikle Probleme bei Neu- und Umbauten lösen wir durch langjährige Praxiserfahrung wirkungsvoll und effizient — und auf Wunsch mit extensiver Begrünung.</p>""",
        ["Planung", "Kunststoffblachen", "Bitumenbahnen", "Kunststoffabdichtungen",
         "Polymerbitumenabdichtungen", "Extensive Begrünungen", "Leckortung Stromflussmessung",
         "Dachsanierungen", "PV-Vorbereitung", "24h-Service"],
        [{"name": "Sven Wild", "role": "Projektleiter Spenglerei / Flachdach", "photo": "sven.jpg"}],
        depth=1))

# === Unternehmen ===
pages["unternehmen/index.html"] = ("Unternehmen",
    "Saudan AG Gebäudetechnik — etabliertes Unternehmen für Gebäudetechnik und Gebäudehüllen in der Region Solothurn seit 1947.",
    "unternehmen", 1,
    f"""<section class="page-hero">
  <div class="container page-hero__inner">
    <div class="page-hero__content">
      <span class="eyebrow"><span class="dot"></span> Unternehmen</span>
      <h1 class="page-hero__title">Gebäudetechnik aus <span class="accent">einer Hand</span> — seit 1947.</h1>
      <p class="page-hero__lead">Saudan AG Gebäudetechnik ist ein etabliertes Unternehmen für Gebäudetechnik und Gebäudehüllen in der Region Solothurn.</p>
      <div class="page-hero__ctas">
        <a href="../team/" class="btn btn--primary btn--lg">Unser Team</a>
        <a href="../referenzen/" class="btn btn--ghost btn--lg">Referenzen</a>
      </div>
    </div>
    <div class="page-hero__visual">
      <img src="../assets/img/brand/saudan-sign.jpg" alt="Saudan AG" />
    </div>
  </div>
</section>

<section class="section section--light">
  <div class="container narrow">
    <div class="quote-pullout reveal">
      „Kundenzufriedenheit ist für uns kein Versprechen, sondern der <em>Massstab</em> für unsere tägliche Arbeit."
      <cite>— Geschäftsleitung Saudan AG</cite>
    </div>
  </div>
</section>

<section class="section section--gray">
  <div class="container">
    <div class="section__head reveal">
      <span class="eyebrow"><span class="dot"></span> Was wir tun</span>
      <h2 class="section__title">Vier Disziplinen, <span class="accent">ein Anspruch.</span></h2>
      <p class="section__lead">Wir stehen für durchdachte Lösungen, hohe Ausführungsqualität und partnerschaftliche Zusammenarbeit. Vom Neubau über den Umbau bis zur Sanierung.</p>
    </div>
    <div class="discipline-grid">
      <a href="../sanitaer/" class="discipline-tile"><span class="discipline-tile__num">01</span><h3>Sanitär</h3><p>Bäder, Küchen, Wasseraufbereitung, Industriebau</p></a>
      <a href="../heizung/" class="discipline-tile"><span class="discipline-tile__num">02</span><h3>Heizung & Lüftung</h3><p>Wärmepumpe, Solar, Pellet, Photovoltaik</p></a>
      <a href="../spenglerei/" class="discipline-tile"><span class="discipline-tile__num">03</span><h3>Spenglerei / Flachdach</h3><p>Bauspenglerei, Abdichtung, Begrünung</p></a>
      <a href="../kundendienst/" class="discipline-tile"><span class="discipline-tile__num">04</span><h3>Service · 24h Pikett</h3><p>Reparaturen, Wartungen, Notfälle</p></a>
    </div>
  </div>
</section>

<section class="section section--light">
  <div class="container">
    <div class="section__head reveal">
      <span class="eyebrow"><span class="dot"></span> Zahlen</span>
      <h2 class="section__title">Was uns <span class="accent">ausmacht.</span></h2>
    </div>
    <div class="big-stats">
      <div><strong>1947</strong><span>Gründungsjahr</span></div>
      <div><strong>78+</strong><span>Jahre Erfahrung</span></div>
      <div><strong>40+</strong><span>Mitarbeitende</span></div>
      <div><strong>15</strong><span>Lernende</span></div>
      <div><strong>4</strong><span>Gewerke</span></div>
      <div><strong>24h</strong><span>Pikettdienst</span></div>
    </div>
  </div>
</section>

<section class="section section--dark">
  <div class="container narrow center reveal">
    <span class="eyebrow eyebrow--light"><span class="dot"></span> Geschäftsführung</span>
    <h2 class="section__title section__title--light">Geführt mit <span class="accent">Erfahrung.</span></h2>
    <div class="leader-card">
      <img src="../assets/img/team/heiner.jpg" alt="Heiner Stähli">
      <div>
        <h3>Heiner Stähli</h3>
        <p>Geschäftsführer · Verwaltungsrat</p>
      </div>
    </div>
    <div class="contact-direct" style="justify-content:center;margin-top:32px">
      <a href="../kontakt/" class="btn btn--primary btn--lg">Kontakt aufnehmen</a>
    </div>
  </div>
</section>""")

# === Team ===
team_html = f"""<section class="page-hero">
  <div class="container page-hero__inner">
    <div class="page-hero__content">
      <span class="eyebrow"><span class="dot"></span> Team</span>
      <h1 class="page-hero__title">Die Menschen hinter <span class="accent">Saudan.</span></h1>
      <p class="page-hero__lead">40+ Spezialistinnen und Spezialisten in Solothurn — vom Lernenden bis zur Geschäftsführung. Wir bilden seit Generationen aus und legen Wert auf langfristige Zusammenarbeit.</p>
    </div>
    <div class="page-hero__visual"><img src="../assets/img/brand/planning-detail.jpg" alt="Saudan Team" /></div>
  </div>
</section>

<section class="section section--light">
  <div class="container">
    <div class="team-filter reveal" id="teamFilter">
      <button class="chip is-active" data-filter="all"><span>Alle</span> <em>19</em></button>
      <button class="chip" data-filter="leitung"><span>Leitung & VR</span> <em>4</em></button>
      <button class="chip" data-filter="technik"><span>Technik</span> <em>8</em></button>
      <button class="chip" data-filter="service"><span>Service</span> <em>5</em></button>
      <button class="chip" data-filter="admin"><span>Admin</span> <em>3</em></button>
      <button class="chip" data-filter="lehrling"><span>Lehrlinge</span> <em>2</em></button>
    </div>

    <div class="team-mosaic reveal" id="teamMosaic">
      <article class="member" data-dept="leitung"><div class="member__avatar"><img src="../assets/img/team/heiner.jpg" alt="Heiner Stähli"></div><h4>Heiner Stähli</h4><p>Geschäftsführer</p></article>
      <article class="member" data-dept="leitung"><div class="member__avatar"><img src="../assets/img/team/stefan.png" alt="Stefan Blaser"></div><h4>Stefan Blaser</h4><p>VR-Präsident</p></article>
      <article class="member" data-dept="leitung"><div class="member__avatar"><img src="../assets/img/team/roger.jpg" alt="Roger Saudan"></div><h4>Roger Saudan</h4><p>Verwaltungsrat</p></article>
      <article class="member" data-dept="admin"><div class="member__avatar"><img src="../assets/img/team/claudia.jpg" alt="Claudia Werthmüller"></div><h4>Claudia Werthmüller</h4><p>Leiterin Administration / HR</p></article>
      <article class="member" data-dept="admin"><div class="member__avatar"><img src="../assets/img/team/sara.jpg" alt="Sara Kojić"></div><h4>Sara Kojić</h4><p>Administration / Rechnungswesen</p></article>
      <article class="member" data-dept="admin lehrling"><div class="member__avatar"><img src="../assets/img/team/avelina.jpg" alt="Avelina Furrer"><span class="member__badge">Lehrling</span></div><h4>Avelina Furrer</h4><p>KV-Lehrling · 1. Lehrjahr</p></article>
      <article class="member" data-dept="technik"><div class="member__avatar"><img src="../assets/img/team/davide.jpg" alt="Davide Vietri"></div><h4>Davide Vietri</h4><p>Abteilungsleiter Sanitär</p></article>
      <article class="member" data-dept="technik"><div class="member__avatar"><img src="../assets/img/team/dirk.jpg" alt="Dirk Möller"></div><h4>Dirk Möller</h4><p>Projektleiter Sanitär</p></article>
      <article class="member" data-dept="technik"><div class="member__avatar"><img src="../assets/img/team/jan.jpg" alt="Jan Hänzi"></div><h4>Jan Hänzi</h4><p>Projektleiter Sanitär</p></article>
      <article class="member" data-dept="technik"><div class="member__avatar"><img src="../assets/img/team/rashen.jpg" alt="Rashen Wälchli"></div><h4>Rashen Wälchli</h4><p>Projektleiter Sanitär / Heizung</p></article>
      <article class="member" data-dept="technik"><div class="member__avatar"><img src="../assets/img/team/sven.jpg" alt="Sven Wild"></div><h4>Sven Wild</h4><p>Projektleiter Spenglerei / Flachdach</p></article>
      <article class="member" data-dept="technik"><div class="member__avatar"><img src="../assets/img/team/sascha.jpg" alt="Sascha Rieder"></div><h4>Sascha Rieder</h4><p>Projektleiter Spenglerei / Flachdach</p></article>
      <article class="member" data-dept="technik"><div class="member__avatar"><img src="../assets/img/team/daniel.jpg" alt="Daniel Gräf"></div><h4>Daniel Gräf</h4><p>Projektleiter Spenglerei / Flachdach</p></article>
      <article class="member" data-dept="technik lehrling"><div class="member__avatar"><img src="../assets/img/team/enes.jpg" alt="Enes Yasaryildiz"><span class="member__badge">Lehrling</span></div><h4>Enes Yasaryildiz</h4><p>Gebäudetechnikplaner · 2. LJ</p></article>
      <article class="member" data-dept="service"><div class="member__avatar"><img src="../assets/img/team/eduard.jpg" alt="Eduard Riesen"></div><h4>Eduard Riesen</h4><p>Werkstattleiter / Logistiker</p></article>
      <article class="member" data-dept="service"><div class="member__avatar"><img src="../assets/img/team/aleksandar.jpg" alt="Aleksandar Gasic"></div><h4>Aleksandar Gasic</h4><p>Servicemonteur</p></article>
      <article class="member" data-dept="service"><div class="member__avatar"><img src="../assets/img/team/pietro.jpg" alt="Pietro Semeraro"></div><h4>Pietro Semeraro</h4><p>Servicemonteur</p></article>
      <article class="member" data-dept="service"><div class="member__avatar"><img src="../assets/img/team/bujar.jpg" alt="Bujar Sulemani"></div><h4>Bujar Sulemani</h4><p>Servicemonteur</p></article>
      <article class="member" data-dept="service"><div class="member__avatar"><img src="../assets/img/team/tobias.jpg" alt="Tobias Vogt"></div><h4>Tobias Vogt</h4><p>Servicemonteur Sanitär</p></article>
    </div>
  </div>
</section>

<section class="section section--dark">
  <div class="container narrow center reveal">
    <span class="eyebrow eyebrow--light"><span class="dot"></span> Werde Teil davon</span>
    <h2 class="section__title section__title--light">Lust auf <span class="accent">Qualitätsarbeit</span>?</h2>
    <p class="section__lead section__lead--light">Wir suchen laufend Fachkräfte und bieten attraktive Lehrstellen in allen vier Gewerken.</p>
    <div class="contact-direct" style="justify-content:center">
      <a href="../offene-stellen/" class="btn btn--primary btn--lg">Offene Stellen</a>
      <a href="../lehrstellen/" class="btn btn--ghost btn--lg btn--ghost-light">Lehrstellen</a>
    </div>
  </div>
</section>"""
pages["team/index.html"] = ("Team", "Das Saudan-Team: 40+ Mitarbeitende und 15 Lernende in Solothurn.", "team", 1, team_html)

# === Referenzen — bleibt mit echten Projekten + Slider ===
def ref_card(slug, title, tag, location, year, n=3):
    imgs = ''.join(f'<img class="ref-card-plus__img{" is-active" if i==1 else ""}" src="../assets/img/references/{slug}-{i}.jpg" alt="{title} {i}" loading="lazy">' for i in range(1, n+1))
    dots = ''.join(f'<span class="ref-card-plus__dot{" is-active" if i==0 else ""}"></span>' for i in range(n))
    return f"""<article class="ref-card-plus" data-ref-slider>
  <div class="ref-card-plus__media">
    {imgs}
    <button class="ref-card-plus__nav ref-card-plus__nav--prev" aria-label="Vorheriges Bild">‹</button>
    <button class="ref-card-plus__nav ref-card-plus__nav--next" aria-label="Nächstes Bild">›</button>
    <div class="ref-card-plus__dots">{dots}</div>
    <span class="ref-card-plus__tag">{tag}</span>
  </div>
  <div class="ref-card-plus__body"><h3>{title}</h3><span class="ref-card-plus__meta">{year} · {location}</span></div>
</article>"""

ref_html = f"""<section class="page-hero">
  <div class="container page-hero__inner">
    <div class="page-hero__content">
      <span class="eyebrow"><span class="dot"></span> Referenzen</span>
      <h1 class="page-hero__title">Projekte, die <span class="accent">Bestand</span> haben.</h1>
      <p class="page-hero__lead">Realisierte Projekte aus den letzten Jahren — Wohnbau, Gewerbe, öffentliche Bauten.</p>
    </div>
    <div class="page-hero__visual"><img src="../assets/img/references/kurhaus-1.jpg" alt="Referenzen" /></div>
  </div>
</section>

<section class="section section--light">
  <div class="container">
    <div class="ref-filter reveal">
      <button class="chip is-active" data-filter="all">Alle</button>
      <button class="chip" data-filter="sanitaer">Sanitär</button>
      <button class="chip" data-filter="heizung">Heizung</button>
      <button class="chip" data-filter="spenglerei">Spenglerei</button>
      <button class="chip" data-filter="flachdach">Flachdach</button>
      <button class="chip" data-filter="pv">PV-Anlagen</button>
    </div>
    <div class="ref-grid-plus" id="refGrid">
      {ref_card("hofgarten", "Zentrum Hofgarten", "PV-Anlagen", "Bellach", "2024")}
      {ref_card("moosseedorf", "Neubau EFH Moosseedorf", "Heizung · Sanitär", "Moosseedorf", "2020")}
      {ref_card("buergerspital", "Bürgerspital Solothurn", "Sanitär", "Solothurn", "2016–2020", n=4)}
      {ref_card("kurhaus", "Kurhaus Weissenstein", "Alle Gewerke", "Oberdorf", "2018–2019")}
      {ref_card("bettlach", "EFH Bettlach", "Alle Gewerke", "Bettlach", "2018–2019")}
      {ref_card("oberdorf", "Wärmeverbund Oberdorf", "Heizung · Sanitär", "Oberdorf", "2018", n=4)}
    </div>
  </div>
</section>"""
pages["referenzen/index.html"] = ("Referenzen", "Saudan AG Referenzen: realisierte Projekte aus den letzten Jahren.", "referenzen", 1, ref_html)

# === Kontakt ===
pages["kontakt/index.html"] = ("Kontakt", "Saudan AG: Hunnenweg 2, 4502 Solothurn. Telefon 032 628 22 22 · Pikett 079 350 62 44.", "kontakt", 1, f"""<section class="page-hero">
  <div class="container page-hero__inner">
    <div class="page-hero__content">
      <span class="eyebrow"><span class="dot"></span> Kontakt</span>
      <h1 class="page-hero__title">Den ersten Kontakt <span class="accent">vergisst</span> man nie.</h1>
      <p class="page-hero__lead">Wir freuen uns auf deinen Anruf, deine Mail oder dein Anliegen. Wir melden uns innerhalb eines Arbeitstages zurück.</p>
      <div class="page-hero__ctas">
        <a href="tel:+41326282222" class="btn btn--primary btn--lg">📞 032 628 22 22</a>
        <a href="tel:+41793506244" class="btn btn--ghost btn--lg">⚡ 24h Pikett: 079 350 62 44</a>
      </div>
    </div>
    <div class="page-hero__visual"><img src="../assets/img/brand/saudan-sign.jpg" alt="Saudan AG Solothurn" /></div>
  </div>
</section>

<section class="section section--light">
  <div class="container two-col-flat">
    <div class="reveal">
      <h2 class="section__title">Direkt <span class="accent">erreichbar.</span></h2>
      <div class="contact-block">
        <div class="contact-block__row"><strong>Telefon</strong><a href="tel:+41326282222">032 628 22 22</a></div>
        <div class="contact-block__row"><strong>Pikett 24h</strong><a href="tel:+41793506244">079 350 62 44</a></div>
        <div class="contact-block__row"><strong>E-Mail</strong><a href="mailto:info@saudan.ch">info@saudan.ch</a></div>
        <div class="contact-block__row"><strong>Adresse</strong><span>Hunnenweg 2, Postfach<br>4502 Solothurn</span></div>
        <div class="contact-block__row"><strong>Öffnungszeiten</strong><span>Mo – Fr 07:30 – 12:00 / 13:30 – 17:00</span></div>
      </div>
    </div>
    <div class="reveal">
      <form class="contact-form" id="contactForm">
        <label><span>Name *</span><input type="text" name="name" required autocomplete="name" /></label>
        <div class="form-row">
          <label><span>E-Mail *</span><input type="email" name="email" required autocomplete="email" /></label>
          <label><span>Telefon</span><input type="tel" name="phone" autocomplete="tel" /></label>
        </div>
        <label><span>Anfrage betrifft</span>
          <select name="topic">
            <option>Sanitär</option><option>Heizung</option><option>Spenglerei</option>
            <option>Flachdach</option><option>Kundendienst / Reparatur</option><option>Andere Anfrage</option>
          </select>
        </label>
        <label><span>Ihre Nachricht *</span><textarea name="message" rows="5" required></textarea></label>
        <label class="contact-form__check"><input type="checkbox" required /> Ich akzeptiere die Datenschutzerklärung.</label>
        <button type="submit" class="btn btn--primary btn--lg btn--block">Nachricht senden</button>
      </form>
    </div>
  </div>
</section>

<section class="section section--gray">
  <div class="container">
    <div class="section__head reveal">
      <span class="eyebrow"><span class="dot"></span> Standort</span>
      <h2 class="section__title">So <span class="accent">finden</span> Sie uns.</h2>
    </div>
    <div class="map-frame reveal">
      <iframe src="https://www.openstreetmap.org/export/embed.html?bbox=7.523%2C47.222%2C7.553%2C47.235&amp;layer=mapnik&amp;marker=47.2287%2C7.5379" title="Saudan AG Standort" loading="lazy"></iframe>
    </div>
  </div>
</section>""")

# === Offene Stellen ===
job_card_simple = lambda dept, title, desc: f"""<article class="job-card-plus" data-dept="{dept}">
  <span class="job-card-plus__tag">{dept.title()}</span>
  <h3>{title}</h3>
  <p>{desc}</p>
  <ul><li>📍 Solothurn</li><li>⏱ Sofort</li><li>💼 Vollzeit</li></ul>
  <a href="../bewerbung.html" class="btn btn--primary">Jetzt bewerben</a>
</article>"""

stellen_html = f"""<section class="page-hero">
  <div class="container page-hero__inner">
    <div class="page-hero__content">
      <span class="eyebrow"><span class="dot"></span> Offene Stellen</span>
      <h1 class="page-hero__title">Werde Teil unseres <span class="accent">Teams.</span></h1>
      <p class="page-hero__lead">Wir suchen Profis mit Interesse am Handwerk, Zuverlässigkeit und Teamgeist. Saubere Arbeit, auf die man stolz sein kann.</p>
      <div class="page-hero__ctas">
        <a href="../bewerbung.html" class="btn btn--primary btn--lg">Bewerbungs-Funnel</a>
        <a href="tel:+41798473857" class="btn btn--ghost btn--lg">📞 Direkt: 079 847 38 57</a>
      </div>
    </div>
    <div class="page-hero__visual"><img src="../assets/img/brand/planning-team.jpg" alt="Saudan Team" /></div>
  </div>
</section>

<section class="section section--light">
  <div class="container">
    <div class="section__head reveal">
      <span class="eyebrow"><span class="dot"></span> 4 Positionen</span>
      <h2 class="section__title">Wir <span class="accent">suchen.</span></h2>
    </div>
    <div class="job-grid-plus">
      {job_card_simple("spenglerei", "Spengler EFZ", "Du bearbeitest Bleche mit Sorgfalt — Verkleidungen, Dachränder, Rinnen, Falzdächer. Massarbeit in der Werkstatt und auf dem Bau.")}
      {job_card_simple("flachdach", "Abdichter / Polybauer EFZ", "Du sicherst Flachdächer mit Bitumen, Kunststoff und extensiver Begrünung. Höhentauglich, sorgfältig.")}
      {job_card_simple("sanitaer", "Sanitärmonteur EFZ", "Du baust Bäder, Küchen und Wasseraufbereitungsanlagen — von der EFH-Sanierung bis zum Industriebau.")}
      {job_card_simple("heizung", "Heizungsmonteur EFZ", "Du installierst Wärmepumpen, Solar und Hybridsysteme — die Heizungen von morgen.")}
    </div>
  </div>
</section>

<section class="section section--gray">
  <div class="container">
    <div class="section__head reveal">
      <span class="eyebrow"><span class="dot"></span> Was zählt</span>
      <h2 class="section__title">Drei Dinge, die <span class="accent">wichtig</span> sind.</h2>
    </div>
    <div class="big-stats">
      <div><strong>🛠️</strong><span>Interesse am Handwerk</span></div>
      <div><strong>🤝</strong><span>Zuverlässigkeit & Teamgeist</span></div>
      <div><strong>✨</strong><span>Saubere Arbeit</span></div>
    </div>
  </div>
</section>

<section class="section section--dark">
  <div class="container two-col-flat reveal">
    <div>
      <span class="eyebrow eyebrow--light"><span class="dot"></span> Direkt-Kontakt</span>
      <h2 class="section__title section__title--light">Frag <span class="accent">Heiner</span> direkt.</h2>
      <p class="section__lead section__lead--light">Heiner Stähli, Geschäftsführer. Persönlicher Kontakt für Bewerber:</p>
      <div class="contact-direct">
        <a href="tel:+41798473857" class="btn btn--primary btn--lg">📞 079 847 38 57</a>
        <a href="../bewerbung.html" class="btn btn--ghost btn--lg btn--ghost-light">Funnel-Bewerbung</a>
      </div>
    </div>
    <div class="leader-card">
      <img src="../assets/img/team/heiner.jpg" alt="Heiner Stähli">
      <div><h3>Heiner Stähli</h3><p>Geschäftsführer</p></div>
    </div>
  </div>
</section>"""
pages["offene-stellen/index.html"] = ("Offene Stellen", "Spengler, Abdichter, Sanitär- und Heizungsmonteure bei Saudan AG.", "karriere", 1, stellen_html)

# === Lehrstellen ===
lehr_html = f"""<section class="page-hero">
  <div class="container page-hero__inner">
    <div class="page-hero__content">
      <span class="eyebrow"><span class="dot"></span> Lehrstellen</span>
      <h1 class="page-hero__title">Motivierte Fachleute — die <span class="accent">Grundlage</span> unseres Erfolgs.</h1>
      <p class="page-hero__lead">5 Lehrberufe in 4 Gewerken plus Gebäudetechnikplaner. Strukturierte Ausbildung, persönliche Begleitung, faire Löhne.</p>
      <div class="page-hero__ctas">
        <a href="../bewerbung.html" class="btn btn--primary btn--lg">Jetzt bewerben</a>
        <a href="tel:+41326282222" class="btn btn--ghost btn--lg">📞 032 628 22 22</a>
      </div>
    </div>
    <div class="page-hero__visual"><img src="../assets/img/brand/lehrling-office.jpg" alt="Lehrling Saudan" /></div>
  </div>
</section>

<section class="section section--light">
  <div class="container">
    <div class="section__head reveal">
      <span class="eyebrow"><span class="dot"></span> 5 Berufe</span>
      <h2 class="section__title">Lehrstellen <span class="accent">2024 / 2025.</span></h2>
    </div>
    <div class="lehre-grid">
      <article class="lehre-card"><div class="lehre-card__num">01</div><h3>Sanitärinstallateur/in EFZ</h3><p class="lehre-card__dur">4 Jahre · Start 2024</p><p>Du installierst Wasserversorgungen, Abwasseranlagen und Sanitäranlagen.</p><a href="../bewerbung.html" class="btn btn--primary">Bewerben</a></article>
      <article class="lehre-card"><div class="lehre-card__num">02</div><h3>Heizungsinstallateur/in EFZ</h3><p class="lehre-card__dur">3 Jahre · Start 2024</p><p>Wärmepumpen, Solar, smarte Steuerungen — du lernst die Heizung von morgen.</p><a href="../bewerbung.html" class="btn btn--primary">Bewerben</a></article>
      <article class="lehre-card"><div class="lehre-card__num">03</div><h3>Spengler/in EFZ</h3><p class="lehre-card__dur">3 Jahre · Start 2024</p><p>Vom Blech zum fertigen Dach — Präzisionsarbeit in der Werkstatt und auf dem Bau.</p><a href="../bewerbung.html" class="btn btn--primary">Bewerben</a></article>
      <article class="lehre-card"><div class="lehre-card__num">04</div><h3>Polybauer/in EFZ</h3><p class="lehre-card__dur">3 Jahre · Start 2024</p><p>Flachdach-Abdichtung, Dachbegrünung und Bauwerkserhaltung.</p><a href="../bewerbung.html" class="btn btn--primary">Bewerben</a></article>
      <article class="lehre-card"><div class="lehre-card__num">05</div><h3>Gebäudetechnikplaner/in</h3><p class="lehre-card__dur">4 Jahre · Start 2025</p><p>Technisches Zeichnen, Planung und Koordination — Heizung, Lüftung oder Sanitär.</p><a href="../bewerbung.html" class="btn btn--primary">Bewerben</a></article>
    </div>
  </div>
</section>

<section class="section section--gray">
  <div class="container">
    <div class="section__head reveal">
      <span class="eyebrow"><span class="dot"></span> Was du bekommst</span>
      <h2 class="section__title">Mehr als nur <span class="accent">Ausbildung.</span></h2>
    </div>
    <div class="benefits-grid">
      <div class="benefit"><span>💰</span><h4>Faire Löhne</h4><p>Überdurchschnittlich nach Lehrjahr.</p></div>
      <div class="benefit"><span>🛠️</span><h4>Top Ausrüstung</h4><p>Eigene Werkstatt, hochwertige Werkzeuge.</p></div>
      <div class="benefit"><span>👨‍🏫</span><h4>Persönlicher Mentor</h4><p>Jeder Lernende hat einen festen Ansprechpartner.</p></div>
      <div class="benefit"><span>🎯</span><h4>Übernahme-Chance</h4><p>Wer den Abschluss schafft, hat einen Job.</p></div>
      <div class="benefit"><span>🤝</span><h4>Familiärer Umgang</h4><p>Wir kennen uns alle. Kein Niemand.</p></div>
      <div class="benefit"><span>🏆</span><h4>Qualität als Wert</h4><p>Saubere Arbeit, auf die man stolz sein kann.</p></div>
    </div>
  </div>
</section>

<section class="section section--dark">
  <div class="container narrow center reveal">
    <h2 class="section__title section__title--light">Bereit für den nächsten <span class="accent">Schritt</span>?</h2>
    <p class="section__lead section__lead--light">Die Bewerbung dauert nur 2 Minuten — alles online, ohne Papierkrieg.</p>
    <a href="../bewerbung.html" class="btn btn--primary btn--lg">Jetzt bewerben</a>
  </div>
</section>"""
pages["lehrstellen/index.html"] = ("Lehrstellen", "5 Lehrstellen bei Saudan AG: Sanitär, Heizung, Spenglerei, Polybauer, Gebäudetechnikplaner.", "karriere", 1, lehr_html)

# === Kundendienst ===
kd_html = f"""<section class="page-hero">
  <div class="container page-hero__inner">
    <div class="page-hero__content">
      <span class="eyebrow"><span class="dot"></span> Kundendienst</span>
      <h1 class="page-hero__title">365 Tage · 24 Stunden <span class="accent">für Sie da.</span></h1>
      <p class="page-hero__lead">Reparaturen, Wartungen, Notfälle — unser Pikettdienst ist auch nachts, am Wochenende und an Feiertagen erreichbar.</p>
      <div class="page-hero__ctas">
        <a href="tel:+41793506244" class="btn btn--primary btn--lg">📞 079 350 62 44</a>
        <a href="tel:+41326282222" class="btn btn--ghost btn--lg">Normal: 032 628 22 22</a>
      </div>
    </div>
    <div class="page-hero__visual"><img src="../assets/img/brand/tshirt-saudan.jpg" alt="Saudan Kundendienst" /></div>
  </div>
</section>

<section class="section section--light">
  <div class="container">
    <div class="section__head reveal">
      <span class="eyebrow"><span class="dot"></span> Leistungen</span>
      <h2 class="section__title">Was wir <span class="accent">übernehmen.</span></h2>
    </div>
    <div class="kd-grid">
      <article class="kd-card"><span class="kd-card__icon">⚡</span><h3>Notfall-Reparaturen</h3><p>Wasserschaden, defekte Heizung, undichte Stelle — wir kommen schnell vorbei.</p></article>
      <article class="kd-card"><span class="kd-card__icon">📋</span><h3>Wartungsverträge</h3><p>Regelmässige Inspektion verlängert die Lebensdauer von Heizung, Wärmepumpe und Sanitäranlagen.</p></article>
      <article class="kd-card"><span class="kd-card__icon">🔧</span><h3>Heizungsservice</h3><p>Jährliche Wartung, Reinigung und Funktionsprüfung — egal welche Heizungsart.</p></article>
      <article class="kd-card"><span class="kd-card__icon">🚿</span><h3>Sanitär-Service</h3><p>Verstopfungen, defekte Armaturen, Boiler-Probleme — wir lösen's.</p></article>
      <article class="kd-card"><span class="kd-card__icon">🏠</span><h3>Dachservice</h3><p>Inspektion, Reparatur und Wartung von Flachdächern.</p></article>
      <article class="kd-card"><span class="kd-card__icon">🏢</span><h3>Liegenschaftsverwaltung</h3><p>Servicepartner für Verwaltungen und Bestandshalter.</p></article>
    </div>
  </div>
</section>

<section class="section section--gray">
  <div class="container">
    <div class="section__head reveal">
      <span class="eyebrow"><span class="dot"></span> Transparenz</span>
      <h2 class="section__title">Pikett-Tarife <span class="accent">2025.</span></h2>
      <p class="section__lead">Keine versteckten Kosten. Was Sie wissen sollten, bevor Sie anrufen:</p>
    </div>
    <div class="price-grid">
      <article class="price-card">
        <h4>Grundpauschale</h4>
        <div class="price-card__val">CHF 45.–</div>
        <p>Einsatzpauschale pro Pikett-Einsatz, plus Arbeit & Anfahrt</p>
      </article>
      <article class="price-card price-card--accent">
        <h4>Abend</h4>
        <div class="price-card__val">+25%</div>
        <p>Zuschlag von 20:00 – 23:00 Uhr</p>
      </article>
      <article class="price-card price-card--accent">
        <h4>Nacht</h4>
        <div class="price-card__val">+50%</div>
        <p>Zuschlag von 23:00 – 06:00 Uhr</p>
      </article>
      <article class="price-card price-card--accent">
        <h4>So- & Feiertage</h4>
        <div class="price-card__val">+100%</div>
        <p>Zuschlag ganztägig</p>
      </article>
    </div>
  </div>
</section>

<section class="section section--dark">
  <div class="container emergency-cta reveal">
    <div>
      <span class="eyebrow eyebrow--light"><span class="dot"></span> Notfall jetzt?</span>
      <h2 class="section__title section__title--light">Dann ruf <span class="accent">jetzt</span> an.</h2>
      <p class="section__lead section__lead--light">Pikett-Hotline 24/7. Direkter Draht zum diensthabenden Servicemonteur.</p>
    </div>
    <a href="tel:+41793506244" class="btn btn--primary btn--lg">📞 079 350 62 44</a>
  </div>
</section>"""
pages["kundendienst/index.html"] = ("Kundendienst · 24h", "Pikettdienst: 079 350 62 44. Reparaturen, Wartungen, Notfälle der Saudan AG.", "leistungen", 1, kd_html)

# === Aktuelles ===
news_html = f"""<section class="page-hero">
  <div class="container page-hero__inner">
    <div class="page-hero__content">
      <span class="eyebrow"><span class="dot"></span> Aktuelles</span>
      <h1 class="page-hero__title">News aus der <span class="accent">Werkstatt.</span></h1>
      <p class="page-hero__lead">Projekt-Updates, Branchenthemen und Einblicke aus unserem Alltag.</p>
    </div>
    <div class="page-hero__visual"><img src="../assets/img/brand/saudan-sign.jpg" alt="Saudan News" /></div>
  </div>
</section>

<section class="section section--light">
  <div class="container">
    <div class="news-grid">
      <article class="news-card reveal">
        <div class="news-card__media"><img src="../assets/img/references/hofgarten-1.jpg" alt="Hofgarten Bellach"></div>
        <div class="news-card__body"><span class="news-card__tag">Projekt</span><h3>Zentrum Hofgarten Bellach abgeschlossen</h3><p>PV-Anlagen am Zentrum Hofgarten der Stiftung Fomaso fertiggestellt.</p><span class="news-card__date">November 2024</span></div>
      </article>
      <article class="news-card reveal">
        <div class="news-card__media"><img src="../assets/img/brand/lehrling-office.jpg" alt="Lehrstart"></div>
        <div class="news-card__body"><span class="news-card__tag">Karriere</span><h3>Lehrstart 2024 — drei neue Talente</h3><p>Avelina (KV) und Enes (Gebäudetechnikplaner) sind im Saudan-Team angekommen.</p><span class="news-card__date">August 2024</span></div>
      </article>
      <article class="news-card reveal">
        <div class="news-card__media"><img src="../assets/img/services/heizung.jpg" alt="Förderbeiträge"></div>
        <div class="news-card__body"><span class="news-card__tag">Beratung</span><h3>Förderbeiträge Wärmepumpen-Wechsel</h3><p>Bis CHF 15'000 Förderbeitrag bei Umstieg von Öl/Gas auf Wärmepumpe.</p><span class="news-card__date">Januar 2024</span></div>
      </article>
    </div>
  </div>
</section>"""
pages["aktuelles/index.html"] = ("Aktuelles", "Aktuelle News und Projekte der Saudan AG.", "aktuelles", 1, news_html)

# === Datenschutz ===
ds_html = f"""<section class="page-hero">
  <div class="container page-hero__inner page-hero__inner--single">
    <div class="page-hero__content">
      <span class="eyebrow"><span class="dot"></span> Rechtliches</span>
      <h1 class="page-hero__title">Datenschutz</h1>
      <p class="page-hero__lead">Wie wir mit Ihren Daten umgehen. Stand: Januar 2025.</p>
    </div>
  </div>
</section>

<section class="section section--light">
  <div class="container narrow">
    <div class="prose reveal">
      <h2>1. Verantwortlicher</h2>
      <p>Saudan AG, Hunnenweg 2, 4502 Solothurn. Telefon +41 32 628 22 22, info@saudan.ch.</p>
      <h2>2. Erhebung personenbezogener Daten</h2>
      <p>Beim Besuch unserer Webseite werden automatisch Informationen allgemeiner Natur erfasst (Browsertyp, Betriebssystem, ISP-Domainname).</p>
      <h2>3. Cookies</h2>
      <p>Unsere Webseite verwendet keine Tracking-Cookies oder analytische Cookies von Drittanbietern.</p>
      <h2>4. Kontaktformular</h2>
      <p>Bei der Kontaktaufnahme via Formular oder E-Mail werden Ihre Angaben für die Bearbeitung der Anfrage gespeichert und nur für diesen Zweck verwendet. Datei-Uploads sind auf max. 4 MB pro Datei begrenzt.</p>
      <h2>5. Ihre Rechte</h2>
      <p>Sie haben jederzeit das Recht auf Auskunft über Ihre gespeicherten Daten, deren Berichtigung oder Löschung. Anfrage an datenschutz@saudan.ch.</p>
    </div>
  </div>
</section>"""
pages["datenschutz/index.html"] = ("Datenschutz", "Datenschutzerklärung der Saudan AG.", "", 1, ds_html)


# ===== Write all =====
print("Generiere Saudan-Plus-Seiten:")
for path, (title, desc, active, depth, content) in pages.items():
    write(path, page_template(title, desc, active, depth, content))
print(f"\n✓ {len(pages)} Seiten generiert.")
