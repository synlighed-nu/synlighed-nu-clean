#!/usr/bin/env python3
"""Generate the static Synlighed Nu pages with a shared header and footer."""

import json
from html import escape
from pathlib import Path

from figure_notes import figure_box

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://www.synlighed.nu"
X_URL = "https://x.com/SynlighedNu"
YOUTUBE_URL = "https://www.youtube.com/@SynlighedNu"
INSTAGRAM_URL = "https://www.instagram.com/synlighednu/"
EMAIL = "kontakt@synlighed.nu"

YOUTUBE_ICON = (
    '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false">'
    '<path fill="currentColor" d="M23.5 6.2a3 3 0 0 0-2.1-2.1C19.5 3.6 12 3.6 12 3.6s-7.5 0-9.4.5A3 3 0 0 0 .5 6.2 31.5 31.5 0 0 0 0 12a31.5 31.5 0 0 0 .5 5.8 3 3 0 0 0 2.1 2.1c1.9.5 9.4.5 9.4.5s7.5 0 9.4-.5a3 3 0 0 0 2.1-2.1A31.5 31.5 0 0 0 24 12a31.5 31.5 0 0 0-.5-5.8zM9.6 15.6V8.4L15.8 12z"/>'
    "</svg>"
)
X_ICON = (
    '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false">'
    '<path fill="currentColor" d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-4.714-6.231-5.401 6.231H2.744l7.727-8.835L1.254 2.25H8.08l4.253 5.622L18.244 2.25zm-1.161 17.52h1.833L7.084 4.126H5.117z"/>'
    "</svg>"
)
INSTAGRAM_ICON = (
    '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false">'
    '<path fill="currentColor" d="M12 2.2c3.2 0 3.6 0 4.9.1 3.3.1 4.8 1.7 4.9 4.9.1 1.3.1 1.6.1 4.8s0 3.6-.1 4.9c-.1 3.2-1.7 4.8-4.9 4.9-1.3.1-1.6.1-4.9.1s-3.6 0-4.9-.1c-3.3-.1-4.8-1.7-4.9-4.9C2.2 15.6 2.2 15.2 2.2 12s0-3.6.1-4.9C2.4 3.9 4 2.3 7.1 2.3 8.4 2.2 8.8 2.2 12 2.2m0-2.2C8.7 0 8.3 0 7.1.1 2.7.3.3 2.7.1 7.1 0 8.3 0 8.7 0 12s0 3.7.1 4.9c.2 4.4 2.6 6.8 7 7 1.2.1 1.6.1 4.9.1s3.7 0 4.9-.1c4.4-.2 6.8-2.6 7-7 .1-1.2.1-1.6.1-4.9s0-3.7-.1-4.9C23.7 2.7 21.3.3 16.9.1 15.7 0 15.3 0 12 0zm0 5.8a6.2 6.2 0 1 0 0 12.4 6.2 6.2 0 0 0 0-12.4zM12 16a4 4 0 1 1 0-8 4 4 0 0 1 0 8zm6.4-11.8a1.4 1.4 0 1 0 0 2.9 1.4 1.4 0 0 0 0-2.9z"/>'
    "</svg>"
)


def social_icons_html(extra_class: str = "") -> str:
    classes = "social-icons" + (f" {extra_class}" if extra_class else "")
    links = (
        (YOUTUBE_URL, "Synlighed Nu på YouTube", YOUTUBE_ICON),
        (X_URL, "Synlighed Nu på X", X_ICON),
        (INSTAGRAM_URL, "Synlighed Nu på Instagram", INSTAGRAM_ICON),
    )
    items = []
    for href, label, icon in links:
        items.append(
            f'<a class="social-icon" href="{href}" target="_blank" rel="noopener" '
            f'aria-label="{label}" title="{label}">{icon}</a>'
        )
    inner = "\n          ".join(items)
    return f'<p class="{classes}">\n          {inner}\n        </p>'

NAV = [
    ("/", "Forside", "home"),
    ("/energi", "Energi", "energi"),
    ("/sundhed", "Sundhed", "sundhed"),
    ("/forsvar", "Forsvar", "forsvar"),
    ("/fremtiden", "Fremtiden", "fremtiden"),
    ("/natur", "Natur", "natur"),
    ("/folkestyre", "Folkestyre", "folkestyre"),
    ("/inspiration", "Inspiration", "inspiration"),
    ("/visioner", "Visioner", "visioner"),
]


def nav_html(current: str) -> str:
    circles_href = "#cirkler" if current == "home" else "/#cirkler"
    items = [f'<li><a href="{circles_href}">De seks cirkler</a></li>']
    for href, label, key in NAV:
        current_attr = ' aria-current="page"' if key == current else ""
        items.append(f'<li><a href="{href}"{current_attr}>{label}</a></li>')
    items.append('<li><a href="/#om">Om os</a></li>')
    items.append('<li><a href="/nyt">Nyt på siden</a></li>')
    items.append('<li><a href="/vi-har-spurgt">Vi har spurgt</a></li>')
    items.append('<li><a href="/metode">Metode og kilder</a></li>')
    items.append(f'<li><a href="mailto:{EMAIL}">Kontakt</a></li>')
    return "\n          ".join(items)


def layout(
    *,
    current: str,
    title: str,
    description: str,
    canonical: str,
    body: str,
    json_ld: str = "",
    page_script: str = "",
    audio_slug: str = "",
) -> str:
    ld = f'\n  <script type="application/ld+json">\n{json_ld}\n  </script>' if json_ld else ""
    extra_script = f'\n  <script src="{page_script}" defer></script>' if page_script else ""
    listen_script = '\n  <script src="/js/lyt.js" defer></script>' if audio_slug else ""
    film_script = '\n  <script src="/js/film.js" defer></script>' if audio_slug else ""
    donut_script = (
        '\n  <script src="/js/cirkel.js" defer></script>'
        if current in {"energi", "sundhed", "forsvar", "fremtiden", "natur", "folkestyre"}
        else ""
    )
    return f"""<!DOCTYPE html>
<html lang="da">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="{canonical}">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="/css/site.css">
  <meta property="og:site_name" content="Synlighed Nu">
  <meta property="og:locale" content="da_DK">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{SITE}/assets/og/synlighednu-og.jpg?v=2">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:site" content="@SynlighedNu">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{description}">
  <meta name="twitter:image" content="{SITE}/assets/og/synlighednu-og.jpg?v=2">{ld}
  <script>window.va = window.va || function () {{ (window.vaq = window.vaq || []).push(arguments); }};</script>
  <script defer src="/_vercel/insights/script.js"></script>
</head>
<body>
  <a class="skip" href="#indhold">Spring til indhold</a>
  <header class="site-header">
    <div class="wrap header-inner">
      <a class="brand" href="/">
        <img src="/favicon.svg" width="38" height="38" alt="">
        <span>Synlighed Nu<small>Hurtigere. Bedre. Billigere.</small></span>
      </a>
      <input class="nav-toggle" type="checkbox" id="nav-toggle">
      <label class="nav-button" for="nav-toggle">Menu</label>
      <nav class="site-nav" aria-label="Hovedmenu">
        <ul>
          {nav_html(current)}
        </ul>
      </nav>
    </div>
  </header>
  <main id="indhold">
{body if current == "home" else (listen_html(audio_slug) if audio_slug else "") + body}
  </main>
  <footer class="site-footer">
    <div class="wrap footer-grid">
      <div>
        <p><strong>Synlighed Nu</strong> · SynlighedNu</p>
        <p>Uafhængig, partineutral og faktabaseret formidling. Vi bygger på det, vi ved, ikke det, vi tror.</p>
        <p class="note">Tallene er afrundet til ca. 6,0 mio. danskere og en familie på 4. Energi er en 20-årig sum og lægges ikke oven i de årlige cirkler.</p>
      </div>
      <div>
        {social_icons_html("footer-social")}
        <p>Skriv til os: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
        <nav class="footer-nav" aria-label="Sidefod">
          <a href="/">Forside</a>
          <a href="/energi">Energi</a>
          <a href="/sundhed">Sundhed</a>
          <a href="/forsvar">Forsvar</a>
          <a href="/fremtiden">Fremtiden</a>
          <a href="/natur">Natur</a>
          <a href="/folkestyre">Folkestyre</a>
          <a href="/inspiration">Inspiration</a>
          <a href="/visioner">Visioner</a>
          <a href="/metode">Metode og kilder</a>
          <a href="/vi-har-spurgt">Vi har spurgt</a>
          <a href="/nyt">Nyt på siden</a>
          <a href="/#om">Om os</a>
        </nav>
      </div>
    </div>
  </footer>
  <script>
    (function () {{
      var toggle = document.getElementById("nav-toggle");
      var nav = document.querySelector(".site-nav");
      if (!toggle || !nav) return;
      nav.addEventListener("click", function (event) {{
        if (event.target.closest("a")) toggle.checked = false;
      }});
    }})();
  </script>
  <script src="/js/aar-siden.js" defer></script>{listen_script}{film_script}{donut_script}{extra_script}
</body>
</html>
"""


def video_object(
    *,
    video_id: str,
    name: str,
    description: str,
    upload_date: str,
    duration: str,
) -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "VideoObject",
        "name": name,
        "description": description,
        "thumbnailUrl": f"https://i.ytimg.com/vi/{video_id}/hqdefault.jpg",
        "uploadDate": upload_date,
        "duration": duration,
        "embedUrl": f"https://www.youtube.com/embed/{video_id}",
        "contentUrl": f"https://www.youtube.com/watch?v={video_id}",
        "publisher": {
            "@type": "Organization",
            "name": "Synlighed Nu",
            "url": SITE,
        },
    }


VIDEOS = {
    "synlighednu-pindsvin-16x9": video_object(
        video_id="ENbpjJuvII4",
        name="Hvad hvis målet var borgeren? | Synlighed Nu",
        description="Et lille pindsvin går i ring i mørket og bruger masser af kræfter. Når nogen tænder lyset, kan det se stien. Det, der mangler, er et synligt mål.",
        upload_date="2026-12-30T11:20:01+00:00",
        duration="PT32S",
    ),
    "synlighednu-industrimoenstret-16x9": video_object(
        video_id="qMS4h-185Pg",
        name="Mønstret på 40 sekunder | Synlighed Nu",
        description="Mange af vores systemer blev bygget til industrisamfundets opgaver og har aldrig fået et nyt mål. Se mønstret på 40 sekunder.",
        upload_date="2026-12-30T11:20:01+00:00",
        duration="PT48S",
    ),
    "synlighednu-energicirklen-16x9": video_object(
        video_id="pJmomewhEac",
        name="Energicirklen: energi og grønne investeringer | Synlighed Nu",
        description="Hvor går de offentlige milliarder til energi og grøn omstilling hen, og findes der en hurtigere, bedre og billigere vej med lokal energi?",
        upload_date="2026-12-30T11:20:01+00:00",
        duration="PT53S",
    ),
    "synlighednu-sundhedscirklen-16x9": video_object(
        video_id="UcNrn5vBgbQ",
        name="Sundhedscirklen: sundhed og forebyggelse | Synlighed Nu",
        description="Hvad hvis målet i sundhedsvæsenet var borgerens sundhed og ikke kun behandlingen?",
        upload_date="2026-12-30T11:20:01+00:00",
        duration="PT51S",
    ),
    "synlighednu-forsvarscirklen-16x9": video_object(
        video_id="Xb6ZhcRXbCE",
        name="Forsvarscirklen: forsvar og beredskab | Synlighed Nu",
        description="Forsvar og beredskab i den teknologiske tidsalder: hvad giver mest tryghed for pengene?",
        upload_date="2026-12-30T11:20:01+00:00",
        duration="PT56S",
    ),
    "synlighednu-fremtidscirklen-16x9": video_object(
        video_id="DlgNVQ8yKDg",
        name="Fremtidscirklen: børn, unge, uddannelse og bolig | Synlighed Nu",
        description="Hvad skal der ligge i penalhuset, når vi giver samfundet videre til de næste generationer? Børn, unge, uddannelse og bolig.",
        upload_date="2026-12-30T12:08:18+00:00",
        duration="PT1M16S",
    ),
    "synlighednu-naturcirklen-16x9": video_object(
        video_id="-CZLD5H94vs",
        name="Naturcirklen: natur, landbrug og grundvand | Synlighed Nu",
        description="Rent drikkevand, natur og landbrug: hvordan beskytter vi grundvandet for de næste generationer?",
        upload_date="2026-12-30T11:20:01+00:00",
        duration="PT56S",
    ),
    "synlighednu-folkestyrecirklen-16x9": video_object(
        video_id="PJzwqRUAgD4",
        name="Folkestyrecirklen: kommuner og forvaltning | Synlighed Nu",
        description="Kommuner og forvaltning: hvordan bliver det lettere for borgerne at se, forstå og være med?",
        upload_date="2026-12-30T11:20:01+00:00",
        duration="PT1M12S",
    ),
}


def dumps_ld(data: object) -> str:
    return json.dumps(data, ensure_ascii=False, indent=2)


HOME_LD = dumps_ld(
    [
        {
            "@context": "https://schema.org",
            "@type": "Organization",
            "name": "Synlighed Nu",
            "url": "https://www.synlighed.nu",
            "logo": "https://www.synlighed.nu/assets/logo/synlighednu-eye-800.png",
            "email": "kontakt@synlighed.nu",
            "description": "Synlighed Nu (SynlighedNu) er en uafhængig borgerbevægelse. Vi gør offentlige tal synlige og spørger: Hvad hvis målet var borgeren? Hurtigere. Bedre. Billigere.",
            "sameAs": [
                "https://x.com/SynlighedNu",
                "https://www.youtube.com/@SynlighedNu",
                "https://www.instagram.com/synlighednu/",
            ],
        },
        {
            "@context": "https://schema.org",
            "@type": "WebSite",
            "name": "Synlighed Nu",
            "url": "https://www.synlighed.nu",
        },
        VIDEOS["synlighednu-pindsvin-16x9"],
        VIDEOS["synlighednu-industrimoenstret-16x9"],
    ]
)


AUDIO_SLUG = {
    "home": "forside",
    "energi": "energi",
    "sundhed": "sundhed",
    "forsvar": "forsvar",
    "fremtiden": "fremtiden",
    "natur": "natur",
    "folkestyre": "folkestyre",
    "inspiration": "inspiration",
    "visioner": "visioner",
}


def listen_player(slug: str, label: str = "Lyt til siden") -> str:
    versions = {
        "forside": "?v=6",
        "om": "?v=3",
        "energi": "?v=3",
        "fremtiden": "?v=6",
        "sundhed": "?v=2",
        "natur": "?v=2",
        "folkestyre": "?v=2",
        "forsvar": "?v=2",
        "energi-loesninger": "?v=2",
        "fremtiden-bolig": "?v=2",
        "fremtiden-faerre-boern": "?v=2",
        "fremtiden-daginstitutioner": "?v=2",
        "nyt": "?v=7",
    }
    version = versions.get(slug, "")
    src = f"/assets/audio/{slug}.mp3{version}"
    return f"""<div class="listen-player">
          <button class="listen-toggle" type="button" aria-pressed="false">{label}</button>
          <div class="listen-meter">
            <label class="listen-seek-label" for="listen-seek-{slug}">Fremdrift</label>
            <input class="listen-seek" id="listen-seek-{slug}" type="range" min="0" max="1000" value="0" step="1" disabled>
            <p class="listen-time"><span class="listen-current">0:00</span> / <span class="listen-duration">–:––</span></p>
          </div>
          <audio class="listen-audio" preload="none" src="{src}"></audio>
        </div>"""


def listen_html(slug: str) -> str:
    return f"""
    <section class="listen-band" aria-label="Højtlæsning">
      <div class="wrap">
        {listen_player(slug)}
      </div>
    </section>
"""


def film_player(src: str, poster: str, label: str) -> str:
    return f"""
        <div class="film-frame">
          <video class="film" playsinline webkit-playsinline preload="metadata" poster="{poster}" width="1920" height="1080" aria-label="{label}">
            <source src="{src}" type="video/mp4">
          </video>
          <button class="film-play" type="button" aria-label="Afspil filmen">
            <svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true" focusable="false">
              <path fill="currentColor" d="M8 5.5v13l11-6.5z"></path>
            </svg>
          </button>
        </div>
"""


def film_html(slug: str, heading: str, label: str) -> str:
    version = "?v=2" if slug == "synlighednu-fremtidscirklen-16x9" else ""
    src = f"/assets/video/{slug}.mp4{version}"
    poster = f"/assets/video/{slug}.jpg?v=2"
    return f"""
    <section class="film-band">
      <div class="wrap">
        <h2>{heading}</h2>
        {film_player(src, poster, label)}
      </div>
    </section>
"""


def write(path: Path, html: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html, encoding="utf-8")
    print(path.relative_to(ROOT))


def home() -> str:
    body = """
    <section class="hero">
      <div class="wrap hero-grid">
        <div>
          <p class="kicker">Borgerbevægelsen SynlighedNu</p>
          <h1>Synlighed Nu</h1>
          <p class="motto">Hurtigere. Bedre. Billigere.</p>
          <p class="lede">Synlighed Nu er en upartisk borgerbevægelse. Vi gør offentlige tal om bolig, uddannelse, sundhed og energi lette at forstå. Se, hvad tallene betyder for dig.</p>
          <p class="question">Hvad hvis målet var borgeren?</p>
          <div class="hero-actions">
            <a class="btn btn-primary" href="#cirkler">Se de seks cirkler</a>
            <a class="btn btn-ghost" href="https://x.com/SynlighedNu" rel="noopener noreferrer">Følg @SynlighedNu på X</a>
          </div>
          <div class="shortcut-row">
            <a class="btn btn-ghost" href="/fremtiden/bolig">Bolig og at stifte familie</a>
            <a class="btn btn-ghost" href="/fremtiden#andel-fremtiden">Uddannelse og unge</a>
            <a class="btn btn-ghost" href="/energi">Klima og energi</a>
          </div>
        </div>
        <blockquote class="quote">
          <p>Vi står ved en skillevej. Det er nu, vi skal lære af fortiden, når vi skal bygge fremtiden.</p>
          <footer>Synlighed Nu</footer>
        </blockquote>
      </div>
    </section>
""" + listen_html("forside") + """
    <section class="film-band film-band-lead">
      <div class="wrap">
        <h2>Se filmen</h2>
""" + film_player(
        "/assets/video/synlighednu-pindsvin-16x9.mp4",
        "/assets/video/synlighednu-pindsvin-poster.jpg",
        "Film: Hvad hvis målet var borgeren?",
    ) + """
      </div>
    </section>
""" + film_html(
        "synlighednu-industrimoenstret-16x9",
        "Se filmen: Mønstret på 40 sekunder",
        "Film: Mønstret på 40 sekunder",
    ) + """
    <section class="circles-band" id="cirkler">
      <div class="wrap">
        <h2>De seks cirkler</h2>
        <p class="muted">Tryk på en cirkel for at se nøgletallene.</p>
        <p class="film-channel">Alle vores film samlet ét sted: <a href="https://www.youtube.com/@SynlighedNu" target="_blank" rel="noopener">YouTube-kanalen Synlighed Nu</a></p>
        <ul class="circle-grid">
          <li>
            <a class="circle circle-energi" href="/energi">
              <span class="circle-name">Energi</span>
              <span class="circle-figure">405 mia. kr.</span>
              <span class="circle-note">2006–2026</span>
            </a>
          </li>
          <li>
            <a class="circle circle-sundhed" href="/sundhed">
              <span class="circle-name">Sundhed</span>
              <span class="circle-figure">242,6 mia. kr.</span>
              <span class="circle-note">om året</span>
            </a>
          </li>
          <li>
            <a class="circle circle-forsvar" href="/forsvar">
              <span class="circle-name">Forsvar</span>
              <span class="circle-figure">92,6 mia. kr.</span>
              <span class="circle-note">FL 2026</span>
            </a>
          </li>
          <li>
            <a class="circle circle-fremtiden" href="/fremtiden">
              <span class="circle-name">Fremtiden</span>
              <span class="circle-figure">323,7 mia. kr.</span>
              <span class="circle-note">om året</span>
            </a>
          </li>
          <li>
            <a class="circle circle-natur" href="/natur">
              <span class="circle-name">Natur</span>
              <span class="circle-figure">21,1 mia. kr.</span>
              <span class="circle-note">om året</span>
            </a>
          </li>
          <li>
            <a class="circle circle-folkestyre" href="/folkestyre">
              <span class="circle-name">Folkestyre</span>
              <span class="circle-figure">178,8 mia. kr.</span>
              <span class="circle-note">om året</span>
            </a>
          </li>
        </ul>
        <p class="circle-more-wrap"><a class="circle-more" href="/energi/loesninger#gaet">Sammenlign 9 energiløsninger og gæt før du ser tallene →</a></p>
      </div>
    </section>

    <section class="section" id="gaet-forside">
      <div class="wrap">
        <h2>Gæt før du ser tallet</h2>
        <p class="muted">Vælg et svar, og se med det samme, om du gættede rigtigt.</p>
        <article class="guess-card" data-question="hurtigere" data-correct="A">
          <p class="guess-kicker">Hurtigere</p>
          <h3>Hvor lang tid tager det typisk at bygge en stor solcellepark i Danmark, når den endelige investeringsbeslutning er taget?</h3>
          <div class="guess-choices">
            <button type="button" class="guess-choice" data-choice="A">A: Omkring et halvt år</button>
            <button type="button" class="guess-choice" data-choice="B">B: Omkring 2 år</button>
            <button type="button" class="guess-choice" data-choice="C">C: Omkring 5 år</button>
            <button type="button" class="guess-choice" data-choice="D">D: Omkring 10 år</button>
          </div>
          <div class="guess-result" hidden>
            <p class="guess-verdict"></p>
            <p><strong>Fakta.</strong> Energistyrelsen angiver 0,5 års byggetid for marksolceller (2025-data). Planlægning, tilladelser og nettilslutning kommer oveni.</p>
          </div>
        </article>
        <p><a href="/energi/loesninger#gaet">Se hele quizzen om de ni energiløsninger</a></p>
      </div>
    </section>

    <section class="unfold-band">
      <div class="wrap unfold-inner">
        <div>
          <p class="kicker">Uden for cirklerne</p>
          <h2>Lyspunkter og visioner for fremtiden</h2>
          <p>Lyspunkter, der viser, at det kan lade sig gøre. Og åbne spørgsmål om, hvad vi giver videre.</p>
        </div>
        <div class="cta-row">
          <a class="btn btn-primary" href="/inspiration">Inspiration</a>
          <a class="btn btn-line" href="/visioner">Visioner</a>
        </div>
      </div>
    </section>

    <section class="section section-alt" id="cirkel-detaljer">
      <div class="wrap">
        <h2>Seks cirkler. Ét mønster.</h2>
        <p class="muted">Hver cirkel er vigtig i sig selv. Indsigten opstår, når vi ser, hvordan siloerne sender skjulte følgeregninger videre til hinanden.</p>
        <p>Systemet er ikke designet til at lære – det er designet til at fortsætte. Vi behandler konsekvenser, men ændrer sjældent årsagerne.</p>
        <div class="cards">
          <a class="card" href="/energi">
            <h3>Energi</h3>
            <p class="amount">405 mia. kr. · 2006–2026</p>
            <p class="meta">Samlet pr. dansker i perioden 2006–2026: ca. 67.500 kr.</p>
            <p>Grønne investeringer i vind, elnet, varme og sol – plus en skjult sikringsregning til elnet, søkabler og radar.</p>
          </a>
          <a class="card" href="/sundhed">
            <h3>Sundhed</h3>
            <p class="amount">242,6 mia. kr./år</p>
            <p class="meta">Ca. 40.400 kr. pr. dansker</p>
            <p>61,1 % går til behandling. Kun 2,6 % går til forebyggelse. Hvad hvis vi stoppede mere ved kilden?</p>
          </a>
          <a class="card" href="/forsvar">
            <h3>Forsvar</h3>
            <p class="amount">92,6 mia. kr. i FL 2026</p>
            <p class="meta">67,2 mia. kr. i 2025 · ca. 15.400 kr. pr. dansker i 2026</p>
            <p>Civilforsvar udgjorde 2,0 % i 2025. 7 af 9 ministerområder halter på kriseberedskab.</p>
          </a>
          <a class="card" href="/fremtiden">
            <h3>Fremtiden</h3>
            <p class="amount">323,7 mia. kr./år</p>
            <p class="meta">Ca. 54.000 kr. pr. dansker</p>
            <p>Knap 28 % af folkeskolens økonomi går til specialundervisning. 43.400 unge står uden job og uddannelse.</p>
          </a>
          <a class="card" href="/natur">
            <h3>Natur</h3>
            <p class="amount">21,1 mia. kr./år</p>
            <p class="meta">Plus 43 mia. kr. i Den Grønne Trepart</p>
            <p>Kun 1,5 % af det sårbare drikkevandsareal er beskyttet efter 27 år. Pesticidrester i 52,9 % af vandværksindtag.</p>
          </a>
          <a class="card" href="/folkestyre">
            <h3>Folkestyre</h3>
            <p class="amount">178,8 mia. kr./år</p>
            <p class="meta">Ca. 29.800 kr. pr. dansker</p>
            <p>Antallet af fuldtidsbeskæftigede i generelle offentlige tjenester er vokset 25,8 %, fra 55.771 til 70.165. På socialområdet steg omgørelsesprocenten i Ankestyrelsen fra 44,9 % i 2024 til 46,8 % i 2025.</p>
          </a>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <a class="card key-figure" href="/fremtiden/faerre-boern">
          <h2>Sidst vi fik børn nok</h2>
          <p class="amount">1968</p>
          <p>Sidst vi fik børn nok til at holde befolkningen stabil, var i 1968. Det er <span data-years-since="1968">59</span> år siden.</p>
          <p class="meta">I 1968 fik hver kvinde i gennemsnit 2,12 børn. I 2025 var tallet 1,51. Der skal ca. 2,1 til for at holde befolkningen stabil uden ind- og udvandring.</p>
        </a>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <h2>Nøgletal på samme målestok</h2>
        <p class="muted">De fem årlige cirkler kan sammenlignes. Energi er en flerårig sum og står for sig.</p>
        <div class="table-wrap stack-wrap">
          <table class="stack-table">
            <thead>
              <tr>
                <th>Cirkel</th>
                <th>Periode</th>
                <th class="num">Beløb</th>
                <th class="num">Pr. dansker</th>
                <th class="num">Familie på 4</th>
              </tr>
            </thead>
            <tbody>
              <tr><td data-label="Cirkel"><a href="/fremtiden">Fremtiden</a></td><td data-label="Periode">2025</td><td data-label="Beløb" class="num">323,7 mia. kr./år</td><td data-label="Pr. dansker" class="num">~54.000 kr.</td><td data-label="Familie på 4" class="num">~215.800 kr.</td></tr>
              <tr><td data-label="Cirkel"><a href="/sundhed">Sundhed</a></td><td data-label="Periode">2025</td><td data-label="Beløb" class="num">242,6 mia. kr./år</td><td data-label="Pr. dansker" class="num">~40.400 kr.</td><td data-label="Familie på 4" class="num">~161.700 kr.</td></tr>
              <tr><td data-label="Cirkel"><a href="/folkestyre">Folkestyre</a></td><td data-label="Periode">2025</td><td data-label="Beløb" class="num">178,8 mia. kr./år</td><td data-label="Pr. dansker" class="num">~29.800 kr.</td><td data-label="Familie på 4" class="num">~119.200 kr.</td></tr>
              <tr><td data-label="Cirkel"><a href="/forsvar">Forsvar</a></td><td data-label="Periode">FL 2026</td><td data-label="Beløb" class="num">92,6 mia. kr.</td><td data-label="Pr. dansker" class="num">~15.400 kr.</td><td data-label="Familie på 4" class="num">~61.700 kr.</td></tr>
              <tr><td data-label="Cirkel"><a href="/natur">Natur</a></td><td data-label="Periode">2025</td><td data-label="Beløb" class="num">21,1 mia. kr./år</td><td data-label="Pr. dansker" class="num">~3.520 kr.</td><td data-label="Familie på 4" class="num">~14.100 kr.</td></tr>
              <tr><td data-label="Cirkel"><a href="/energi">Energi</a></td><td data-label="Periode">2006–2026</td><td data-label="Beløb" class="num">405 mia. kr. samlet</td><td data-label="Pr. dansker" class="num">~67.500 kr.</td><td data-label="Familie på 4" class="num">~270.000 kr.</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <section class="section section-alt">
      <div class="wrap">
        <h2>Sådan vandrer regningerne</h2>
        <div class="steps">
          <article class="step">
            <h3>Energi til forsvar</h3>
            <p>405 mia. kr. i energi- og grønne investeringer skaber et mere komplekst elnet, havvind og søkabler. Sikringen lander hos forsvar og beredskab.</p>
          </article>
          <article class="step">
            <h3>Vand til sundhed og beredskab</h3>
            <p>Når kun 1,5 % af det sårbare drikkevandsareal er beskyttet, flytter regningen sig til vandhanen: op til 6–18 mia. kr./år i mulig rensning.</p>
          </article>
          <article class="step">
            <h3>Skole og bolig til specialområdet</h3>
            <p>Når almenområdet presses, vokser de dyre indsatser. Knap 28 % af folkeskolens økonomi går til ca. 7 % af eleverne.</p>
          </article>
          <article class="step">
            <h3>Administration til borgernær velfærd</h3>
            <p>Antallet af fuldtidsbeskæftigede i generelle offentlige tjenester er vokset 25,8 %, fra 55.771 til 70.165. På socialområdet steg omgørelsesprocenten i Ankestyrelsen fra 44,9 % i 2024 til 46,8 % i 2025. Statens It-råd havde 49 igangværende projekter for 11,6 mia. kr. 28,6 % var i forhøjet risiko.</p>
          </article>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <h2>Fire principper</h2>
        <p>Hvis noget kun bliver bedre på én parameter, mens de to andre forværres, er det sjældent en reel forbedring – det er blot en forskydning af problemet.</p>
        <p>Hvad hvis målet var borgeren? Fire enkle principper samler trådene på tværs af cirklerne.</p>
        <div class="steps">
          <article class="step">
            <h3>1. Synlige nøgletal</h3>
            <p>Samme målestok på tværs af landet, så tallene kan forstås uden hundredvis af siders rapporter.</p>
          </article>
          <article class="step">
            <h3>2. Forebyggelse før dyr behandling</h3>
            <p>Kun 2,6 % til forebyggelse i sundhed og kun 1,5 % beskyttet sårbart drikkevandsareal viser, hvad det koster at vente.</p>
          </article>
          <article class="step">
            <h3>3. Opsyn med kritisk infrastruktur</h3>
            <p>Elnet, søkabler, drikkevand, fødevarer og sundhed hænger sammen. De bør kunne ses samlet, ikke kun i adskilte siloer.</p>
          </article>
          <article class="step">
            <h3>4. Resultatet for borgeren</h3>
            <p>Hurtigere. Bedre. Billigere. Mere tid til kernevelfærd, færre fejlafgørelser og lavere skjulte følgeregninger.</p>
          </article>
        </div>
      </div>
    </section>

    <section class="section section-alt">
      <div class="wrap">
        <h2>Følg SynlighedNu</h2>
        <p>Vi deler nøgletal, spørgsmål og små skridt, der kan måles og justeres. Følg bevægelsen på X.</p>
        <div class="cta-row">
          <a class="btn btn-dark" href="https://x.com/SynlighedNu" rel="noopener noreferrer">Følg @SynlighedNu på X</a>
        </div>
      </div>
    </section>

    <section class="section" id="om">
      <div class="wrap prose">
        <h2>Om os</h2>
        """ + listen_player("om", "Lyt til Om os") + """
        <p>Synlighed Nu er en upartisk borgerbevægelse. Vi tror på, at Danmark kan blive hurtigere, bedre og billigere, hvis vi stiller ét spørgsmål: Hvad hvis målet var borgeren?</p>
        <p>Synlighed Nu er en uafhængig, partineutral og faktabaseret bevægelse uden partifarve eller fondspenge. Vi samler officielle tal, så de kan forstås på få minutter: kroner pr. dansker og pr. familie på 4.</p>
        <p>Vi spørger, før vi konkluderer. Når systemer er bygget til en industriel tidsalder, måler de sig ofte på regler, kontrol og budgetrammer. Vi måler på resultatet for borgeren.</p>
        <div class="callout">
          <strong>Samme målestok i alle seks cirkler.</strong> Ca. 6,0 mio. danskere. En familie på 4. Energi holdes for sig, fordi 405 mia. kr. er en 20-årig investeringssum, ikke et årligt budget.
        </div>
        <div class="om-block">
          <h3>Arkitektens tilgang frem for sælgerens</h3>
          <p>I årtier har beslutningstagere ofte fået deres viden fra nogen, der havde et bestemt system eller en bestemt løsning at sælge. Når man starter med produktet i stedet for behovet, ender man med lappeløsninger, der sjældent taler sammen.</p>
          <p>Hos Synlighed Nu bruger vi den modsatte tilgang: den uvildige arkitekts. Vi ser på, hvordan delene hænger sammen, før vi taler om løsninger. Vi har ingen produkter på hylden, ingen partifarve og ingen økonomiske interesser i udfaldet. Vi har kun en ambition om, at beslutninger bliver truffet på baggrund af den viden, vi faktisk har i dag, og med borgeren som det faste mål.</p>
          <div class="callout" id="eksempel-styresystemer">
            <h3>Et eksempel fra virkeligheden</h3>
            <p>En af os arbejdede i næsten ti år med at bygge cementfabrikker til hele verden. Kunderne kunne vælge mellem mere end ti forskellige styresystemer, så der skulle være eksperter i dem alle, og ingeniørerne måtte uddannes i huset. Forslaget var at vælge det system, der var nemmest og hurtigst. Lederen gav forslaget ret, men så ville hans afdeling skrumpe til en femtedel. Det svarede til at save den gren over, han selv sad på.</p>
            <p>Når en leders betydning måles på antal ansatte og budgettets størrelse, er der ingen, der vinder ved at gøre tingene enklere. Arkitekten mister ikke noget ved at vælge den enkle løsning.</p>
          </div>
        </div>
        <p><strong>Det gør vi.</strong> Vi gør tal og systemer synlige, målt pr. borger. Vi skriver høringssvar, møder op til borgermøder og samler lyspunkter, der viser, at det kan lade sig gøre.</p>
        <p><strong>Sådan arbejder vi.</strong> Vi bygger på det, vi ved, ikke det, vi tror. Vi er ikke bedrevidende, vi er nysgerrige. Vi vil ikke erstatte det gamle system, men gøre det gennemsigtigt, så det kan blive bedre. Ingen partifarve, kun fakta og spørgsmål.</p>
        <p><strong>Vær med.</strong> Du behøver ikke være ekspert. Du skal bare have lyst til at gøre noget ved det. Skriv til <a href="mailto:kontakt@synlighed.nu">kontakt@synlighed.nu</a>, og følg os på <a href="https://x.com/SynlighedNu" target="_blank" rel="noopener">X</a>, <a href="https://www.youtube.com/@SynlighedNu" target="_blank" rel="noopener">YouTube</a> og <a href="https://www.instagram.com/synlighednu/" target="_blank" rel="noopener">Instagram</a>.</p>
      </div>
    </section>
"""
    return layout(
        current="home",
        title="Hvad hvis målet var borgeren? | Synlighed Nu",
        description="Synlighed Nu samler offentlige tal pr. borger om energi, sundhed, forsvar, fremtid, natur og folkestyre. Hvad hvis målet var borgeren? Uden partifarve.",
        canonical=f"{SITE}/",
        body=body,
        json_ld=HOME_LD,
        audio_slug=AUDIO_SLUG["home"],
        page_script="/js/forside-gaet.js",
    )


def danish_int(value: int) -> str:
    return f"{value:,}".replace(",", ".")


def danish_one_decimal(value: float) -> str:
    return f"{value:.1f}".replace(".", ",")


DST_OFF29 = "https://www.statistikbanken.dk/OFF29"
ENS_STAT = "https://ens.dk/analyser-og-statistik/aarlig-energistatistik"
ENS_PDF = "https://ens.dk/media/8794/download"
OFF29_ALL_MIO_2025 = 1_472_839
ENERGI_GWH_2025 = 143_884


def cofog_segment(label: str, mio: int, total: int, color: str) -> dict:
    share = f"{mio / total * 100:.1f}".replace(".", ",") + " %"
    return {
        "label": label,
        "value": mio,
        "share": share,
        "amount": f"{danish_int(mio)} mio. kr.",
        "year": "2025",
        "source": DST_OFF29,
        "source_label": "Danmarks Statistik, OFF29",
        "color": color,
    }


def pct_segment(label: str, pct: str, color: str) -> dict:
    return {
        "label": label,
        "value": float(pct.replace(",", ".")),
        "share": pct + " %",
        "amount": "andel af indenlandsk elforsyning",
        "year": "2025",
        "source": ENS_PDF,
        "source_label": "Energistyrelsen, Energistatistik 2025, figur 17",
        "color": color,
    }


def ext(url: str, label: str) -> str:
    return f'<a href="{url}" target="_blank" rel="noopener noreferrer">{label}</a>'


ENERGI_INVEST_KILDER = (
    ext("https://cdn2.gopublic.dk/kefm/Media/639305196738146647/energi-og-forsyningspolitisk-redegoerelse-2026.pdf", "KEFM 2026")
    + ", "
    + ext("https://www.greenpowerdenmark.dk/nyheder/elnetselskaberne-fordobler-deres-investeringer-lokale-elnet", "Green Power Denmark")
    + ", "
    + ext("https://www.energinet.dk/media/2andqzbo/energinet-integreret-a-rsrapport-2025-web.pdf", "Energinet")
    + ", "
    + ext("https://danskfjernvarme.dk/aktuelt/nyheder/2024/elektrificeringen-tager-fart-i-fjernvarmen", "Dansk Fjernvarme")
    + ", "
    + ext("https://ens.dk/media/8490/download", "Energistyrelsen")
    + ", "
    + ext("https://www.biogas.dk/wp-content/uploads/2025/11/Biogas-Outlook-2025-09-02.pdf", "Biogas Danmark")
    + ", "
    + ext("https://eudp.dk/om-eudp", "EUDP")
)


def kroner_segment(
    label: str,
    mia: int,
    total: int,
    color: str,
    source_label: str,
    source: str = "",
    source_links: list | None = None,
) -> dict:
    share = danish_one_decimal(mia / total * 100) + " %"
    return {
        "label": label,
        "value": mia,
        "share": share,
        "amount": f"{mia} mia. kr.",
        "year": "2006–2026",
        "source": source,
        "source_label": source_label,
        "source_links": source_links or [],
        "color": color,
    }


DONUTS = {
    "energi-investering": {
        "title": "Danmarks grønne investeringer 2006-2026",
        "lead": "Tryk på et felt eller på midten af cirklen. Tallene er det samlede skøn for grønne investeringer i 2006–2026.",
        "note": "Delposterne summer til 405 mia. kr. Andelene er regnet af den sum.",
        "segments": [
            kroner_segment(
                "Vind (havvind og landvind)",
                105,
                405,
                "#1d4ed8",
                "KEFM, 2026. Anker for kapaciteten. 105 mia. kr. er et skøn.",
                "https://cdn2.gopublic.dk/kefm/Media/639305196738146647/energi-og-forsyningspolitisk-redegoerelse-2026.pdf",
            ),
            kroner_segment(
                "Udbygning af elnettet",
                95,
                405,
                "#0e7490",
                "Green Power Denmark og Energinet. Ankre for årlige investeringer. 95 mia. kr. er et skøn.",
                source_links=[
                    ("Green Power Denmark, 2024", "https://www.greenpowerdenmark.dk/nyheder/elnetselskaberne-fordobler-deres-investeringer-lokale-elnet"),
                    ("Energinet, årsrapport 2025", "https://www.energinet.dk/media/2andqzbo/energinet-integreret-a-rsrapport-2025-web.pdf"),
                ],
            ),
            kroner_segment(
                "Fjernvarme (grøn omstilling)",
                80,
                405,
                "#b45309",
                "Dansk Fjernvarme / Energistyrelsen, 2024. Anker for kapaciteten. 80 mia. kr. er et skøn.",
                "https://danskfjernvarme.dk/aktuelt/nyheder/2024/elektrificeringen-tager-fart-i-fjernvarmen",
            ),
            kroner_segment(
                "Sol (solceller, parker og tage)",
                42,
                405,
                "#d97706",
                "Energistyrelsen. Anker for kapaciteten. 42 mia. kr. er et skøn.",
                "https://ens.dk/media/8490/download",
            ),
            kroner_segment(
                "Øvrige: biogas, forskning, tilskud, PtX og jordvarme",
                78,
                405,
                "#0f766e",
                "Biogas Danmark og EUDP. 78 mia. kr. er et skøn.",
                source_links=[
                    ("Biogas Danmark", "https://www.biogas.dk/wp-content/uploads/2025/11/Biogas-Outlook-2025-09-02.pdf"),
                    ("EUDP", "https://eudp.dk/om-eudp"),
                ],
            ),
            kroner_segment(
                "Batterier (parker og husstande)",
                5,
                405,
                "#334155",
                "Modo Energy for kapaciteten. 5 mia. kr. er et skøn.",
                "https://modoenergy.com/research/en/denmark-bess-buildout-2026-co-location-grid-connections-forecast-2030",
            ),
        ],
    },
    "energi": {
        "title": "Hvor kommer strømmen fra?",
        "lead": "Tryk på et felt eller på midten af cirklen. Figuren viser, hvordan den indenlandske elforsyning fordelte sig i 2025.",
        "note": "Andelene er Energistyrelsens offentliggjorte procenter. De summer til 100,0 %.",
        "segments": [
            pct_segment("Sol og vind", "59,0", "#1d4ed8"),
            pct_segment("Nettoimport af el", "18,6", "#3b82f6"),
            pct_segment("Anden vedvarende energi", "16,5", "#0f766e"),
            pct_segment("Affald, ikke bionedbrydeligt", "2,4", "#b45309"),
            pct_segment("Kul og koks", "1,7", "#334155"),
            pct_segment("Naturgas", "1,2", "#e07a6a"),
            pct_segment("Olieprodukter", "0,6", "#64748b"),
        ],
    },
    "sundhed": {
        "title": "Sådan fordeler sundhedsudgifterne sig",
        "lead": "Tryk på et felt eller på midten af cirklen. Tallene er offentlige udgifter til sundhedsvæsenet i 2025.",
        "note": "Cirklen viser 257,8 mia. kr. til sundhed i 2025 efter Danmarks Statistiks opgørelse af offentlige udgifter efter formål. Tallene længere nede kommer fra en anden opgørelse: 242,6 mia. kr. Læs om forskellen under definitioner.",
        "segments": [
            cofog_segment("Hospitalstjenester", 172966, 257796, "#0f766e"),
            cofog_segment("Ambulant behandling", 44650, 257796, "#14b8a6"),
            cofog_segment("Øvrige sundhedsudgifter", 15947, 257796, "#115e59"),
            cofog_segment("Medicinske produkter og udstyr", 14953, 257796, "#0e7490"),
            cofog_segment("F&U inden for sundhed", 5072, 257796, "#5c6b7e"),
            cofog_segment("Offentligt sundhedsvæsen", 4209, 257796, "#334155"),
        ],
    },
    "forsvar": {
        "title": "Sådan fordeler forsvarsudgifterne sig",
        "lead": "Tryk på et felt eller på midten af cirklen. Tallene er offentlige udgifter til forsvar i 2025.",
        "note": "Cirklen viser 67,2 mia. kr. til forsvar i 2025. Afrundingen af delposterne står under definitioner.",
        "segments": [
            cofog_segment("Militært forsvar", 52743, 67210, "#334155"),
            cofog_segment("Militærhjælp til udlandet", 12478, 67210, "#64748b"),
            cofog_segment("Civilforsvar", 1356, 67210, "#0f766e"),
            cofog_segment("Forsvar i.a.n.", 623, 67210, "#94a3b8"),
            cofog_segment("F&U inden for forsvar", 11, 67210, "#b45309"),
        ],
    },
    "fremtiden": {
        "title": "Uddannelse, familie og bolig",
        "lead": "Tryk på et felt eller på midten af cirklen. Tallene er offentlige udgifter i 2025 til undervisning, familie og børn samt bolig.",
        "note": "Cirklen viser 313,8 mia. kr. i 2025 efter Danmarks Statistiks opgørelse af offentlige udgifter efter formål. Tallene længere nede kommer fra en anden opgørelse: 323,7 mia. kr. Læs om forskellen under definitioner.",
        "segments": [
            cofog_segment("Familie og børn", 125252, 313777, "#b45309"),
            cofog_segment("Folkeskolen og lign.", 77425, 313777, "#d97706"),
            cofog_segment("Videregående uddannelse", 44338, 313777, "#92400e"),
            cofog_segment("Ungdomsuddannelser", 40318, 313777, "#c2410c"),
            cofog_segment("Bolig", 17558, 313777, "#0f766e"),
            cofog_segment("Øvrig undervisning", 5895, 313777, "#5c6b7e"),
            cofog_segment("Undervisning uden for niveau", 2991, 313777, "#334155"),
        ],
    },
    "natur": {
        "title": "Miljøbeskyttelse og landbrug",
        "lead": "Tryk på et felt eller på midten af cirklen. Tallene er offentlige udgifter i 2025 til miljøbeskyttelse og til landbrug, skovbrug, fiskeri og jagt.",
        "note": "Cirklen viser 21,1 mia. kr. i 2025 til miljøbeskyttelse og landbrug m.v. Afrundingerne står under definitioner.",
        "segments": [
            cofog_segment("Biodiversitet og landskab", 7953, 21118, "#047857"),
            cofog_segment("Landbrug, skovbrug, fiskeri og jagt", 7142, 21118, "#65a30d"),
            cofog_segment("Miljøbeskyttelse i.a.n.", 3741, 21118, "#0f766e"),
            cofog_segment("Forureningsbekæmpelse", 769, 21118, "#b45309"),
            cofog_segment("Affaldshåndtering", 519, 21118, "#334155"),
            cofog_segment("Spildevandshåndtering", 518, 21118, "#0e7490"),
            cofog_segment("F&U inden for miljø", 475, 21118, "#5c6b7e"),
        ],
    },
    "folkestyre": {
        "title": "Sådan fordeler de generelle offentlige tjenester sig",
        "lead": "Tryk på et felt eller på midten af cirklen. Tallene er offentlige udgifter i 2025 til generelle offentlige tjenester.",
        "note": "Totalen er 178.787 mio. kr. Overførsler af generel art er 0 mio. kr. i 2025 og er ikke tegnet som et felt.",
        "segments": [
            cofog_segment("Udøvende og lovgivende organer, skat og finans", 52367, 178787, "#0e7490"),
            cofog_segment("Grundforskning", 39994, 178787, "#155e75"),
            cofog_segment("Generelle offentlige tjenester i.a.n.", 28600, 178787, "#0f766e"),
            cofog_segment("Offentlig gæld", 24992, 178787, "#334155"),
            cofog_segment("Økonomisk bistand til udlandet", 22375, 178787, "#1d4ed8"),
            cofog_segment("Generelle tjenester", 10026, 178787, "#5c6b7e"),
            cofog_segment("F&U inden for generelle tjenester", 433, 178787, "#b45309"),
        ],
    },
}


def donut_center(key: str, chart: dict) -> dict:
    if key == "energi-investering":
        total = sum(int(segment["value"]) for segment in chart["segments"])
        central = sum(
            int(segment["value"])
            for segment in chart["segments"]
            if segment["label"] in {
                "Vind (havvind og landvind)",
                "Udbygning af elnettet",
                "Fjernvarme (grøn omstilling)",
            }
        )
        label = f"{total} mia. kr."
        per_person = danish_int(round(total * 1_000_000_000 / 6_000_000))
        share = danish_one_decimal(central / total * 100)
        detail = (
            f"<strong>{label}</strong>"
            f"<p>{label} samlet 2006-2026</p>"
            f"<p>ca. {per_person} kr. pr. dansker</p>"
            f"<p>{share} % ({central} mia. kr.) går til store centrale anlæg og net: vind, elnet og fjernvarme</p>"
            f"<p>Kilder: {ENERGI_INVEST_KILDER}</p>"
        )
        return {
            "label": label,
            "detail": detail,
            "aria": f"Vis totalen, {label} samlet 2006-2026",
        }

    if key == "energi":
        twh = round(ENERGI_GWH_2025 / 1000)
        label = f"ca. {twh} TWh"
        detail = (
            "<strong>Indenlandsk elforsyning</strong>"
            f"<p>{label} · {danish_int(ENERGI_GWH_2025)} GWh</p>"
            f'<p>2025. Kilde: <a href="{ENS_PDF}" target="_blank" rel="noopener">'
            "Energistyrelsen, Energistatistik 2025</a></p>"
        )
        return {
            "label": label,
            "detail": detail,
            "aria": f"Vis totalen, indenlandsk elforsyning 2025, {label}",
        }

    total_mio = sum(int(segment["value"]) for segment in chart["segments"])
    label = f"{danish_one_decimal(total_mio / 1000)} mia. kr."
    share = "1,43" if key == "natur" else danish_one_decimal(total_mio / OFF29_ALL_MIO_2025 * 100)
    detail = (
        f"<strong>{label}</strong>"
        f"<p>{share} % af alle offentlige udgifter</p>"
        f'<p>2025. Kilde: <a href="{DST_OFF29}" target="_blank" rel="noopener">'
        "Danmarks Statistik, OFF29</a></p>"
    )
    return {
        "label": label,
        "detail": detail,
        "aria": f"Vis totalen, {label}, {share} % af alle offentlige udgifter",
    }


SHORT_LABELS = {
    "Vind (havvind og landvind)": "Vind",
    "Udbygning af elnettet": "Elnet",
    "Fjernvarme (grøn omstilling)": "Fjernvarme",
    "Sol (solceller, parker og tage)": "Sol",
    "Øvrige: biogas, forskning, tilskud, PtX og jordvarme": "Øvrige",
    "Batterier (parker og husstande)": "Batterier",
    "Nettoimport af el": "Nettoimport",
    "Anden vedvarende energi": "Andet VE",
    "Affald, ikke bionedbrydeligt": "Affald",
    "Kul og koks": "Kul",
    "Olieprodukter": "Olie",
    "Hospitalstjenester": "Hospitaler",
    "Ambulant behandling": "Ambulant",
    "Øvrige sundhedsudgifter": "Øvrig sundhed",
    "Medicinske produkter og udstyr": "Medicin",
    "F&U inden for sundhed": "F&U sundhed",
    "Offentligt sundhedsvæsen": "Off. sundhed",
    "Militært forsvar": "Militært",
    "Militærhjælp til udlandet": "Militærhjælp",
    "F&U inden for forsvar": "F&U forsvar",
    "Folkeskolen og lign.": "Folkeskolen",
    "Videregående uddannelse": "Videregående",
    "Øvrig undervisning": "Øvrig undervisning",
    "Undervisning uden for niveau": "Uden niveau",
    "Biodiversitet og landskab": "Biodiversitet",
    "Landbrug, skovbrug, fiskeri og jagt": "Landbrug m.v.",
    "Miljøbeskyttelse i.a.n.": "Miljø i.a.n.",
    "Forureningsbekæmpelse": "Forurening",
    "Affaldshåndtering": "Affald",
    "Spildevandshåndtering": "Spildevand",
    "F&U inden for miljø": "F&U miljø",
    "Udøvende og lovgivende organer, skat og finans": "Styre og skat",
    "Generelle offentlige tjenester i.a.n.": "Tjenester i.a.n.",
    "Økonomisk bistand til udlandet": "Bistand",
    "Generelle tjenester": "Tjenester",
    "F&U inden for generelle tjenester": "F&U",
}


def donut_html(key: str) -> str:
    chart = DONUTS[key]
    center = donut_center(key, chart)
    items = []
    for segment in chart["segments"]:
        if segment.get("source_links"):
            linked = ", ".join(
                f'<a href="{url}" target="_blank" rel="noopener">{label}</a>'
                for label, url in segment["source_links"]
            )
            source_html = f"Kilder: {linked}. {segment['source_label']}"
        elif segment["source"]:
            source_html = (
                f"Kilde: <a href=\"{segment['source']}\" target=\"_blank\" rel=\"noopener\">"
                f"{segment['source_label']}</a>"
            )
        else:
            source_html = f"Kilder: {segment['source_label']}"
        detail = (
            f"<strong>{segment['label']}</strong>"
            f"<p>{segment['share']} · {segment['amount']}</p>"
            f"<p>{segment['year']}. {source_html}</p>"
        )
        center_value = (
            segment["share"]
            if str(segment["amount"]).startswith("andel")
            else segment["amount"]
        )
        short = SHORT_LABELS.get(segment["label"], segment["label"])
        items.append(
            "<li><button type=\"button\" "
            f"data-value=\"{segment['value']}\" data-color=\"{segment['color']}\" "
            f"data-detail=\"{escape(detail, quote=True)}\" "
            f"data-label=\"{escape(segment['label'] + ', ' + segment['share'], quote=True)}\" "
            f"data-center-value=\"{escape(center_value, quote=True)}\" "
            f"data-center-short=\"{escape(short, quote=True)}\" "
            f"data-center-share=\"{escape(segment['share'], quote=True)}\" "
            f"aria-pressed=\"false\">"
            f"<span class=\"share-swatch\" style=\"background:{segment['color']}\"></span>"
            f"<span>{segment['label']}</span>"
            f"<span>{segment['share']}</span>"
            "</button></li>"
        )
    legend = "\n          ".join(items)
    return f"""
    <section class="section share-band" aria-labelledby="andel-{key}">
      <div class="wrap share-layout">
        <div>
          <p class="kicker">Andele</p>
          <h2 id="andel-{key}">{chart['title']}</h2>
          <p>{chart['lead']}</p>
          <p class="donut-note">{chart['note']}</p>
        </div>
        <div class="share-donut" data-donut data-center-detail="{escape(center['detail'], quote=True)}" data-center-label="{escape(center['label'], quote=True)}" data-center-aria="{escape(center['aria'], quote=True)}">
          <svg viewBox="0 0 42 42" role="group" aria-label="{chart['title']}">
            <circle cx="21" cy="21" r="15.9155" fill="none" stroke="#e7e1d6" stroke-width="7.2"></circle>
            <g class="share-center" tabindex="0" role="button" aria-pressed="false" aria-label="{escape(center['aria'], quote=True)}">
              <circle cx="21" cy="21" r="12.15"></circle>
              <text class="share-center-value" x="21" y="21.35" text-anchor="middle" font-size="2.35">{escape(center['label'])}</text>
              <text class="share-center-short" x="21" y="21.35" text-anchor="middle" font-size="1.85"></text>
              <text class="share-center-share" x="21" y="21.35" text-anchor="middle" font-size="1.7"></text>
            </g>
          </svg>
          <p class="share-center-status" aria-live="polite">{escape(center['label'])}</p>
          <div class="share-readout" aria-live="polite"></div>
          <ul class="share-legend">
          {legend}
          </ul>
        </div>
      </div>
    </section>
"""


def jump_links(links: list[tuple[str, str]]) -> str:
    items = "".join(f'<a href="{href}">{label}</a>' for href, label in links)
    return f"""
    <nav class="jump-links" aria-label="Hop til afsnit">
      <div class="wrap">{items}</div>
    </nav>
"""


def circle_page(
    *,
    key: str,
    title: str,
    description: str,
    kicker: str,
    h1: str,
    lead: str,
    film: str,
    content: str,
    page_script: str = "",
    donut_key: str = "",
    jumps: list[tuple[str, str]] | None = None,
) -> str:
    top_donut = donut_html(donut_key or key)
    jump_html = jump_links(jumps) if jumps else ""
    body = f"""
    <section class="hero page-hero">
      <div class="wrap">
        <p class="crumb"><a href="/">Synlighed Nu</a> · {kicker}</p>
        <h1>{h1}</h1>
        <p class="lede">{lead}</p>
      </div>
    </section>
    {jump_html}
    {figure_box(key)}
    {top_donut}
    {film_html(film, "Se filmen", f"Film om {kicker}")}
    {content}
    <section class="section section-alt">
      <div class="wrap">
        <h2>Følg tallene hos SynlighedNu</h2>
        <p>Hvad hvis vi undersøgte det, du undrer dig over? Skriv til <a href="mailto:{EMAIL}">kontakt@synlighed.nu</a>, eller følg os på <a href="{X_URL}" rel="noopener noreferrer">X</a>.</p>
        <div class="cta-row">
          <a class="btn btn-dark" href="{X_URL}" rel="noopener noreferrer">Følg @SynlighedNu på X</a>
          <a class="btn btn-line" href="/">Tilbage til forsiden</a>
        </div>
      </div>
    </section>
"""
    return layout(
        current=key,
        title=title,
        description=description,
        canonical=f"{SITE}/{key}",
        body=body,
        json_ld=dumps_ld(VIDEOS[film]),
        page_script=page_script,
        audio_slug=AUDIO_SLUG[key],
    )


def energi() -> str:
    content = donut_html("energi") + """
    <section class="section">
      <div class="wrap">
        <h2 id="noegletal">Hvad betyder 405 mia. kr. for dig?</h2>
        <div class="stats">
          <div class="stat"><strong>405 mia. kr.</strong><span>Samlet skøn 2006–2026</span></div>
          <div class="stat"><strong>~67.500 kr.</strong><span>Samlet pr. dansker i perioden 2006–2026</span></div>
          <div class="stat"><strong>~270.000 kr.</strong><span>Familie på 4 over 20 år</span></div>
          <div class="stat"><strong>Ikke årligt</strong><span>Lægges ikke oven i de andre cirkler</span></div>
        </div>
        <p>Det er, hvad grøn strøm og varme i 2006–2026 svarer til pr. person, betalt over elregning, varmeregning, skat og private investeringer. Ingen dansk myndighed udgiver én samlet 20-årsopgørelse. Tallene er et ærligt udgangspunkt, forankret i officielle statistikker, ikke en endelig facitliste. Ankre for delposterne: """ + ENERGI_INVEST_KILDER + """.</p>
        <div class="callout callout-warn">
          Derudover koster det penge at beskytte elnettet, havkablerne og radarerne. De udgifter er ikke med i de 405 mia. kr.
        </div>
      </div>
    </section>

    <section class="section section-alt" id="sammenlign">
      <div class="wrap">
        <h2 id="laes-videre">Læs videre om energi</h2>
        <div class="cards">
          <article class="card">
            <h3>Ni energiløsninger</h3>
            <p>Et nøgternt overblik over ni måder at skaffe strøm, balance, varme og lagring. Vi udpeger ikke én vinder. Tallene står åbent, og kilderne står nederst.</p>
            <p><a class="btn btn-line" href="/energi/loesninger">Læs mere</a></p>
          </article>
          <article class="card" id="omraader">
            <h3>Ti områder i energicirklen</h3>
            <p>Se, hvordan de 405 mia. kr. fordeler sig på ti områder, fra vind og elnet til fjernvarme, sol og batterier.</p>
            <p><a class="btn btn-line" href="/energi/omraader">Læs mere</a></p>
          </article>
          <article class="card" id="klimamaal">
            <h3>Hvor langt er vi i klimamålene?</h3>
            <p>Danmark var i 2024 nået ca. 53 % ned i drivhusgasudledning siden 1990 (36,6 mio. ton mod 78,5 mio. ton). De nemmeste procenter er taget. Den største og dyreste del ligger stadig foran os.</p>
            <p><a class="btn btn-line" href="/energi/klimamaal">Læs mere</a></p>
          </article>
          <article class="card" id="forude">
            <h3>Hvad venter forude?</h3>
            <p>Kommer der flere elledninger, og hvem betaler? Her er planerne for elnettet, 2035-målet og lagring af CO₂.</p>
            <p><a class="btn btn-line" href="/energi/forude">Læs mere</a></p>
          </article>
          <article class="card" id="regnskabet">
            <h3>Det der ikke står i energiregnskabet</h3>
            <p>Ingen opgør samlet, hvad beskyttelsen af centraliseret energiinfrastruktur koster på tværs af forsvar, beredskab og elregningen.</p>
            <p><a class="btn btn-line" href="/energi/regnskabet">Læs mere</a></p>
          </article>
          <article class="card" id="agilt">
            <h3>Hvad hvis vi byggede mere agilt?</h3>
            <p>Vi har ikke brug for flere subsidier til det gamle system. Vi har brug for synlighed, lokale løsninger og ærlige regnestykker.</p>
            <p><a class="btn btn-line" href="/energi/agilt">Læs mere</a></p>
          </article>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <h2>Uden for Danmark, holdt adskilt</h2>
        <p>Klimabistanden i 2026 er ca. 5,5 mia. kr. (""" + ext("https://um.dk/media/zombru4z/udviklingspolitiske-prioriteter-2026.pdf", "Udenrigsministeriet") + """; FFL26: 5.469,3 mio. kr.). Beløbet ligger uden for de 405 mia. kr.</p>
        <ul class="list-clean">
          <li>Danmark hentede 12,1 mia. kr. hjem fra EU’s genopretningsfond, men er nettobidragyder ved tilbagebetalingen 2028–2058. Kilde: """ + ext("https://fm.dk/nyheder/nyhedsarkiv/2026/juni/danmark-gennemfoerer-genopretningsplan-som-foerste-land-i-eu/", "Finansministeriet") + """.</li>
          <li>Bloktilskuddet til Grønland er 4,5 mia. kr. i 2026. Det er et frit tilskud, ikke øremærket grøn omstilling. Kilde: """ + ext("https://fm.dk/media/andhpdrs/7-finansministeriet.pdf", "Finansloven 2026") + """.</li>
          <li>En 95 % dansk statsgaranti til vandkraft ved Nuuk er en garanti, ikke et direkte tilskud. Kilde: """ + ext("https://fm.dk/nyheder/nyhedsarkiv/2025/januar/regeringen-og-naalakkersuisut-underskriver-principaftale-om-et-finansieringsbidrag-fra-den-danske-stat-til-vandkraftprojektet-ved-buksefjorden-i-groenland/", "Finansministeriet") + """.</li>
        </ul>
      </div>
    </section>

    <section class="section section-alt">
      <div class="wrap sources">
        <h2>Kilder</h2>
        <p>Tallene bygger bl.a. på Energistyrelsen, Energinet og Finansloven. <a href="/metode">Se alle kilder og metode</a></p>
      </div>
    </section>
"""
    return circle_page(
        key="energi",
        title="Elpris, elafgift, solceller og elnet | Synlighed Nu",
        description="Elpris, elafgift, solceller og elnet: se hvad Danmarks grønne energiinvesteringer koster pr. borger, og hvad målet er for den, der betaler regningen.",
        kicker="Energi",
        h1="Energi",
        lead="405 mia. kr. i grønne investeringer over 20 år. Hvad hvis vi lærte af de første 20 år, før de næste hundreder af milliarder bindes?",
        film="synlighednu-energicirklen-16x9",
        content=content,
        donut_key="energi-investering",
        jumps=[
            ("#andel-energi-investering", "Investeringer"),
            ("#andel-energi", "Strømmen"),
            ("#noegletal", "405 mia. kr."),
            ("/energi/loesninger", "Ni løsninger"),
            ("/energi/omraader", "Ti områder"),
            ("/energi/klimamaal", "Klimamål"),
            ("/energi/forude", "Forude"),
            ("/energi/regnskabet", "Regnskabet"),
            ("/energi/agilt", "Agilt"),
        ],
    )



def energi_subpage(*, slug: str, title: str, description: str, heading: str, content: str, page_script: str = "") -> str:
    body = f"""
    <section class="hero page-hero">
      <div class="wrap">
        <p class="crumb"><a href="/">Synlighed Nu</a> · <a href="/energi">Energi</a></p>
        <p><a href="/energi">Tilbage til Energi</a></p>
        <h1>{heading}</h1>
      </div>
    </section>
    {content}
    <section class="section">
      <div class="wrap">
        <p><a class="btn btn-line" href="/energi">Tilbage til Energi</a></p>
      </div>
    </section>
    <section class="section section-alt">
      <div class="wrap sources">
        <h2>Kilder</h2>
        <p>Tallene bygger bl.a. på Energistyrelsen, Energinet og Finansloven. <a href="/metode">Se alle kilder og metode</a></p>
      </div>
    </section>
"""
    return layout(
        current="energi",
        title=title,
        description=description,
        canonical=f"{SITE}/energi/{slug}",
        body=body,
        page_script=page_script,
        audio_slug=f"energi-{slug}",
    )


def energi_loesninger() -> str:
    return energi_subpage(
        slug="loesninger",
        title="Ni energiløsninger | Synlighed Nu",
        description="Ni energiløsninger: et nøgternt overblik over måder at skaffe strøm, balance, varme og lagring. Tallene står åbent.",
        heading="Ni energiløsninger",
        content=(ROOT / "tools" / "energi_sammenlign.html").read_text(encoding="utf-8"),
        page_script="/js/energi.js",
    )


def energi_omraader() -> str:
    return energi_subpage(
        slug="omraader",
        title="Ti områder i energicirklen | Synlighed Nu",
        description="Ti områder i energicirklen: vind, elnet, fjernvarme, sol og de øvrige poster bag de 405 mia. kr.",
        heading="Ti områder i energicirklen",
        content="""
    <section class="section section-alt">
      <div class="wrap">
        <div class="table-wrap anker-wrap">
          <table class="anker-table">
            <thead>
              <tr><th>Område</th><th class="num">Udgangspunkt</th><th class="num">Spænd</th><th>Officielt anker</th></tr>
            </thead>
            <tbody>
              <tr><td data-label="Område">Vind</td><td class="num" data-label="Udgangspunkt">105 mia. kr.</td><td class="num" data-label="Spænd">80–135</td><td data-label="Officielt anker">Ultimo 2025: 2.636 MW havvind og 4.873 MW landvind (""" + ext("https://cdn2.gopublic.dk/kefm/Media/639305196738146647/energi-og-forsyningspolitisk-redegoerelse-2026.pdf", "KEFM, 2026") + """).</td></tr>
              <tr><td data-label="Område">Elnettet</td><td class="num" data-label="Udgangspunkt">95 mia. kr.</td><td class="num" data-label="Spænd">70–125</td><td data-label="Officielt anker">Distributionsselskaberne investerede 5,6 mia. kr. i 2024 (""" + ext("https://www.greenpowerdenmark.dk/nyheder/elnetselskaberne-fordobler-deres-investeringer-lokale-elnet", "Green Power Denmark") + """). Energinet investerede 8,5 mia. kr. i 2025 (""" + ext("https://www.energinet.dk/media/2andqzbo/energinet-integreret-a-rsrapport-2025-web.pdf", "Energinet, årsrapport 2025") + """).</td></tr>
              <tr><td data-label="Område">Fjernvarme</td><td class="num" data-label="Udgangspunkt">80 mia. kr.</td><td class="num" data-label="Spænd">55–115</td><td data-label="Officielt anker">2.218 MW el-baseret varmeproduktion – en tredobling på fem år (""" + ext("https://danskfjernvarme.dk/aktuelt/nyheder/2024/elektrificeringen-tager-fart-i-fjernvarmen", "Dansk Fjernvarme / Energistyrelsen, 2024") + """).</td></tr>
              <tr><td data-label="Område">Sol</td><td class="num" data-label="Udgangspunkt">42 mia. kr.</td><td class="num" data-label="Spænd">32–55</td><td data-label="Officielt anker">Pr. 30. september 2026: 175.455 anlæg på 5.468 MW (""" + ext("https://ens.dk/media/8490/download", "Energistyrelsen") + """).</td></tr>
              <tr><td data-label="Område">Biogas</td><td class="num" data-label="Udgangspunkt">28 mia. kr.</td><td class="num" data-label="Spænd">14–40</td><td data-label="Officielt anker">""" + ext("https://www.biogas.dk/wp-content/uploads/2025/11/Biogas-Outlook-2025-09-02.pdf", "Biogas Danmark") + """ opgør 12 mia. kr. i anlæg frem til 2024; dertil kommer offentlig støtte.</td></tr>
              <tr><td data-label="Område">Forskning</td><td class="num" data-label="Udgangspunkt">20 mia. kr.</td><td class="num" data-label="Spænd">14–28</td><td data-label="Officielt anker">""" + ext("https://eudp.dk/om-eudp", "EUDP") + """ har siden 2007 støttet over 1.300 projekter med 7 mia. kr.</td></tr>
              <tr><td data-label="Område">Tilskud</td><td class="num" data-label="Udgangspunkt">12 mia. kr.</td><td class="num" data-label="Spænd">7–18</td><td data-label="Officielt anker">""" + ext("https://ens.dk/tilskud-og-puljer/tilskuds-stoetteordninger/bygningspuljen-opsplittet-i-puljer", "Bygningspuljen") + """, """ + ext("https://ens.dk/tilskud-og-puljer/tilskuds-stoetteordninger/varmepumpepuljen", "Varmepumpepuljen") + """ og grøn """ + ext("https://skat.dk/borger/fradrag/servicefradrag/haandvaerkerfradrag", "BoligJobordning") + """.</td></tr>
              <tr><td data-label="Område">Brint og PtX</td><td class="num" data-label="Udgangspunkt">10 mia. kr.</td><td class="num" data-label="Spænd">5–18</td><td data-label="Officielt anker">Kun faktisk afholdte og fast besluttede investeringer frem til 2026, bl.a. """ + ext("https://eifo.dk/videnshub/verdens-stoerste-e-metanolanlaeg-i-kassoe", "Kassø") + """.</td></tr>
              <tr><td data-label="Område">Jordvarme</td><td class="num" data-label="Udgangspunkt">8 mia. kr.</td><td class="num" data-label="Spænd">5–13</td><td data-label="Officielt anker">Geotermi og private jordvarmeanlæg. Luftvarmepumper er holdt ude.</td></tr>
              <tr><td data-label="Område">Batterier</td><td class="num" data-label="Udgangspunkt">5 mia. kr.</td><td class="num" data-label="Spænd">2–10</td><td data-label="Officielt anker">Storskala når ca. 430 MW i 2026 (""" + ext("https://modoenergy.com/research/en/denmark-bess-buildout-2026-co-location-grid-connections-forecast-2030", "Modo Energy") + """). Elbilbatterier er ikke talt med.</td></tr>
            </tbody>
          </table>
        </div>
        <p class="muted">Historisk driftsstøtte (PSO) er holdt ude af vind. Energinets kommende plan om 14 elmotorveje ligger efter 2026 og er ikke medregnet.</p>
      </div>
    </section>
""",
        page_script="",
    )


def energi_klimamaal() -> str:
    return energi_subpage(
        slug="klimamaal",
        title="Hvor langt er vi i klimamålene? | Synlighed Nu",
        description="Klimamål og status: hvor langt Danmark er nået i drivhusgasudledningen, og hvad KF26 og Klimarådet skriver.",
        heading="Hvor langt er vi i klimamålene?",
        content="""
    <section class="section">
      <div class="wrap">
        <p>Danmark var i 2024 nået ca. 53 % ned i drivhusgasudledning siden 1990 (36,6 mio. ton mod 78,5 mio. ton). Kilde: """ + ext("https://cdn2.gopublic.dk/kefm/Media/639247150642297534/KF26_Del1.pdf", "Klimastatus og -fremskrivning 2026") + """. De nemmeste procenter er taget. Den største og dyreste del ligger stadig foran os.</p>
        <div class="table-wrap stack-wrap">
          <table class="stack-table">
            <thead>
              <tr><th>År</th><th>Mål</th><th>KF26-skøn</th><th>Status</th></tr>
            </thead>
            <tbody>
              <tr><td data-label="År">2025</td><td data-label="Mål">50–54 %</td><td data-label="KF26-skøn">ca. 57 %</td><td data-label="Status">Skønnes opfyldt</td></tr>
              <tr><td data-label="År">2030</td><td data-label="Mål">70 %</td><td data-label="KF26-skøn">ca. 70 %</td><td data-label="Status">Klimarådet: ikke anskueliggjort</td></tr>
              <tr><td data-label="År">2035</td><td data-label="Mål">82 %</td><td data-label="KF26-skøn">ca. 80 %</td><td data-label="Status">Manko på 1,9 mio. ton</td></tr>
              <tr><td data-label="År">2045</td><td data-label="Mål">100 %</td><td data-label="KF26-skøn">ca. 87 %</td><td data-label="Status">Manko på 10,1 mio. ton</td></tr>
              <tr><td data-label="År">2050</td><td data-label="Mål">100 % / 110 %</td><td data-label="KF26-skøn">ca. 89 %</td><td data-label="Status">Manko på 8,9 / 16,7 mio. ton</td></tr>
            </tbody>
          </table>
        </div>
        <p>""" + ext("https://cdn2.gopublic.dk/kefm/Media/639247150642297534/KF26_Del1.pdf", "KF26") + """ skønner en snæver margen på 0,4 mio. ton til 2030-målet. """ + ext("https://klimaraadet.dk/da/rapport/statusrapport-2026", "Klimarådet") + """ vurderer i Statusrapport 2026, at målet ikke længere er anskueliggjort. Det er på ingen måde for sent at tænke mere agilt, netop fordi de største investeringer stadig venter.</p>
      </div>
    </section>
""",
        page_script="",
    )


def energi_forude() -> str:
    return energi_subpage(
        slug="forude",
        title="Hvad venter forude i energien? | Synlighed Nu",
        description="Hvad venter forude: elmotorveje, 2035-målet, CCS-puljer og det lokale elnet.",
        heading="Hvad venter forude?",
        content="""
    <section class="section section-alt">
      <div class="wrap">
        <div class="cards">
          <article class="card"><h3>14 elmotorveje</h3><p class="amount">Op mod 94 mia. kr.</p><p>""" + ext("https://www.energinet.dk/om-nyheder/nyheder/2026/12/16/14-store-projekter-skal-styrke-danmarks-elmotorveje/", "Energinets plan") + """ for 400 kV-nettet frem mod 2036–2041. Betales over elforbrugernes tariffer.</p></article>
          <article class="card"><h3>2035-målet</h3><p class="amount">60 mia. kr.</p><p>4 mia. kr. årligt i 15 år fra 2034. Virkemidlerne er endnu ikke konkret besluttet. Kilde: """ + ext("https://www.kefm.dk/aktuelt/nyheder/2025/dec/regeringen-fastsaetter-et-af-verdens-hoejeste-2035-klimamaal", "Klima-, Energi- og Forsyningsministeriet") + """.</p></article>
          <article class="card"><h3>CCS-puljer</h3><p class="amount">Ca. 38 mia. kr.</p><p>Driftsstøtte pr. lagret ton CO₂. Øger ikke elnettets kapacitet. Kilde: """ + ext("https://ens.dk/sites/ens.dk/files/aftale_om_styrkede_rammevilkaar_for_ccs_i_danmark_af_20._september_2023.pdf", "CCS-aftalen 2023") + """.</p></article>
          <article class="card"><h3>Lokalt elnet</h3><p class="amount">Ca. 8,5 mia. kr./år</p><p>Fra 3,5 mia. kr. i 2022 til 7 mia. kr. i 2025, med udsigt til ca. 8,5 mia. kr. årligt. Kilde: """ + ext("https://greenpowerdenmark.dk/nyheder/elnetselskaber-lytter-til-kundernes-behov-investerer-derefter", "Green Power Denmark") + """.</p></article>
        </div>
        <p>""" + ext("https://borsen.dk/nyheder/virksomheder/radgivere-forsvar-og-oprustning-fylder-ordrebogerne-pa-bekostning-af-gron-omstilling", "Børsen") + """ skriver, med henvisning til AE og COWI, ca. 36 mia. kr. årligt i grønne energiinvesteringer i 2025–2035. Omkring 400 mia. kr. over 11 år er et skøn, som hverken """ + ext("https://www.ae.dk/analyse/2025-09-arbejdskraft-til-groen-omstilling-og-infrastruktur", "AE-analysen") + """ eller Børsen-artiklen skriver. AE-analysen opgør klimasikring til ca. 11 mia. kr./år.</p>
      </div>
    </section>
""",
        page_script="",
    )


def energi_regnskabet() -> str:
    return energi_subpage(
        slug="regnskabet",
        title="Det der ikke står i energiregnskabet | Synlighed Nu",
        description="Sikring af energiinfrastruktur, som ikke står samlet i energiregnskabet.",
        heading="Det der ikke står i energiregnskabet",
        content="""
    <section class="section">
      <div class="wrap">
        <p>Ingen opgør samlet, hvad beskyttelsen af centraliseret energiinfrastruktur koster på tværs af forsvar, beredskab og elregningen.</p>
        <ul class="list-clean">
          <li><strong>""" + ext("https://www.energinet.dk/om-nyheder/nyheder/2025/09/09/energinet-investerer-1-6-mia-kroner-i-oget-sikkerhed-pa-el-og-gasanlaeg/", "Energinet (sep. 2025)") + """:</strong> 1,6 mia. kr. til fysisk og elektronisk sikring af ca. 350 el- og gasanlæg.</li>
          <li><strong>""" + ext("https://www.ft.dk/samling/20251/almdel/kef/spm/153/svar/2200196/3132214.pdf", "Energiø Bornholm (feb. 2026)") + """:</strong> ca. 1,1 mia. kr. over 30 år til afværge af radarforstyrrelser.</li>
          <li><strong>""" + ext("https://www.fmn.dk/globalassets/fmn/dokumenter/fladeplan/-aftaletekst-delaftale-om-en-flaadeplan-under-forsvarsforliget-2024-2033-.pdf", "Flådeplan og overvågning (2025–2026)") + """:</strong> ca. 4 mia. kr. til bl.a. specialskib og undervandsdroner til kritisk undersøisk infrastruktur.</li>
          <li><strong>""" + ext("https://www.kefm.dk/aktuelt/nyheder/2026/feb/yderligere-100-millioner-til-at-goere-beredskabet-i-energi-og-forsyningssektoren-mere-robust", "Totalberedskab (2026)") + """:</strong> 1,2 mia. kr. i akutpakke, heraf 100 mio. kr. direkte til energisektoren.</li>
        </ul>
      </div>
    </section>
""",
        page_script="",
    )


def energi_agilt() -> str:
    return energi_subpage(
        slug="agilt",
        title="Hvad hvis vi byggede mere agilt? | Synlighed Nu",
        description="Synlighed, lokale løsninger og ærlige regnestykker før mere netudbygning.",
        heading="Hvad hvis vi byggede mere agilt?",
        content="""
    <section class="section section-alt">
      <div class="wrap">
        <p>Vi har ikke brug for flere subsidier til det gamle system. Vi har brug for synlighed, lokale løsninger og ærlige regnestykker.</p>
        <div class="steps">
          <article class="step"><h3>Smartere regler før mere kobber</h3><p>Fjern tarif- og regelbarrierer, der straffer lokale batterier, overskudsstrøm og fleksibelt forbrug.</p></article>
          <article class="step"><h3>Batterier som fast alternativ</h3><p>Sammenlign større netudbygning med lokale batterier, varmepumper og lagring, før der gives tilladelse.</p></article>
          <article class="step"><h3>Åbne regnestykker</h3><p>Offentliggør anlægsomkostninger, hvem der betaler, og hvilke alternativer der er vurderet, før beslutningen træffes.</p></article>
        </div>
        <p>Udenlandske pejlemærker peger på, at fleksibilitet kan spare en del af netudbygningen. """ + ext("https://www.agora-energiewende.de/publikationen/kosteneffizienter-ausbau-des-verteilnetzes", "Agora Energiewende") + """ beregner ca. 27 % i det tyske distributionsnet. Der findes endnu intet samlet dansk facit.</p>
      </div>
    </section>
""",
        page_script="",
    )

def sundhed() -> str:
    content = """
    <section class="section">
      <div class="wrap">
        <h2 id="noegletal">Hvad betyder 242,6 mia. kr. om året for dig?</h2>
        <div class="stats">
          <div class="stat"><strong>242,6 mia. kr.</strong><span>Offentlige sundhedsudgifter 2025</span></div>
          <div class="stat"><strong>~40.400 kr.</strong><span>Pr. dansker om året</span></div>
          <div class="stat"><strong>~161.700 kr.</strong><span>Familie på 4 om året</span></div>
          <div class="stat"><strong>2,6 %</strong><span>Til forebyggelse</span></div>
        </div>
        <p>De offentlige udgifter er 83 % af totalen. Med egenbetaling og frivillige forsikringer er de samlede danske sundhedsudgifter 293,3 mia. kr., ca. 48.900 kr. pr. dansker. Fra 2010 til 2025 steg de offentlige udgifter med 80,7 mia. kr. (+49,9 %).</p>
      </div>
    </section>

    <section class="section section-alt">
      <div class="wrap">
        <h2 id="fordeling">Sådan fordeler de 242,6 mia. kr. sig</h2>
        <div class="table-wrap stack-wrap">
          <table class="stack-table">
            <thead><tr><th>Område</th><th class="num">Mia. kr.</th><th class="num">Andel</th><th>Hvad tallet dækker</th></tr></thead>
            <tbody>
              <tr><td data-label="Område">Somatiske hospitaler</td><td data-label="Mia. kr." class="num">111,6</td><td data-label="Andel" class="num">46,0 %</td><td data-label="Hvad tallet dækker">Indlæggelser, operationer, akut og ambulant behandling.</td></tr>
              <tr><td data-label="Område">Pleje og hjemmepleje</td><td data-label="Mia. kr." class="num">57,5</td><td data-label="Andel" class="num">23,7 %</td><td data-label="Hvad tallet dækker">Kommunal sygepleje, hjemmepleje, plejehjem og botilbud.</td></tr>
              <tr><td data-label="Område">Praksis og klinikker</td><td data-label="Mia. kr." class="num">30,2</td><td data-label="Andel" class="num">12,4 %</td><td data-label="Hvad tallet dækker">Almen praksis, speciallæger, terapeuter og tandpleje.</td></tr>
              <tr><td data-label="Område">Medicin og hjælpemidler</td><td data-label="Mia. kr." class="num">13,4</td><td data-label="Andel" class="num">5,5 %</td><td data-label="Hvad tallet dækker">Offentligt tilskud via apoteker og detailhandel.</td></tr>
              <tr><td data-label="Område">Psykiatri</td><td data-label="Mia. kr." class="num">13,4</td><td data-label="Andel" class="num">5,5 %</td><td data-label="Hvad tallet dækker">Psykiatriske hospitaler og ambulante forløb.</td></tr>
              <tr><td data-label="Område">Styring og administration</td><td data-label="Mia. kr." class="num">12,1</td><td data-label="Andel" class="num">5,0 %</td><td data-label="Hvad tallet dækker">Næsten dobbelt så meget som forebyggelse.</td></tr>
              <tr><td data-label="Område">Forebyggelse m.v.</td><td data-label="Mia. kr." class="num">4,5</td><td data-label="Andel" class="num">1,9 %</td><td data-label="Hvad tallet dækker">Særskilte aktører. Målt på funktion er forebyggelse 6,3 mia. kr. (2,6 %).</td></tr>
            </tbody>
          </table>
        </div>
        <p>Målt på funktion går 148,4 mia. kr. (61,1 %) til behandling, 57,3 mia. kr. til sygepleje og pleje, og kun 6,3 mia. kr. til sundhedsfremme og forebyggelse.</p>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <h2 id="fire-tegn">Fire tegn på det samme mønster</h2>
        <div class="steps">
          <article class="step"><h3>2,6 % mod 5,0 %</h3><p>I 2025 gik 6,3 mia. kr. til forebyggelse og 12,1 mia. kr. til styring, ledelse og administration.</p></article>
          <article class="step"><h3>Supersygehuse</h3><p>16 nye sygehusbyggerier startede med en ramme på ca. 42 mia. kr. For Nyt Hospital Nordsjælland steg budgettet 44 %, og tidsplanen skred 6 år.</p></article>
          <article class="step"><h3>+4.900 årsværk</h3><p>Ikke-patientrettede årsværk på sygehusene steg fra 19.700 i 2019 til 24.600 i 2025, mens sygeplejersker kun steg med 537.</p></article>
          <article class="step"><h3>+138.000 over 80 år</h3><p>Antallet af danskere på 80 år og derover vokser fra 360.636 i 2026 til 498.981 i 2040.</p></article>
        </div>
      </div>
    </section>

    <section class="section section-alt">
      <div class="wrap">
        <h2>Den skjulte følgeregning</h2>
        <p>Ingen opgør samlet, hvad markedsføring af usunde produkter og håndkøbsmedicin koster sundhedsvæsenet. Samtidig bruger Danmark kun 6,3 mia. kr. på forebyggelse.</p>
        <ul class="list-clean">
          <li>Reklamer for håndkøbsmedicin er tilladt. Lægemiddelstyrelsen advarede i 2025 med kampagnen “Håndkøbsmedicin er ikke bolcher”.</li>
          <li>Omtrent 80.000 voksne danskere har medicinoverforbrugshovedpine.</li>
          <li>Reklamer for usunde fødevarer bygger stadig i vidt omfang på frivillig selvregulering over for børn.</li>
          <li>Sygdomsbyrden i Danmark (2023) opgør store ekstra sundhedsudgifter ved rygning, svær overvægt, kost, stillesiddende fritid og alkohol. Tallene må ikke blot lægges sammen, men de viser størrelsesordenen.</li>
        </ul>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <h2>Hvad hvis målet var borgeren?</h2>
        <p>Vi reparerer mennesker, vi kunne have holdt sunde.</p>
        <div class="steps">
          <article class="step"><h3>Forebyggelse tæt på borgeren</h3><p>Flyt vægten fra 2,6 % forebyggelse til tidlig opsporing og lokal opfølgning, så færre ender i dyre akutte indlæggelser.</p></article>
          <article class="step"><h3>Enkel digital hjælp</h3><p>Brug teknologi, der fjerner dokumentation i stedet for at skabe mere, så de varme hænder får tiden tilbage.</p></article>
          <article class="step"><h3>Åbne tal</h3><p>Gør ventetider, forebyggelsesandel og resultater synlige, så de løsninger, der virker, kan kopieres.</p></article>
        </div>
      </div>
    </section>

    <section class="section section-alt">
      <div class="wrap sources">
        <h2>Kilder</h2>
        <p>Tallene bygger bl.a. på Danmarks Statistik, Rigsrevisionen og Sundhedsstyrelsen. <a href="/metode">Se alle kilder og metode</a></p>
      </div>
    </section>
"""
    return circle_page(
        key="sundhed",
        title="Ventetid og sundhedsvæsenet | Synlighed Nu",
        description="Ventetid og sundhedsvæsen: se de offentlige sundhedsudgifter pr. borger, hvor lidt der går til forebyggelse, og hvad borgeren får for pengene.",
        kicker="Sundhed",
        h1="Sundhed",
        lead="242,6 mia. kr. om året. Kun 2,6 % går til forebyggelse. Hvad hvis målet var borgeren, før sygdommen eskalerer?",
        film="synlighednu-sundhedscirklen-16x9",
        content=content,
        jumps=[
            ("#andel-sundhed", "Cirklen"),
            ("#noegletal", "242,6 mia. kr."),
            ("#fordeling", "Fordelingen"),
            ("#fire-tegn", "Fire tegn"),
        ],
    )


def forsvar() -> str:
    content = """
    <section class="section">
      <div class="wrap">
        <h2 id="noegletal">Hvad betyder forsvarsudgifterne for dig?</h2>
        <div class="stats">
          <div class="stat"><strong>67,2 mia. kr.</strong><span>Regnskab 2025 · ca. 11.200 kr./dansker</span></div>
          <div class="stat"><strong>92,6 mia. kr.</strong><span>FL 2026 · ca. 15.400 kr./dansker</span></div>
          <div class="stat"><strong>2,0 %</strong><span>Civilforsvar i 2025</span></div>
          <div class="stat"><strong>365 mia. kr.</strong><span>Ekstra ramme 2024–2033</span></div>
        </div>
        <p>På Finansloven 2026 stiger § 12 Forsvarsministeriet til 90,4 mia. kr., mens § 13 Samfundssikkerhed og Beredskab får 2,2 mia. kr. plus 1,2 mia. kr. i akutpakke til totalberedskab. Danmark når ca. 3,5 % af BNP i 2026 efter NATO’s opgørelse. Den ekstraordinære ramme frem mod 2033 svarer til ca. 60.800 kr. pr. dansker.</p>
      </div>
    </section>

    <section class="section section-alt">
      <div class="wrap">
        <h2 id="fordeling">Forsvarscirklen 2025: 67,2 mia. kr.</h2>
        <div class="table-wrap stack-wrap">
          <table class="stack-table">
            <thead><tr><th>Område</th><th class="num">Mia. kr.</th><th class="num">Andel</th><th>Note</th></tr></thead>
            <tbody>
              <tr><td data-label="Område">Materiel, indkøb og drift</td><td data-label="Mia. kr." class="num">26,8</td><td data-label="Andel" class="num">39,9 %</td><td data-label="Note">Rigsrevisionen vurderer, at der manglede overblik over 27 typer væsentligt materiel.</td></tr>
              <tr><td data-label="Område">Løn og personel</td><td data-label="Mia. kr." class="num">13,2</td><td data-label="Andel" class="num">19,6 %</td><td data-label="Note">Ca. 30.400 fuldtidsansatte i forsvaret i 2026K2.</td></tr>
              <tr><td data-label="Område">Investeringer og anlæg</td><td data-label="Mia. kr." class="num">12,8</td><td data-label="Andel" class="num">19,0 %</td><td data-label="Note">Stiger kraftigt i 2026 med Accelerationsfonden.</td></tr>
              <tr><td data-label="Område">Militærhjælp til udlandet</td><td data-label="Mia. kr." class="num">12,5</td><td data-label="Andel" class="num">18,6 %</td><td data-label="Note">Helt overvejende støtte til Ukraine. I 2026 ventes 14,0 mia. kr.</td></tr>
              <tr><td data-label="Område">Civilforsvar</td><td data-label="Mia. kr." class="num">1,4</td><td data-label="Andel" class="num">2,0 %</td><td data-label="Note">Ca. 230 kr. pr. dansker. Parallel til 2,6 % forebyggelse i sundhed.</td></tr>
              <tr><td data-label="Område">F&amp;U og øvrigt</td><td data-label="Mia. kr." class="num">0,6</td><td data-label="Andel" class="num">0,9 %</td><td data-label="Note">Heraf kun 11 mio. kr. til egentlig forsvarsforskning.</td></tr>
            </tbody>
          </table>
        </div>
        <p>Fra 2015 til 2025 steg forsvarsudgifterne fra 22,5 mia. kr. til 67,2 mia. kr. På finansloven 2026 er § 12 alene 90,4 mia. kr.</p>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <h2 id="rammen">Den 10-årige ramme: 365 mia. kr.</h2>
        <div class="bars">
          <div class="bar-row"><div class="bar-label"><span>Forsvarsforliget 2024–2033</span><span>197,5 mia. kr.</span></div><div class="bar-track"><div class="bar-fill" style="width:100%"></div></div></div>
          <div class="bar-row"><div class="bar-label"><span>Accelerationsfonden</span><span>121,8 mia. kr.</span></div><div class="bar-track"><div class="bar-fill" style="width:62%"></div></div></div>
          <div class="bar-row"><div class="bar-label"><span>Yderligere styrkelse (okt. 2025)</span><span>43,4 mia. kr.</span></div><div class="bar-track"><div class="bar-fill" style="width:22%"></div></div></div>
          <div class="bar-row"><div class="bar-label"><span>§ 35-reserve (FL 2026)</span><span>2,3 mia. kr.</span></div><div class="bar-track"><div class="bar-fill" style="width:2%"></div></div></div>
        </div>
      </div>
    </section>

    <section class="section section-alt">
      <div class="wrap">
        <h2>Læren af fortiden</h2>
        <p>Krigsudredningen fra 2019 konkluderede, at beslutningerne om Kosovo, Afghanistan og Irak blev truffet af en snæver kreds med få principielle overvejelser. Når erfaringer kun ligger i lange udsendelser eller tunge udredninger, når de ikke ud i hverdagen.</p>
        <h3>Det der ikke står samlet i regnskabet</h3>
        <ul class="list-clean">
          <li><strong>Rigsrevisionen, nov. 2026:</strong> manglende overblik over tilstand og rådighed på centrale skibe, fly og køretøjer.</li>
          <li><strong>F-35:</strong> skønnet for køb og 30 års drift steg fra 57,1 mia. kr. til 71,2 mia. kr.</li>
          <li><strong>Kriseberedskab:</strong> på 7 af 9 ministerområder var øvelse og evaluering utilstrækkelig.</li>
          <li><strong>Veteraner:</strong> 42.900 er registreret siden 1992. Ca. 1 ud af 10 rammes af svær depression eller PTSD. Følgeomkostningerne ses kun delvist på forsvarsbudgettet.</li>
          <li><strong>Kritisk infrastruktur:</strong> beskyttelse af elnet, kabler, vand, tele og sundhed ligger spredt.</li>
        </ul>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <h2>Hvad hvis tryghed blev målt ved kilden?</h2>
        <div class="steps">
          <article class="step"><h3>Decentral robusthed</h3><p>Lokale solceller, batterier og nødstrøm kan give mere robusthed pr. krone end kun at beskytte centrale knudepunkter.</p></article>
          <article class="step"><h3>Sunde og robuste borgere</h3><p>Når sundhed flytter vægt til tidlig forebyggelse, bliver hele samfundet stærkere i både hverdag og krise.</p></article>
          <article class="step"><h3>Synlighed i tide</h3><p>Åbne advarsler, materiellets faktiske tilstand og samfundets sårbarheder, så fejl rettes hurtigere, bedre og billigere.</p></article>
        </div>
      </div>
    </section>

    <section class="section section-alt">
      <div class="wrap sources">
        <h2>Kilder</h2>
        <p>Tallene bygger bl.a. på Danmarks Statistik, Forsvarsministeriet og Finansministeriet. <a href="/metode">Se alle kilder og metode</a></p>
      </div>
    </section>
"""
    return circle_page(
        key="forsvar",
        title="Forsvar, beredskab og civilforsvar | Synlighed Nu",
        description="Forsvar og beredskab: se hvad Danmark bruger på forsvaret, hvor lidt der går til civilforsvar, og hvad der giver reel tryghed for borgeren i hverdagen.",
        kicker="Forsvar",
        h1="Forsvar",
        lead="Danmark opruster hurtigt. Civilforsvaret fik 2,0 % i 2025. Hvad hvis målet var reel tryghed for borgeren?",
        film="synlighednu-forsvarscirklen-16x9",
        content=content,
        jumps=[
            ("#andel-forsvar", "Cirklen"),
            ("#noegletal", "Nøgletal"),
            ("#fordeling", "Fordelingen"),
            ("#rammen", "365 mia. kr."),
        ],
    )


def fremtiden() -> str:
    content = """
    <section class="section">
      <div class="wrap">
        <h2>Hvad bruger vi på næste generation?</h2>
        <div class="stats">
          <div class="stat"><strong>323,7 mia. kr.</strong><span>Offentligt i 2025</span></div>
          <div class="stat"><strong>~54.000 kr.</strong><span>Pr. dansker om året</span></div>
          <div class="stat"><strong>~215.800 kr.</strong><span>Familie på 4 om året</span></div>
          <div class="stat"><strong>+27,4 %</strong><span>Fra 2015 til 2025</span></div>
        </div>
        <p>I 2025 gik 171,0 mia. kr. til undervisning, 125,3 mia. kr. til familie og børn og 27,5 mia. kr. til boligstøtte og boligbyggeri. Det er den største årlige post i serien. Pengene er der. Alligevel går det samme mønster igen: når standarden bliver for snæver, vokser specialtilbud og følgeregninger.</p>
      </div>
    </section>

    <section class="section section-alt">
      <div class="wrap">
        <h2>Fremtidscirklen 2025</h2>
        <div class="table-wrap stack-wrap">
          <table class="stack-table">
            <thead><tr><th>Område</th><th class="num">Mia. kr.</th><th class="num">Andel</th><th>Nøgletal</th></tr></thead>
            <tbody>
              <tr><td data-label="Område">Familie og børn</td><td data-label="Mia. kr." class="num">125,3</td><td data-label="Andel" class="num">38,7 %</td><td data-label="Nøgletal">Tre ud af fire dagtilbudsledere siger, at mangel på kvalificeret personale begrænser kvaliteten.</td></tr>
              <tr><td data-label="Område">Folkeskolen</td><td data-label="Mia. kr." class="num">77,4</td><td data-label="Andel" class="num">23,9 %</td><td data-label="Nøgletal">Knap 28 % af økonomien går til ca. 7 % af eleverne i specialtilbud, ifølge <a href="https://via.ritzau.dk/pressemeddelelse/14761110/28-procent-af-folkeskolens-okonomi-gar-til-7-procent-af-eleverne?publisherId=13560159&amp;lang=da" rel="noopener noreferrer">Arbejderbevægelsens Erhvervsråd</a>. Elevandelen er fra <a href="https://www.vive.dk/da/udgivelser/vives-kommunetal-20255-nye-inklusionstal-for-skoleaaret-2024-2025-4vl8y1kx/" rel="noopener noreferrer">VIVE</a>.</td></tr>
              <tr><td data-label="Område">Videregående uddannelse</td><td data-label="Mia. kr." class="num">44,3</td><td data-label="Andel" class="num">13,7 %</td><td data-label="Nøgletal">Op fra 35,5 mia. kr. i 2015.</td></tr>
              <tr><td data-label="Område">Ungdomsuddannelser</td><td data-label="Mia. kr." class="num">40,3</td><td data-label="Andel" class="num">12,5 %</td><td data-label="Nøgletal">43.400 unge stod uden job og uddannelse i september 2025, ifølge <a href="https://via.ritzau.dk/pressemeddelelse/15055243/over-43000-unge-er-uden-job-og-uddannelse-politisk-malsaetning-misset-med-5000-personer?publisherId=13560159&amp;lang=da" rel="noopener noreferrer">Arbejderbevægelsens Erhvervsråd</a>.</td></tr>
              <tr><td data-label="Område">Bolig og støtte</td><td data-label="Mia. kr." class="num">27,5</td><td data-label="Andel" class="num">8,5 %</td><td data-label="Nøgletal">Ejerlejligheder i København er steget 114,1 % siden 2015.</td></tr>
              <tr><td data-label="Område">Øvrig undervisning</td><td data-label="Mia. kr." class="num">8,9</td><td data-label="Andel" class="num">2,7 %</td><td data-label="Nøgletal">AMU, folkeoplysning, sprogskoler og øvrig styring.</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="steps">
          <article class="step" id="spoergsmaal">
            <h3>Fra at kende svaret til at stille spørgsmålet</h3>
            <p>I generationer kom sandheden oppefra: fra høvdingen, præsten, læreren, lægen, chefen og far. Man behøvede ikke at tænke selv. Man skulle følge maskinen. Skolen blev bygget til den opgave: at lære de rigtige svar.</p>
            <p>I dag kan alle få et svar på sekunder, også fra kunstig intelligens. Det, der bliver knapt, er de gode spørgsmål: Hvem siger det? Hvordan ved vi det? Hvad er målet?</p>
            <p>Skolen halter altid bagefter, fordi den bliver bygget til gårsdagens opgave.</p>
            <p class="question-inline">Hvad hvis skolens vigtigste mål var at lære børnene at stille gode spørgsmål?</p>
          </article>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <h2>Fire tegn</h2>
        <div class="steps">
          <article class="step"><h3>Specialområdet vokser</h3><p>Enhedsudgiften pr. elev på almenområdet steg kun 2,5 % over fem år, ifølge <a href="https://via.ritzau.dk/pressemeddelelse/14761110/28-procent-af-folkeskolens-okonomi-gar-til-7-procent-af-eleverne?publisherId=13560159&amp;lang=da" rel="noopener noreferrer">Arbejderbevægelsens Erhvervsråd</a>. Tidlig støtte til ordblinde elever løftede de gennemsnitlige afgangskarakterer for elever med ordblindhed fra 5,4 i 2018/19 til 6,1 i 2024/25. <a href="https://uvm.dk/aktuelt/nyheder/2025/oktober/251006-elever-med-ordblindhed-faar-hoejere-karakterer-ved-folkeskolens-afgangsproever/" rel="noopener noreferrer">Undervisningsministeriet</a>.</p></article>
          <article class="step" id="haenderne-mangler"><h3>Hænderne mangler</h3><p>Tre fjerdedele af dagtilbudslederne oplever, at mangel på kvalificeret personale begrænser kvaliteten for de 3–6-årige. <a href="/fremtiden/daginstitutioner">Læs om daginstitutioner</a>.</p></article>
          <article class="step"><h3>Boligmarkedet lukker sig</h3><p>En førstegangskøber uden opsparing skal have mindst 900.000 kr./år for at låne til 60 m² i København. Førstegangsfødende var i gennemsnit 30,4 år i 2025.</p></article>
          <article class="step"><h3>Fravær og tabte ungdomsår</h3><p><a href="https://via.ritzau.dk/pressemeddelelse/15302269/nye-tal-elevfravaeret-i-folkeskolen-fortsaetter-med-at-stige?publisherId=13559324&amp;lang=da" rel="noopener noreferrer">22 % af folkeskoleeleverne havde over 10 % fravær i 2025/26</a>.</p></article>
        </div>
      </div>
    </section>

    <section class="section section-alt" id="bolig">
      <div class="wrap">
        <h2 id="boligprisernes-kaploeb">Boligprisernes kapløb</h2>
        <p>Ejerlejligheder i København er steget 114,1 % fra 2015 til 2026. En førstegangskøber uden opsparing skal have mindst 900.000 kr./år for at låne til 60 m² i København.</p>
        <p><a class="btn btn-line" href="/fremtiden/bolig">Læs mere om bolig</a></p>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <h2>Hvad hvis målet var barnet og den unge?</h2>
        <div class="steps">
          <article class="step"><h3>Tidlig støtte i hverdagen</h3><p>Byg rammen omkring barnet. Når de rigtige værktøjer kommer tidligt, undgår vi dyrere specialløsninger senere.</p></article>
          <article class="step"><h3>Tid og tillid på gulvet</h3><p>Flere uddannede voksne tæt på børnene, færre lag ovenover, så investeringen faktisk slår igennem for familierne.</p></article>
          <article class="step"><h3>Betalelige boliger</h3><p>Når unge bruger starten af voksenlivet på at jage en bolig, udskydes familiedannelse. Enklere regler og hurtigere byggeri kan ændre det.</p></article>
        </div>
        <div class="callout">
          Skatteministeriets regning til Kammeradvokaten var 297,7 mio. kr. i 2025. Statens samlede forbrug var 643 mio. kr. Det er penge brugt på at rydde op bagefter. Hvad hvis flere af dem gik til at forebygge fejl fra starten?
        </div>
      </div>
    </section>

    <section class="section section-alt" id="faerre-boern">
      <div class="wrap">
        <h2>Færre børn: vores vigtigste målepunkt</h2>
        <p>Samlet fertilitet var 1,51 i 2025. Danmark lå sidst over 2,1 i 1968. Synlighed Nu følger dette tal hvert år.</p>
        <p><a class="btn btn-line" href="/fremtiden/faerre-boern">Læs mere om færre børn</a></p>
      </div>
    </section>

    <section class="section" id="bolig-alder-fertilitet">
      <div class="wrap">
        <h2>Bolig, alder og fertilitet</h2>
        <p>Førstegangsfødende var i gennemsnit 30,4 år i 2025. I 2025 blev 6.336 børn født efter fertilitetsbehandling, cirka hvert niende barn.</p>
        <p><a class="btn btn-line" href="/fremtiden/bolig-alder-fertilitet">Læs mere om bolig, alder og fertilitet</a></p>
      </div>
    </section>

    <section class="section section-alt" id="daginstitutioner">
      <div class="wrap">
        <h2>Daginstitutioner: hvor bliver pengene af?</h2>
        <p>Kommunernes nettoudgifter til daginstitutioner steg fra 17,8 mia. kr. i 2019 til 23,5 mia. kr. i 2025. Vi foreslår åbne regnskaber, så forældre og ansatte kan se, hvor pengene lander.</p>
        <p><a class="btn btn-line" href="/fremtiden/daginstitutioner">Læs mere</a></p>
      </div>
    </section>

    <section class="section" id="skole-og-uddannelse">
      <div class="wrap">
        <h2>Skole og uddannelse: hvad får børnene ud af pengene?</h2>
        <p>Det offentlige brugte 171,0 mia. kr. på undervisning i 2025, men i faste priser er det 3,6 % mindre end i 2015. Vi foreslår ét enkelt årligt overblik for hver skole, så vi kan følge pengene helt ud i klasseværelset.</p>
        <p><a class="btn btn-line" href="/fremtiden/skole-og-uddannelse">Læs mere</a></p>
      </div>
    </section>

    <section class="section section-alt">
      <div class="wrap sources">
        <h2>Kilder</h2>
        <p>Tallene bygger bl.a. på Danmarks Statistik, Sundhedsdatastyrelsen og Danmarks Nationalbank. <a href="/metode">Se alle kilder og metode</a></p>
      </div>
    </section>
"""
    return circle_page(
        key="fremtiden",
        title="Børn, unge familier og fremtid | Synlighed Nu",
        description="Unge familier, børn og fremtid: se Danmarks udgifter til børn, unge, uddannelse og bolig, og hvorfor fertilitet er et vigtigt målepunkt for fremtiden.",
        kicker="Fremtiden",
        h1="Fremtiden",
        lead="323,7 mia. kr. om året til børn, unge, uddannelse og bolig. Hvad hvis målet var barnet og den unge?",
        film="synlighednu-fremtidscirklen-16x9",
        content=content,
        jumps=[
            ("#andel-fremtiden", "Cirklen"),
            ("/fremtiden/bolig", "Bolig"),
            ("/fremtiden/faerre-boern", "Færre børn"),
            ("/fremtiden/bolig-alder-fertilitet", "Alder og fertilitet"),
            ("/fremtiden/daginstitutioner", "Daginstitutioner"),
            ("/fremtiden/skole-og-uddannelse", "Skole og uddannelse"),
        ],
    )


def fremtiden_subpage(*, slug: str, title: str, description: str, heading: str, content: str) -> str:
    body = f"""
    <section class="hero page-hero">
      <div class="wrap">
        <p class="crumb"><a href="/">Synlighed Nu</a> · <a href="/fremtiden">Fremtiden</a></p>
        <p><a href="/fremtiden">Tilbage til Fremtiden</a></p>
        <h1>{heading}</h1>
      </div>
    </section>
    {content}
    <section class="section">
      <div class="wrap">
        <p><a class="btn btn-line" href="/fremtiden">Tilbage til Fremtiden</a></p>
      </div>
    </section>
    <section class="section section-alt">
      <div class="wrap sources">
        <h2>Kilder</h2>
        <p>Tallene bygger bl.a. på Danmarks Statistik. <a href="/metode">Se alle kilder og metode</a></p>
      </div>
    </section>
"""
    return layout(
        current="fremtiden",
        title=title,
        description=description,
        canonical=f"{SITE}/fremtiden/{slug}",
        body=body,
        audio_slug=f"fremtiden-{slug}",
    )


def fremtiden_bolig() -> str:
    return fremtiden_subpage(
        slug="bolig",
        title="Boligpriser og unge familier | Synlighed Nu",
        description="Boligpriser og unge familier: se prisstigningen på ejerboliger og hvad en førstegangskøber skal tjene for at låne i København.",
        heading="Boligprisernes kapløb",
        content="""
    <section class="section">
      <div class="wrap">
        <div class="callout notice-box">
          <h2>Kroppen venter ikke på boligmarkedet</h2>
          <p>Kvinders frugtbarhed er nogenlunde stabil til omkring 30 år og falder derefter. Samtidig var førstegangsfødende i gennemsnit 30,4 år i 2025, og hvert niende barn blev født efter fertilitetsbehandling.</p>
          <p class="muted">Kilder: <a href="https://videnskab.dk/krop-sundhed/falder-fertiliteten-efter-35-aarsalderen/" rel="noopener noreferrer">Videnskab.dk, 16. januar 2023</a>, <a href="https://www.statistikbanken.dk/FOD11" rel="noopener noreferrer">Danmarks Statistik FOD11</a> og <a href="https://www.dr.dk/nyheder/indland/mere-end-hvert-syvende-barn-kommer-nu-til-verden-efter-fertilitetsbehandling" rel="noopener noreferrer">Sundhedsdatastyrelsen via DR</a>.</p>
          <p><a class="btn btn-line" href="/fremtiden/bolig-alder-fertilitet">Læs om bolig, alder og fertilitet</a></p>
        </div>
      </div>
    </section>

    <section class="section section-alt">
      <div class="wrap">
        <div class="bars">
          <div class="bar-row"><div class="bar-label"><span>Ejerlejligheder, København</span><span>+114,1 %</span></div><div class="bar-track"><div class="bar-fill" style="width:100%"></div></div></div>
          <div class="bar-row"><div class="bar-label"><span>Enfamiliehuse, København</span><span>+91,4 %</span></div><div class="bar-track"><div class="bar-fill" style="width:80%"></div></div></div>
          <div class="bar-row"><div class="bar-label"><span>Ejerlejligheder, hele landet</span><span>+84,5 %</span></div><div class="bar-track"><div class="bar-fill" style="width:74%"></div></div></div>
          <div class="bar-row"><div class="bar-label"><span>Enfamiliehuse, hele landet</span><span>+57,9 %</span></div><div class="bar-track"><div class="bar-fill" style="width:51%"></div></div></div>
        </div>
        <p class="muted">Prisstigning på ejerboliger fra 2015K2 til 2026K2. Danmarks Statistik EJ56.</p>
        <p>En førstegangskøber uden opsparing skal have mindst 900.000 kr./år for at låne til 60 m² i København. Når unge bruger starten af voksenlivet på at jage en bolig, udskydes familiedannelse.</p>
      </div>
    </section>
""",
    )


def fremtiden_faerre_boern() -> str:
    return fremtiden_subpage(
        slug="faerre-boern",
        title="Færre børn: fertilitet som målepunkt | Synlighed Nu",
        description="Færre børn: se den samlede fertilitet, fødselsoverskuddet og hvorfor Synlighed Nu følger tallet hvert år.",
        heading="Færre børn: vores vigtigste målepunkt",
        content="""
    <section class="section">
      <div class="wrap">
        <div class="callout notice-box key-figure">
          <p class="amount">1968</p>
          <p>Sidst vi fik børn nok til at holde befolkningen stabil, var i 1968. Det er <span data-years-since="1968">59</span> år siden.</p>
          <p class="meta">I 1968 fik hver kvinde i gennemsnit 2,12 børn. I 2025 var tallet 1,51. Der skal ca. 2,1 til for at holde befolkningen stabil uden ind- og udvandring.</p>
          <p class="muted">Kilder: <a href="https://fred.stlouisfed.org/series/SPDYNTFRTINDNK" rel="noopener noreferrer">World Bank via FRED, fertilitet</a> (1968: 2,12; 1969: 2,00), <a href="https://www.dst.dk/da/Statistik/emner/borgere/befolkning/fertilitet" rel="noopener noreferrer">Danmarks Statistik, samlet fertilitet 2025</a> (1.506 pr. 1.000 kvinder, vist som 1,51) og <a href="https://www.dst.dk/da/Statistik/emner/borgere/befolkning/fertilitet" rel="noopener noreferrer">Danmarks Statistik</a> for niveauet ca. 2,1.</p>
        </div>
      </div>
    </section>

    <section class="section section-alt">
      <div class="wrap">
        <p>For at befolkningen kan holde sig selv uden ind- og udvandring, skal hver kvinde i gennemsnit få cirka 2,1 barn. Det er reproduktionsniveauet. Danmark lå sidst over 2,1 i 1968 (2,12). Siden 1969 har vi ligget under.</p>
        <div class="table-wrap stack-wrap">
          <table class="stack-table">
            <thead><tr><th>År</th><th class="num">Samlet fertilitet</th><th>Note</th></tr></thead>
            <tbody>
              <tr><td data-label="År">1963</td><td data-label="Samlet fertilitet" class="num">2,67</td><td data-label="Note">Top</td></tr>
              <tr><td data-label="År">1983</td><td data-label="Samlet fertilitet" class="num">1,38</td><td data-label="Note">Bund</td></tr>
              <tr><td data-label="År">2008</td><td data-label="Samlet fertilitet" class="num">1,89</td><td data-label="Note"></td></tr>
              <tr><td data-label="År">2024</td><td data-label="Samlet fertilitet" class="num">1,47</td><td data-label="Note"></td></tr>
              <tr><td data-label="År">2025</td><td data-label="Samlet fertilitet" class="num">1,51</td><td data-label="Note"></td></tr>
            </tbody>
          </table>
        </div>
        <div class="bars">
          <div class="bar-row"><div class="bar-label"><span>1963 · top</span><span>2,67</span></div><div class="bar-track"><div class="bar-fill" style="width:100%"></div></div></div>
          <div class="bar-row"><div class="bar-label"><span>1983 · bund</span><span>1,38</span></div><div class="bar-track"><div class="bar-fill" style="width:52%"></div></div></div>
          <div class="bar-row"><div class="bar-label"><span>2008</span><span>1,89</span></div><div class="bar-track"><div class="bar-fill" style="width:71%"></div></div></div>
          <div class="bar-row"><div class="bar-label"><span>2024</span><span>1,47</span></div><div class="bar-track"><div class="bar-fill" style="width:55%"></div></div></div>
          <div class="bar-row"><div class="bar-label"><span>2025</span><span>1,51</span></div><div class="bar-track"><div class="bar-fill" style="width:57%"></div></div></div>
        </div>
        <p>Fra 2006 til 2025 blev der født 1.210.680 børn og døde 1.096.266. Fødselsoverskuddet var kun 114.414. Nettoindvandringen var 492.484, altså cirka fire femtedele af befolkningsvæksten. I 2022 og 2023 døde der flere, end der blev født.</p>
        <p>Unge venter med børn, fordi første bolig kræver et astronomisk lån, og hverdagen er bygget op om uddannelse, karriere og to fuldtidsjob.</p>
        <div class="callout">
          Ligesom børn får et penalhus med blyanter og viskelæder til skolen, giver vi de næste generationer redskaberne til deres liv. Hvad skal der ligge i penalhuset, når vi giver det videre?
        </div>
        <p class="question-inline">Hvad hvis målet var, at unge kan stifte familie uden unødigt pres?</p>
        <p>Synlighed Nu følger dette tal hvert år. Danmarks Statistik opdaterer det hver februar.</p>
        <p class="muted">Kilder: <a href="https://www.statistikbanken.dk/FERT1" rel="noopener noreferrer">Danmarks Statistik FERT1</a>, <a href="https://www.statistikbanken.dk/HISB3" rel="noopener noreferrer">Danmarks Statistik HISB3</a> og <a href="https://fred.stlouisfed.org/series/SPDYNTFRTINDNK" rel="noopener noreferrer">World Bank fertility data via FRED</a>.</p>
      </div>
    </section>
""",
    )


def fremtiden_bolig_alder() -> str:
    return fremtiden_subpage(
        slug="bolig-alder-fertilitet",
        title="Bolig, alder og fertilitet | Synlighed Nu",
        description="Bolig, alder og fertilitet: se alderen for førstegangsfødende, børn født efter fertilitetsbehandling og spørgsmålet om boligpriser.",
        heading="Bolig, alder og fertilitet",
        content="""
    <section class="section">
      <div class="wrap">
        <p>Kvinders frugtbarhed er nogenlunde stabil til omkring 30 år og falder derefter. Faldet bliver mere stejlt fra midten af 30’erne. Kilde: <a href="https://videnskab.dk/krop-sundhed/falder-fertiliteten-efter-35-aarsalderen/" rel="noopener noreferrer">Videnskab.dk, 16. januar 2023</a>.</p>
        <p>Gennemsnitsalderen for førstegangsfødende kvinder var 30,4 år i 2025 mod 28,8 år i 2008. Kun 10 procent af førstegangsfødende var under 25 år i 2025, mod 21 procent i 2008. Kilder: <a href="https://www.statistikbanken.dk/FOD11" rel="noopener noreferrer">Danmarks Statistik FOD11</a> og <a href="https://www.statistikbanken.dk/FODPM" rel="noopener noreferrer">Danmarks Statistik FODPM</a>.</p>
        <p>I 2025 blev 6.336 børn født efter fertilitetsbehandling. Det er cirka hvert niende barn, cirka 11 procent. I 2020 var tallet 5.410 børn, cirka 9 procent. Kilde: <a href="https://www.dr.dk/nyheder/indland/mere-end-hvert-syvende-barn-kommer-nu-til-verden-efter-fertilitetsbehandling" rel="noopener noreferrer">Sundhedsdatastyrelsen via DR</a>.</p>
        <p>Siden 2024 er der samlet afsat og tilført 230 mio. kr. til et forbedret behandlingstilbud på landets 9 offentlige fertilitetsklinikker. Tilbuddet giver op til seks forsøg til første og andet barn. Barn nummer to er gratis fra 1. december 2024. Kilde: <a href="https://app-rsjdxp-cms-prod-001.azurewebsites.net/media/xabnn5ju/frr-083-26-frr-spml-om-fertilitetsbehandling-stillet-af-peter-westermann.pdf" rel="noopener noreferrer">svar om fertilitetsbehandling</a>.</p>
        <p>En ny undersøgelse, omtalt af Politiken, peger på boligmarkedet som en mulig årsag til, at danskerne får færre børn. Kilde: <a href="https://politiken.dk/danmark/oekonomi/art11090740/Ny-viden-om-hvad-der-afholder-folk-fra-at-f%C3%A5-b%C3%B8rn-v%C3%A6kker-opsigt" rel="noopener noreferrer">Politiken</a>.</p>
        <p>Der findes ikke et offentliggjort samlet tal for de årlige offentlige udgifter til fertilitetsbehandling. Vi har 1. januar 2027 <a href="/vi-har-spurgt">spurgt Sundheds- og Kirkeministeriet</a> og opdaterer, når svaret kommer.</p>
        <p class="question-inline">Hvad hvis vi målte, hvad dyre boliger til unge koster os i sundhedsvæsenet?</p>
      </div>
    </section>
""",
    )


def fremtiden_daginstitutioner() -> str:
    return fremtiden_subpage(
        slug="daginstitutioner",
        title="Daginstitutioner: hvor bliver pengene af? | Synlighed Nu",
        description="Daginstitutioner: se hvad kommunerne bruger, hvad der er sket på gulvet, og forslaget om åbne regnskaber for hver institution.",
        heading="Daginstitutioner: hvor bliver pengene af?",
        content="""
    <section class="section">
      <div class="wrap">
        <p>Der bruges flere penge på vores vuggestuer og børnehaver, og der er kommet flere ansatte. Alligevel fortæller pædagoger, at de mangler ressourcer i hverdagen. Vi vil gerne kunne følge pengene fra bevilling til den enkelte institution.</p>
      </div>
    </section>

    <section class="section section-alt">
      <div class="wrap">
        <h2>Hvor mange penge bruger vi?</h2>
        <p>Siden 1. januar 2024 har loven krævet mindst én pædagogisk medarbejder pr. tre børn i vuggestuer og pr. seks børn i børnehaver. Det måles som et årligt gennemsnit for hele kommunen, ikke for hver institution. Aftalen fra 2020 lagde op til ca. 1,8 mia. kr. om året fra 2024.</p>
        <p>Kommunernes nettoudgifter til drift af daginstitutioner: 17,8 mia. kr. i 2019, 20,8 mia. kr. i 2023 og 23,5 mia. kr. i 2025. Det svarer til ca. 3.900 kr. pr. dansker eller ca. 15.700 kr. for en familie på fire. Beløbene er i løbende priser.</p>
        <div class="table-wrap stack-wrap">
          <table class="stack-table">
            <thead><tr><th>År</th><th class="num">Nettoudgift</th></tr></thead>
            <tbody>
              <tr><td data-label="År">2019</td><td data-label="Nettoudgift" class="num">17,8 mia. kr.</td></tr>
              <tr><td data-label="År">2023</td><td data-label="Nettoudgift" class="num">20,8 mia. kr.</td></tr>
              <tr><td data-label="År">2025</td><td data-label="Nettoudgift" class="num">23,5 mia. kr.</td></tr>
            </tbody>
          </table>
        </div>
        <div class="callout" id="faste-priser">
          <h3>Hvor meget er det i faste priser?</h3>
          <p>En del af stigningen svarer til højere lønninger og priser, så vi har regnet alle år om til 2025-priser. I 2025-priser var kommunernes nettoudgifter 20,9 mia. kr. i 2019, 22,2 mia. kr. i 2023 og 23,5 mia. kr. i 2025. Af stigningen på 5,7 mia. kr. fra 2019 til 2025 svarer 3,1 mia. kr. til pris- og lønstigninger, mens udgifterne i faste priser steg med 2,6 mia. kr. eller 12,5 %. Vi bruger den generelle kommunale pris- og lønregulering, som Danmarks Statistik omregner kommuneregnskaberne med.</p>
          <p class="question-inline">Hvad hvis forældre kunne følge den samme udvikling i deres egen børnehave?</p>
        </div>
        <p class="muted">Kilder: <a href="https://www.statistikbanken.dk/REGK31" rel="noopener noreferrer">Danmarks Statistik, REGK31</a> og <a href="https://www.statistikbanken.dk/NGLK" rel="noopener noreferrer">NGLK</a>.</p>
        <p>Børn pr. voksen: 2,9 i vuggestuer og 5,8 i børnehaver i 2025.</p>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <h2>Hvad er sket på gulvet?</h2>
        <p>Fra 2019 til 2025 voksede personalet fra 48.345 til 56.026 fuldtidsstillinger. Af de 7.681 ekstra stillinger var 764 pædagogstillinger. Andelen med pædagoguddannelse faldt fra 57,9 % til 51,3 %.</p>
        <p>Otte af 98 kommuner levede ikke op til kravet i 2025 (14 i 2024).</p>
        <p><a href="/fremtiden#haenderne-mangler">Tre fjerdedele af dagtilbudslederne oplever, at mangel på kvalificeret personale begrænser kvaliteten for de 3–6-årige.</a></p>
      </div>
    </section>

    <section class="section section-alt">
      <div class="wrap">
        <h2>Hvorfor mærkes pengene ikke altid?</h2>
        <p>Det officielle tal er et gennemsnit, der også dækker forberedelse og forældresamtaler og ikke tager højde for sygdom og åbningstider. Da VIVE og EVA i 2024 observerede 100 institutioner, var der i snit 5,9 børn pr. voksen i børnehaverne som årstal, men 7,2 på observationsdagen.</p>
        <p>Ifølge BUPL er pengene siden 2024 en del af bloktilskuddet, og en del blev brugt på andre områder. KL afviser grundlaget for beregningen og peger på, at kommunerne overholder loven.</p>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <h2>Vores forslag: åbne regnskaber for hver institution</h2>
        <p>I 2024 droppede regeringen og KL kravet om at opgøre normeringer for den enkelte institution. Vi foreslår, at hver kommune hvert år offentliggør et enkelt regnskab for hver institution: hvad den fik, hvad pengene gik til, og hvor mange pædagoger, assistenter, medhjælpere og ledere der var. Tallene bør trækkes automatisk fra kommunernes systemer, så personalet ikke får mere papirarbejde.</p>
        <p>Det vi ikke ved: De nationale tal viser ikke, hvor meget af de ekstra midler der landede i hver institution.</p>
        <p class="question-inline">Hvad hvis hver krone til børnene kunne følges helt ned på gulvet?</p>
        <p class="muted">Kilder: <a href="https://uvm.dk/media/wqopjpjl/201206-endelig-aftaletekst-minimumsnormeringer.pdf" rel="noopener noreferrer">Aftalen om minimumsnormeringer</a>, <a href="https://www.statistikbanken.dk/REGK31" rel="noopener noreferrer">Danmarks Statistik REGK31</a>, <a href="https://www.statistikbanken.dk/NGLK" rel="noopener noreferrer">NGLK</a>, <a href="https://www.statistikbanken.dk/BOERN8" rel="noopener noreferrer">BOERN8</a>, <a href="https://www.statistikbanken.dk/BOERN1" rel="noopener noreferrer">BOERN1</a>, <a href="https://via.ritzau.dk/pressemeddelelse/15186999/otte-kommuner-levede-i-2025-ikke-op-til-kravet-om-minimumsnormeringer-i-daginstitutioner?publisherId=13566335&amp;lang=da" rel="noopener noreferrer">Ministeriet om kommunerne i 2025</a>, <a href="https://uvm.dk/aktuelt/nyheder/2025/december/251202-ny-rapport-dagtilbudsledere-efterspoerger-flere-kompetencer-til-det-paedagogiske-arbejde/" rel="noopener noreferrer">TALIS</a>, <a href="https://www.vive.dk/da/udgivelser/kvalitet-i-dagtilbud-lxmp14ex/" rel="noopener noreferrer">VIVE og EVA</a>, <a href="https://bupl.dk/boern-unge/nyheder/boern-og-paedagoger-bliver-snydt-kommuner-bruger-normeringspenge-paa-helt-andre" rel="noopener noreferrer">BUPL med KL's svar</a> og <a href="https://www.dr.dk/nyheder/indland/foraeldre-er-chokerede-og-skuffede-over-tab-af-vigtigt-indblik-kommunerne-vil-ikke" rel="noopener noreferrer">DR om institutionstal</a>.</p>
      </div>
    </section>
""",
    )


def fremtiden_skole() -> str:
    return fremtiden_subpage(
        slug="skole-og-uddannelse",
        title="Skole og uddannelse: hvad får børnene ud af pengene? | Synlighed Nu",
        description="Skole og uddannelse: se hvad undervisningen koster, hvad der sker i skolen, og forslaget om ét årligt overblik for hver skole.",
        heading="Skole og uddannelse: hvad får børnene ud af pengene?",
        content="""
    <section class="section">
      <div class="wrap">
        <p>Vi bruger 171,0 mia. kr. om året på undervisning. Det er mange penge, og de fleste af dem går til lønninger og bygninger, som bliver dyrere år for år. Vi vil gerne kunne følge pengene helt ud til den enkelte skole og se, hvad børnene og de unge får ud af dem.</p>
      </div>
    </section>

    <section class="section section-alt">
      <div class="wrap">
        <h2>Hvor mange penge bruger vi?</h2>
        <p>I 2025 brugte det offentlige 171,0 mia. kr. på undervisning. Det svarer til ca. 28.500 kr. pr. dansker eller ca. 114.000 kr. for en familie på fire.</p>
        <div class="table-wrap stack-wrap">
          <table class="stack-table">
            <thead><tr><th>Område</th><th class="num">2015</th><th class="num">2025</th><th class="num">2015 i 2025-priser</th></tr></thead>
            <tbody>
              <tr><td data-label="Område">Folkeskolen og lign.</td><td data-label="2015" class="num">60,8 mia. kr.</td><td data-label="2025" class="num">77,4 mia. kr.</td><td data-label="2015 i 2025-priser" class="num">75,8 mia. kr.</td></tr>
              <tr><td data-label="Område">Ungdomsuddannelser</td><td data-label="2015" class="num">39,4 mia. kr.</td><td data-label="2025" class="num">40,3 mia. kr.</td><td data-label="2015 i 2025-priser" class="num">49,2 mia. kr.</td></tr>
              <tr><td data-label="Område">Videregående uddannelse</td><td data-label="2015" class="num">35,5 mia. kr.</td><td data-label="2025" class="num">44,3 mia. kr.</td><td data-label="2015 i 2025-priser" class="num">44,3 mia. kr.</td></tr>
              <tr><td data-label="Område">Undervisning i alt</td><td data-label="2015" class="num">142,3 mia. kr.</td><td data-label="2025" class="num">171,0 mia. kr.</td><td data-label="2015 i 2025-priser" class="num">177,4 mia. kr.</td></tr>
            </tbody>
          </table>
        </div>
        <p>Beløbene i de to første talkolonner er i løbende priser. Undervisning i alt omfatter også øvrig undervisning.</p>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="callout" id="faste-priser">
          <h2>Hvor meget er det i faste priser?</h2>
          <p>Fra 2015 til 2025 steg udgifterne til undervisning med 28,7 mia. kr. Men 35,1 mia. kr. svarer til højere lønninger og priser. I faste priser faldt udgifterne derfor med 6,4 mia. kr., eller 3,6 %.</p>
          <p>Folkeskolen fik 1,6 mia. kr. mere i faste priser (+2,1 %). Den videregående uddannelse lå på samme niveau som i 2015. Ungdomsuddannelserne fik 8,8 mia. kr. mindre (−18,0 %).</p>
          <p>Vi bruger den samme kommunale pris- og lønregulering som på siden om daginstitutioner.</p>
          <p>Kommunernes udgifter til folkeskoler pr. elev steg fra 83.100 kr. i 2015 til 90.700 kr. i 2025 i faste priser, eller 9,1 %.</p>
          <p class="question-inline">Hvad hvis vi kunne se, hvor stor en del af pengene der når helt ud i klasseværelset?</p>
        </div>
      </div>
    </section>

    <section class="section section-alt">
      <div class="wrap">
        <h2>Hvad sker der i skolen?</h2>
        <p>Flere elever går i specialtilbud. I 2015/16 gik 95,1 % af eleverne i en almindelig klasse. I 2024/25 var det 92,7 %. Det betyder, at 7,3 % af eleverne gik i et specialtilbud.</p>
        <p>Fraværet er højt. I skoleåret 2025/26 havde 22 % af folkeskoleeleverne mere end 10 % fravær. I gennemsnit var hver elev fraværende ca. 15 dage. Før corona lå det på 10–12 dage om året.</p>
        <p>Lærerne har ikke altid uddannelse i det fag, de underviser i. Skolerne oplyser, hvem der er planlagt til at undervise. Rigsrevisionen har set på, hvem der faktisk underviste i 2022/23. Efter skolernes egne oplysninger levede 87 % af skolerne op til målet i dansk og 75 % i matematik. Målt på den undervisning, der faktisk blev gennemført, gjaldt det kun 41 % og 34 %.</p>
        <p class="question-inline">Hvad hvis vi målte det, der faktisk sker i klassen, i stedet for det, der er planlagt?</p>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <h2>Kommer de unge godt videre?</h2>
        <p>Flere unge får en ungdomsuddannelse. I 2025 havde 85 % af de 25-årige gennemført en ungdomsuddannelse, mod 79 % i 2015. Målet er, at mindst 90 % af de 25-årige har en ungdomsuddannelse i 2030.</p>
        <p>Samtidig stod 43.400 unge mellem 15 og 24 år uden job og uddannelse i september 2025. Tallet er beregnet af Arbejderbevægelsens Erhvervsråd på baggrund af Danmarks Statistiks registre.</p>
        <p class="question-inline">Hvad hvis alle unge kunne se en vej videre efter folkeskolen?</p>
      </div>
    </section>

    <section class="section section-alt">
      <div class="wrap">
        <h2>Fra at kende svaret til at stille spørgsmålet</h2>
        <p>I dag kan en chatbot give et svar på få sekunder. Ifølge Undervisningsministeriets Grundskolepanel fra 2026 bruger 44 % af eleverne i 6. og 8. klasse generativ kunstig intelligens til skoleopgaver. 23 % af dem, der bruger den, siger, at de bruger den til at få svar uden selv at løse opgaven.</p>
        <p>I november 2026 kom der nye nationale retningslinjer. Undervisningen i grundskolen bør som udgangspunkt foregå uden generativ kunstig intelligens, men eleverne bør lære om den fra mellemtrinnet.</p>
        <p>Vi tror, at skolen stadig skal lære børnene at læse, skrive og regne selv. Men når svarene er gratis, bliver det endnu vigtigere at kunne spørge: Hvem siger det? Hvordan ved vi det? Er det rigtigt?</p>
        <p>Læs mere i <a href="/fremtiden#spoergsmaal">Fra at kende svaret til at stille spørgsmålet</a>.</p>
        <p class="question-inline">Hvad hvis skolens vigtigste mål var at lære børnene at stille gode spørgsmål?</p>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <h2>Vores forslag: ét enkelt årligt overblik for hver skole</h2>
        <p>Der findes allerede tal for den enkelte skole. På Skoletal kan forældre se fx trivsel, karakterer og fravær for deres barns skole. Men tallene står spredt, og vi har ikke fundet skolens økonomi der.</p>
        <p>Vi foreslår, at hver skole hvert år får ét enkelt overblik på én side: hvad skolen fik, og hvad pengene gik til; hvor stor en del af undervisningen der faktisk blev varetaget af lærere uddannet i faget; hvor stort fraværet var; og hvor mange elever der fik specialundervisning. Tallene skal kunne sammenlignes fra år til år og fra skole til skole.</p>
        <p>Tallene bør trækkes automatisk fra skolernes og kommunernes systemer, så lærere og ledere ikke får mere papirarbejde.</p>
        <h2>Det vi ikke ved</h2>
        <p>De nationale tal viser ikke, hvor mange af pengene der når ud til den enkelte skole og klasse, eller hvem der faktisk står foran eleverne.</p>
        <div class="callout">
          <p class="question-inline">Hvad hvis vi kunne følge hver krone til skolen helt ud i klasseværelset?</p>
        </div>
        <p class="muted">Kilder: <a href="https://www.statistikbanken.dk/OFF29" rel="noopener noreferrer">Danmarks Statistik, OFF29: offentlige udgifter efter formål</a>, <a href="https://www.statistikbanken.dk/NGLK" rel="noopener noreferrer">Danmarks Statistik, NGLK: udvalgte kommunale regnskabstal</a>, <a href="https://www.statistikbanken.dk/FOLK1A" rel="noopener noreferrer">Danmarks Statistik, FOLK1A: folketal</a>, <a href="https://www.vive.dk/da/udgivelser/vives-kommunetal-20255-nye-inklusionstal-for-skoleaaret-2024-2025-4vl8y1kx/" rel="noopener noreferrer">VIVE: inklusionstal for skoleåret 2024/25</a>, <a href="https://via.ritzau.dk/pressemeddelelse/15302269/nye-tal-elevfravaeret-i-folkeskolen-fortsaetter-med-at-stige?publisherId=13559324&amp;lang=da" rel="noopener noreferrer">Undervisningsministeriet: elevfravær 2025/26, 20. november 2026</a>, <a href="https://www.rigsrevisionen.dk/revisionssager-arkiv/2026/jun/beretning-om-timetal-og-kompetencedaekning-i-folkeskolen" rel="noopener noreferrer">Rigsrevisionen: timetal og kompetencedækning i folkeskolen, 8. juni 2026</a>, <a href="https://www.dst.dk/da/Statistik/udgivelser/NytHtml?cid=53142" rel="noopener noreferrer">Danmarks Statistik: flere 25-årige med ungdomsuddannelse, 29. juni 2026</a>, <a href="https://uvm.dk/ministeriet/statistik/forberedende-grunduddannelse/andel-af-en-ungdomsaargang-der-forventes-at-faa-en-uddannelse/" rel="noopener noreferrer">Undervisningsministeriet: den uddannelsespolitiske målsætning</a>, <a href="https://via.ritzau.dk/pressemeddelelse/15055243/over-43000-unge-er-uden-job-og-uddannelse-politisk-malsaetning-misset-med-5000-personer?publisherId=13560159&amp;lang=da" rel="noopener noreferrer">Arbejderbevægelsens Erhvervsråd: unge uden job og uddannelse, 20. juli 2026</a>, <a href="https://via.ritzau.dk/pressemeddelelse/15308741/strakspakke-2-undervisning-i-grundskolen-bor-forega-uden-generativ-ai?publisherId=13559324&amp;lang=da" rel="noopener noreferrer">Undervisningsministeriet: retningslinjer for generativ AI i grundskolen, 25. november 2026</a> og <a href="https://uvm.dk/ministeriet/statistik/grundskolen/skoletal/" rel="noopener noreferrer">Undervisningsministeriet: Skoletal</a>.</p>
      </div>
    </section>
""",
    )


def natur() -> str:
    content = """
    <section class="section">
      <div class="wrap">
        <h2 id="noegletal">Hvad bruger vi på natur, landbrug og grundvand?</h2>
        <div class="stats">
          <div class="stat"><strong>21,1 mia. kr.</strong><span>Offentligt i 2025 · ca. 3.520 kr./dansker</span></div>
          <div class="stat"><strong>43 mia. kr.</strong><span>Den Grønne Trepart</span></div>
          <div class="stat"><strong>1,5 %</strong><span>Sårbart drikkevandsareal beskyttet</span></div>
          <div class="stat"><strong>6.597 kr.</strong><span>Familiens vandregning i 2026</span></div>
        </div>
        <p>I 2025 gik 14,0 mia. kr. til miljøbeskyttelse og 7,1 mia. kr. til landbrug, skovbrug, fiskeri og jagt. Det er kun 1,43 % af de samlede offentlige udgifter. Den egentlige regning ligger oveni: Treparten, EU-landbrugsstøtten og borgernes egen vandregning.</p>
      </div>
    </section>

    <section class="section section-alt">
      <div class="wrap">
        <h2 id="fordeling">Naturcirklen 2025</h2>
        <div class="table-wrap stack-wrap">
          <table class="stack-table">
            <thead><tr><th>Område</th><th class="num">Mia. kr.</th><th class="num">Andel</th><th>Note</th></tr></thead>
            <tbody>
              <tr><td data-label="Område">Biodiversitet og landskab</td><td data-label="Mia. kr." class="num">8,0</td><td data-label="Andel" class="num">37,7 %</td><td data-label="Note">Fordoblet siden 2015.</td></tr>
              <tr><td data-label="Område">Landbrug m.v.</td><td data-label="Mia. kr." class="num">7,1</td><td data-label="Andel" class="num">33,8 %</td><td data-label="Note">Nationale udgifter. EU-støtten kommer oveni.</td></tr>
              <tr><td data-label="Område">Miljøadministration</td><td data-label="Mia. kr." class="num">3,7</td><td data-label="Andel" class="num">17,7 %</td><td data-label="Note">Steget knap 60 % siden 2015.</td></tr>
              <tr><td data-label="Område">Forureningsbekæmpelse</td><td data-label="Mia. kr." class="num">0,8</td><td data-label="Andel" class="num">3,6 %</td><td data-label="Note">Lavere end i 2015, trods 10 generationsforureninger.</td></tr>
              <tr><td data-label="Område">Affald</td><td data-label="Mia. kr." class="num">0,5</td><td data-label="Andel" class="num">2,5 %</td><td data-label="Note">Det meste betales via kommunale takster.</td></tr>
              <tr><td data-label="Område">Spildevand</td><td data-label="Mia. kr." class="num">0,5</td><td data-label="Andel" class="num">2,5 %</td><td data-label="Note">Mere end tredoblet siden 2015.</td></tr>
              <tr><td data-label="Område">Miljø-F&amp;U</td><td data-label="Mia. kr." class="num">0,5</td><td data-label="Andel" class="num">2,2 %</td><td data-label="Note">Mindre end én procent af den mulige årlige renseregning.</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <h2 id="grundvand">Grundvandets tilstand</h2>
        <p>Beskyttelse af grundvandet er ikke til forhandling. Vi forurener vores eget drikkevand – og betaler dyrt for at rense det bagefter.</p>
        <div class="bars">
          <div class="bar-row"><div class="bar-label"><span>Pesticidrester i vandværksindtag</span><span>52,9 %</span></div><div class="bar-track"><div class="bar-fill" style="width:100%"></div></div></div>
          <div class="bar-row"><div class="bar-label"><span>PFAS fundet</span><span>15,6 %</span></div><div class="bar-track"><div class="bar-fill" style="width:29%"></div></div></div>
          <div class="bar-row"><div class="bar-label"><span>Pesticider over grænseværdien</span><span>12,2 %</span></div><div class="bar-track"><div class="bar-fill" style="width:23%"></div></div></div>
          <div class="bar-row"><div class="bar-label"><span>PFAS over kravværdien</span><span>3,7 %</span></div><div class="bar-track"><div class="bar-fill" style="width:7%"></div></div></div>
          <div class="bar-row"><div class="bar-label"><span>Sårbart areal beskyttet efter 27 år</span><span>1,5 %</span></div><div class="bar-track"><div class="bar-fill" style="width:3%"></div></div></div>
        </div>
        <p>GEUS’ kontrol fra 1. oktober 2025 til 30. september 2026 fandt pesticidrester i 973 af 1.841 indtag. Miljøministeriet anslår, at efterfølgende rensning kan koste 6–18 mia. kr. om året.</p>
      </div>
    </section>

    <section class="section section-alt">
      <div class="wrap">
        <h2>Fire tegn</h2>
        <div class="steps">
          <article class="step"><h3>Vi renser bagefter</h3><p>Pesticidrester i over halvdelen af indtagene, mens kun 1,5 % af det sårbare areal er beskyttet.</p></article>
          <article class="step"><h3>Vi betaler to gange</h3><p>Ca. 60 % af Danmark er dyrket landbrug med årlig EU-støtte. Bagefter afsættes 43 mia. kr. til at omlægge jord til skov og lavbund.</p></article>
          <article class="step"><h3>Havmiljøet presses</h3><p>Sidst i august 2026 målte DCE iltsvind på godt 2.200 km². Andelen med kraftigt iltsvind steg fra 16 % i juli til 48 % i august.</p></article>
          <article class="step"><h3>Regningen lander hos borgeren</h3><p>Vandregningen steg 5 % til 6.597 kr./år, selv om husholdningerne kun bruger 97 liter vand om dagen. De 10 generationsforureninger har fået 1,18 mia. kr. til første runde.</p></article>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <h2>Hvad hvis rent vand var en del af vores sikkerhed?</h2>
        <div class="steps">
          <article class="step"><h3>Kritisk infrastruktur</h3><p>Uden strøm og rent drikkevand går samfundet i stå på få dage. Målet er rent, urenset grundvand og robust fødevareforsyning, også i krisetid.</p></article>
          <article class="step"><h3>Åbent opsyn</h3><p>Når status for boringer, vandreserver og forsyningssikkerhed er synlig, kan problemer ikke skubbes foran os i 27 år.</p></article>
          <article class="step"><h3>Beskyttelse ved kilden</h3><p>At forhindre forurening er markant billigere end at rense for 6–18 mia. kr. om året bagefter.</p></article>
        </div>
      </div>
    </section>

    <section class="section section-alt">
      <div class="wrap sources">
        <h2>Kilder</h2>
        <p>Tallene bygger bl.a. på Danmarks Statistik, GEUS og DANVA. <a href="/metode">Se alle kilder og metode</a></p>
      </div>
    </section>
"""
    return circle_page(
        key="natur",
        title="Drikkevand, pesticider og natur | Synlighed Nu",
        description="Drikkevand, pesticider og natur: se hvor lidt af det sårbare drikkevand der er beskyttet, og hvad det kan koste familien at rense vandet bagefter.",
        kicker="Natur",
        h1="Natur",
        lead="Kun 1,5 % af det sårbare drikkevandsareal er beskyttet efter 27 år. Hvad hvis målet var rent vand i hanen?",
        film="synlighednu-naturcirklen-16x9",
        content=content,
        jumps=[
            ("#andel-natur", "Cirklen"),
            ("#noegletal", "Nøgletal"),
            ("#fordeling", "Fordelingen"),
            ("#grundvand", "Grundvand"),
        ],
    )


def folkestyre() -> str:
    content = """
    <section class="section">
      <div class="wrap">
        <h2 id="noegletal">Hvad koster styresystemet?</h2>
        <div class="stats">
          <div class="stat"><strong>178,8 mia. kr.</strong><span>Generelle offentlige tjenester 2025</span></div>
          <div class="stat"><strong>~29.800 kr.</strong><span>Pr. dansker om året</span></div>
          <div class="stat"><strong>1.472,8 mia. kr.</strong><span>Hele den offentlige sektor</span></div>
          <div class="stat"><strong>+25,8 %</strong><span>Flere årsværk i styringen siden 2015</span></div>
        </div>
        <p>Den offentlige sektor brugte 1.472,8 mia. kr. i 2025, ca. 245.500 kr. pr. dansker. Heraf gik 178,8 mia. kr. (12,1 %) til generelle offentlige tjenester: Folketing, regering, skat, finans, fælles administration, grundforskning, bistand og offentlig gæld. Posten for udøvende og lovgivende organer, skat og finans er vokset 71,4 % på ti år.</p>
      </div>
    </section>

    <section class="section section-alt">
      <div class="wrap">
        <h2 id="fordeling">Folkestyrecirklen 2025</h2>
        <div class="table-wrap stack-wrap">
          <table class="stack-table">
            <thead><tr><th>Område</th><th class="num">Mia. kr.</th><th class="num">Andel</th><th>Note</th></tr></thead>
            <tbody>
              <tr><td data-label="Område">Lovgivning, skat og finans</td><td data-label="Mia. kr." class="num">52,4</td><td data-label="Andel" class="num">29,3 %</td><td data-label="Note">Fra 30,6 mia. kr. i 2015.</td></tr>
              <tr><td data-label="Område">Grundforskning</td><td data-label="Mia. kr." class="num">40,0</td><td data-label="Andel" class="num">22,4 %</td><td data-label="Note">Universiteter og forskningsfonde.</td></tr>
              <tr><td data-label="Område">Generelle tjenester i.a.n.</td><td data-label="Mia. kr." class="num">28,6</td><td data-label="Andel" class="num">16,0 %</td><td data-label="Note">Bl.a. EU-bidrag, valg og tværgående poster.</td></tr>
              <tr><td data-label="Område">Offentlig gæld</td><td data-label="Mia. kr." class="num">25,0</td><td data-label="Andel" class="num">14,0 %</td><td data-label="Note">Renter m.v. Steget igen fra 12,1 mia. kr. i 2020.</td></tr>
              <tr><td data-label="Område">Udviklingsbistand</td><td data-label="Mia. kr." class="num">22,4</td><td data-label="Andel" class="num">12,5 %</td><td data-label="Note">Steget 28,2 % siden 2015.</td></tr>
              <tr><td data-label="Område">Fælles tjenester</td><td data-label="Mia. kr." class="num">10,0</td><td data-label="Andel" class="num">5,6 %</td><td data-label="Note">Personale, indkøb, it og statistik.</td></tr>
              <tr><td data-label="Område">F&amp;U generelt</td><td data-label="Mia. kr." class="num">0,4</td><td data-label="Andel" class="num">0,2 %</td><td data-label="Note">Den mindste delpost.</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <h2>Stat, 98 kommuner og regioner</h2>
        <ul class="list-clean">
          <li><strong>Kommunerne:</strong> 230,9 mia. kr. i løn og 797,4 mia. kr. i samlede bruttoudgifter. De er borgerens primære myndighed.</li>
          <li><strong>Staten:</strong> 124,3 mia. kr. i løn og 1.078,7 mia. kr. i bruttoudgifter, inkl. overførsler.</li>
          <li><strong>Regioner og sociale kasser:</strong> 87,1 mia. kr. i løn og 233,2 mia. kr. i bruttoudgifter tilsammen.</li>
          <li><strong>Arbejdsstyrken:</strong> 786.100 offentligt fuldtidsbeskæftigede i 2. kvartal 2026, 58.123 flere end i 2015.</li>
        </ul>
        <p>Mens hele den offentlige beskæftigelse voksede 8,0 % fra 2015K2 til 2026K2, steg generelle offentlige tjenester med 25,8 %, fra 55.771 til 70.165 fuldtidsbeskæftigede. Undervisning faldt 2,3 %.</p>
      </div>
    </section>

    <section class="section section-alt">
      <div class="wrap">
        <h2 id="fire-tegn">Fire tegn i forvaltningen</h2>
        <div class="steps">
          <article class="step"><h3>Styringen vokser hurtigst</h3><p>Generelle offentlige tjenester voksede over tre gange hurtigere end hele den offentlige sektor.</p></article>
          <article class="step"><h3>46,8 % omgøres</h3><p>På socialområdet steg omgørelsesprocenten i Ankestyrelsen fra 44,9 % i 2024 til 46,8 % i 2025. Når næsten halvdelen må gå om, betaler både borger og kommune to gange.</p></article>
          <article class="step"><h3>It-projekter i gult og rødt</h3><p>Statens It-råd havde 49 igangværende projekter for 11,6 mia. kr. 28,6 % var i forhøjet risiko.</p></article>
          <article class="step"><h3>98 lukkede siloer</h3><p>Ombudsmanden afsluttede 7.125 sager i 2025. Borgeren kan ikke i realtid sammenligne sagsbehandlingstider og fejlprocenter på tværs af kommunerne.</p></article>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <h2>Kommunalreformen 2007</h2>
        <p>Da 271 kommuner blev lagt sammen til 98, var løftet stordriftsfordele og mindre administration. Næsten tyve år senere er besparelsen svær at se. Byrådsmedlemmerne faldt fra 4.647 i 2001 til 2.432 i 2025. Fra 2007 til 2023 steg antallet af akademikere i kommunerne med 10.000 (+80 %), mens den samlede kommunale beskæftigelse faldt med 5.900.</p>
        <p>Større kasser uden et nyt mål får papirarbejdet til at vokse op igen. Strukturreformer uden synlighed flytter omkostningen. De fjerner den ikke.</p>
        <p>Vi kalder det reformer, men det er ofte bare gentagelser.</p>
      </div>
    </section>

    <section class="section section-alt">
      <div class="wrap">
        <h2>Åbenhed og spilleregler</h2>
        <p>Pr. 31. januar 2026 ejer staten helt eller delvist 24 selskaber. GRECO vurderede i 2025, at Danmark kun havde opfyldt 2 af 14 anbefalinger om regeringens topledelse tilfredsstillende. I marts 2026 var der fortsat ikke fremskridt på de 4 anbefalinger om folketingsmedlemmer.</p>
        <p>Kritikere peger på risikoen for interessekonflikter, når grænsen mellem politik, statslige bestyrelser og interesseorganisationer er flydende. Den nuværende model peger på tavshedspligt, tillid og hensynet til at kunne rekruttere bredt.</p>
        <div class="callout">Synlighed Nu spørger: Hvordan sikrer vi klare og åbne spilleregler, der beskytter borgernes tillid?</div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <h2>Hvad hvis målet var borgeren?</h2>
        <div class="steps">
          <article class="step"><h3>Åbent som udgangspunkt</h3><p>Sagsbehandlingstider, omgørelsesprocenter, it-budgetter og administrationens andel bør kunne sammenlignes i realtid.</p></article>
          <article class="step"><h3>Færre regler, klarere mål</h3><p>Når næsten halvdelen af påklagede sager må gå om, er regelsættet en del af problemet. Enklere love frigør hænder til borgeren.</p></article>
          <article class="step"><h3>Rigtigt første gang</h3><p>En sag skal afgøres rigtigt første gang. Gode løsninger i én kommune skal kunne deles med de andre 97.</p></article>
        </div>
      </div>
    </section>

    <section class="section section-alt">
      <div class="wrap sources">
        <h2>Kilder</h2>
        <p>Tallene bygger bl.a. på Danmarks Statistik, Ankestyrelsen og Rigsrevisionen. <a href="/metode">Se alle kilder og metode</a></p>
      </div>
    </section>
"""
    return circle_page(
        key="folkestyre",
        title="Borgerinddragelse, høringer og kommune | Synlighed Nu",
        description="Borgerinddragelse, høringer og kommune: se forvaltningens udgifter, de omgjorte klagesager, og hvordan styret kan tjene borgeren bedre og hurtigere.",
        kicker="Folkestyre",
        h1="Folkestyre",
        lead="178,8 mia. kr. om året til generelle offentlige tjenester. Hvad hvis forvaltningen blev målt på borgerens tid og resultat?",
        film="synlighednu-folkestyrecirklen-16x9",
        content=content,
        jumps=[
            ("#andel-folkestyre", "Cirklen"),
            ("#noegletal", "Nøgletal"),
            ("#fordeling", "Fordelingen"),
            ("#fire-tegn", "Fire tegn"),
        ],
    )


def metode() -> str:
    rows = [
        ("Danmarks Statistik, OFF29", "https://www.statistikbanken.dk/OFF29", "Offentlige udgifter efter formål, 2025. Donuts og flere nøgletal."),
        ("Danmarks Statistik, SHA1", "https://www.statistikbanken.dk/SHA1", "Sundhedsudgifter, 2025. Sidens 242,6 mia. kr."),
        ("Danmarks Statistik, FOLK1A", "https://www.statistikbanken.dk/FOLK1A", "Folketal. 1. januar 2026: 6.025.603. Sidens beløb pr. dansker bruger ca. 6,0 mio."),
        ("Danmarks Statistik, FERT1", "https://www.statistikbanken.dk/FERT1", "Samlet fertilitet. 2025: 1.506 pr. 1.000 kvinder, vist som 1,51."),
        ("Danmarks Statistik, fertilitet", "https://www.dst.dk/da/Statistik/emner/borgere/befolkning/fertilitet", "Samlet fertilitet 2025 og niveauet ca. 2,1 for at holde befolkningen stabil uden ind- og udvandring."),
        ("Danmarks Statistik, HISB3", "https://www.statistikbanken.dk/HISB3", "Fødte og døde."),
        ("Danmarks Statistik, EJ56", "https://www.statistikbanken.dk/EJ56", "Priser på ejerboliger."),
        ("Energistyrelsen, Energistatistik 2025", "https://ens.dk/media/8794/download", "Indenlandsk elforsyning 2025."),
        ("Energinet, 14 elmotorveje", "https://www.energinet.dk/om-nyheder/nyheder/2026/12/16/14-store-projekter-skal-styrke-danmarks-elmotorveje/", "Plan for elnettet efter 2026."),
        ("Finansloven 2026", "https://fm.dk/media/andhpdrs/7-finansministeriet.pdf", "Bloktilskud til Grønland, 4,5 mia. kr. i 2026."),
        ("Klimarådet, Statusrapport 2026", "https://klimaraadet.dk/da/rapport/statusrapport-2026", "Vurdering af klimamålene. Nævnt på energisiden."),
        ("CEPOS", "", "Nævnt på sundhedssiden."),
        ("Sundhedsstyrelsen / SIF", "", "Nævnt på sundhedssiden."),
        ("Lægemiddelstyrelsen", "", "Nævnt på sundhedssiden."),
        ("Danmarks Statistik, OFF25", "", "Nævnt på forsvarssiden."),
        ("Rigsrevisionen", "", "Nævnt på forsvars- og folkestyresiden."),
        ("Krigsudredningen", "", "Nævnt på forsvarssiden, 2019."),
        ("World Bank fertility data via FRED", "https://fred.stlouisfed.org/series/SPDYNTFRTINDNK", "Fertility Rate, Total for Denmark. 1968: 2,12. 1969: 2,00. Nævnt på fremtidssiden."),
        ("Sundhedsdatastyrelsen via DR", "https://www.dr.dk/nyheder/indland/mere-end-hvert-syvende-barn-kommer-nu-til-verden-efter-fertilitetsbehandling", "Børn født efter fertilitetsbehandling, 2025 og 2020. Nævnt på fremtidssiden."),
        ("Svar om fertilitetsbehandling", "https://app-rsjdxp-cms-prod-001.azurewebsites.net/media/xabnn5ju/frr-083-26-frr-spml-om-fertilitetsbehandling-stillet-af-peter-westermann.pdf", "230 mio. kr. til de 9 offentlige fertilitetsklinikker. Nævnt på fremtidssiden."),
        ("Politiken", "https://politiken.dk/danmark/oekonomi/art11090740/Ny-viden-om-hvad-der-afholder-folk-fra-at-f%C3%A5-b%C3%B8rn-v%C3%A6kker-opsigt", "Undersøgelse om boligmarkedet og færre børn, 31. december 2026. Nævnt på fremtidssiden."),
        ("Videnskab.dk", "https://videnskab.dk/krop-sundhed/falder-fertiliteten-efter-35-aarsalderen/", "Kvinders frugtbarhed efter alder, 16. januar 2023. Nævnt på fremtidssiden."),
        ("Danmarks Statistik, FOD11", "https://www.statistikbanken.dk/FOD11", "Gennemsnitsalder for førstegangsfødende kvinder, 2025 og 2008. Nævnt på fremtidssiden."),
        ("Danmarks Statistik, FODPM", "https://www.statistikbanken.dk/FODPM", "Andel af førstegangsfødende under 25 år, 2025 og 2008. Nævnt på fremtidssiden."),
        ("Børne- og Undervisningsministeriet", "", "Nævnt på fremtidssiden."),
        ("TALIS", "https://uvm.dk/aktuelt/nyheder/2025/december/251202-ny-rapport-dagtilbudsledere-efterspoerger-flere-kompetencer-til-det-paedagogiske-arbejde/", "Dagtilbudsledere og kvalificeret personale, december 2025. Nævnt på fremtidssiden."),
        ("Danmarks Statistik, REGK31", "https://www.statistikbanken.dk/REGK31", "Kommunernes nettoudgifter til daginstitutioner. Nævnt på siden om daginstitutioner."),
        ("Danmarks Statistik, NGLK", "https://www.statistikbanken.dk/NGLK", "Bruges til at omregne kommunale udgifter til faste 2025-priser. Nævnt på siderne om daginstitutioner og skole og uddannelse."),
        ("Danmarks Statistik, BOERN8", "https://www.statistikbanken.dk/BOERN8", "Personale i daginstitutioner. Nævnt på siden om daginstitutioner."),
        ("Danmarks Statistik, BOERN1", "https://www.statistikbanken.dk/BOERN1", "Børn pr. voksen i daginstitutioner. Nævnt på siden om daginstitutioner."),
        ("VIVE og EVA", "https://www.vive.dk/da/udgivelser/kvalitet-i-dagtilbud-lxmp14ex/", "Kvalitet i dagtilbud, 2024. Nævnt på siden om daginstitutioner."),
        ("STIL", "", "Nævnt på fremtidssiden."),
        ("Arbejderbevægelsens Erhvervsråd", "https://via.ritzau.dk/pressemeddelelse/15055243/over-43000-unge-er-uden-job-og-uddannelse-politisk-malsaetning-misset-med-5000-personer?publisherId=13560159&lang=da", "Tænketank, ikke officiel kilde. Unge uden job og uddannelse, og andelen af folkeskolens økonomi til specialtilbud."),
        ("VIVE, inklusionstal for skoleåret 2024/25", "https://www.vive.dk/da/udgivelser/vives-kommunetal-20255-nye-inklusionstal-for-skoleaaret-2024-2025-4vl8y1kx/", "Andel af elever i almindelig klasse og specialtilbud. Nævnt på siden om skole og uddannelse."),
        ("Undervisningsministeriet, elevfravær 2025/26", "https://via.ritzau.dk/pressemeddelelse/15302269/nye-tal-elevfravaeret-i-folkeskolen-fortsaetter-med-at-stige?publisherId=13559324&lang=da", "22 % af folkeskoleeleverne havde over 10 % fravær i 2025/26. 20. november 2026."),
        ("Kompetencedækning i folkeskolen", "https://www.rigsrevisionen.dk/revisionssager-arkiv/2026/jun/beretning-om-timetal-og-kompetencedaekning-i-folkeskolen", "Rigsrevisionen, 8. juni 2026. Planlagt og faktisk undervisning. Nævnt på siden om skole og uddannelse."),
        ("Danmarks Statistik, ungdomsuddannelse", "https://www.dst.dk/da/Statistik/udgivelser/NytHtml?cid=53142", "Flere 25-årige med ungdomsuddannelse, 29. juni 2026. Nævnt på siden om skole og uddannelse."),
        ("Undervisningsministeriet, uddannelsesmålsætning", "https://uvm.dk/ministeriet/statistik/forberedende-grunduddannelse/andel-af-en-ungdomsaargang-der-forventes-at-faa-en-uddannelse/", "Målet om, at mindst 90 % af de 25-årige har en ungdomsuddannelse i 2030."),
        ("Undervisningsministeriet, generativ AI", "https://via.ritzau.dk/pressemeddelelse/15308741/strakspakke-2-undervisning-i-grundskolen-bor-forega-uden-generativ-ai?publisherId=13559324&lang=da", "Retningslinjer for generativ AI i grundskolen, 25. november 2026."),
        ("Undervisningsministeriet, Skoletal", "https://uvm.dk/ministeriet/statistik/grundskolen/skoletal/", "Tal for den enkelte skole, fx trivsel, karakterer og fravær."),
        ("Undervisningsministeriet, ordblindhed og karakterer", "https://uvm.dk/aktuelt/nyheder/2025/oktober/251006-elever-med-ordblindhed-faar-hoejere-karakterer-ved-folkeskolens-afgangsproever/", "Gennemsnitlige afgangskarakterer for elever med ordblindhed, 2018/19 og 2024/25. Nævnt på fremtidssiden."),
        ("Københavns Kommune", "", "Nævnt på fremtidssiden."),
        ("Danmarks Nationalbank", "", "Nævnt på fremtidssiden."),
        ("Trivselskommissionen", "", "Nævnt på fremtidssiden."),
        ("Danmarks Statistik, NYT nr. 194", "", "Nævnt på natursiden."),
        ("SGAV", "", "Nævnt på natursiden."),
        ("Finansministeriet", "", "Nævnt på folkestyresiden."),
        ("KL", "", "Nævnt på folkestyresiden."),
        ("VIVE", "", "Nævnt på folkestyresiden."),
        ("EU-Kommissionen", "", "Nævnt på folkestyresiden."),
        ("Øvrige kilder på emnesiderne", "", "År og kilde for sidens nøgletal står i boksen Senest opdateret og definitioner."),
    ]
    groups = [
        ("Fælles", ("OFF29", "FOLK1A", "Øvrige kilder")),
        ("Energi", ("Energistyrelsen", "Energinet", "Finansloven", "Klimarådet")),
        ("Sundhed", ("SHA1", "CEPOS", "Sundhedsstyrelsen", "Lægemiddelstyrelsen")),
        ("Forsvar", ("OFF25", "Rigsrevisionen", "Krigsudredningen")),
        ("Fremtiden", ("FERT1", "Danmarks Statistik, fertilitet", "HISB3", "EJ56", "World Bank", "Sundhedsdatastyrelsen", "fertilitetsbehandling", "Politiken", "Videnskab.dk", "FOD11", "FODPM", "Børne- og Undervisningsministeriet", "TALIS", "REGK31", "NGLK", "BOERN8", "BOERN1", "VIVE og EVA", "inklusionstal", "elevfravær", "Kompetencedækning", "ungdomsuddannelse", "uddannelsesmålsætning", "generativ AI", "Skoletal", "ordblindhed", "STIL", "Arbejderbevægelsens", "Københavns Kommune", "Nationalbank", "Trivselskommissionen")),
        ("Natur", ("NYT nr. 194", "SGAV")),
        ("Folkestyre", ("Finansministeriet", "KL", "VIVE", "EU-Kommissionen")),
    ]
    grouped = []
    used = set()
    for title, keys in groups:
        items = []
        for name, url, use in rows:
            if name in used:
                continue
            if any(key in name for key in keys):
                used.add(name)
                label = f'<a href="{url}" target="_blank" rel="noopener">{name}</a>' if url else name
                items.append(f"<li>{label}. {use}</li>")
        grouped.append(f"<section><h3>{title}</h3><ul>{''.join(items)}</ul></section>")
    leftover = [name for name, _, _ in rows if name not in used]
    if leftover:
        raise SystemExit("Ungrouped sources: " + ", ".join(leftover))
    table = "\n        ".join(grouped)
    body = f"""
    <section class="hero page-hero">
      <div class="wrap">
        <p class="crumb"><a href="/">Synlighed Nu</a> · Metode</p>
        <h1>Metode og kilder</h1>
        <p class="lede">Her står, hvordan tallene er valgt, hvilket år de dækker, og hvor du kan efterprøve dem.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap prose">
        <h2>Sådan vælger vi kilder</h2>
        <p>Vi bruger officiel statistik først. Danmarks Statistik, Energistyrelsen og andre myndigheder går forud for branchetal og skøn. Når en side bruger et skøn, står det ved tallet.</p>
        <h2>Priser og år</h2>
        <p>Beløb er i løbende priser, medmindre siden siger noget andet. Hvert nøgletal har sit eget år. Et tal fra 2024, 2025 eller 2026 skal ikke læses som samme år som et andet tal på siden.</p>
        <h2>Beløb pr. dansker</h2>
        <p>Sitet regner beløb pr. dansker med ca. 6,0 mio. danskere og en familie på 4. Det står også i sidefoden. Danmarks Statistik FOLK1A opgør befolkningen 1. januar 2026 til 6.025.603. De afrundede beløb pr. dansker er ikke genberegnet med det præcise folketal.</p>
        <h2>Opdatering</h2>
        <p>Siderne er senest opdateret 1. januar 2027. Vi retter et tal, når en nyere officiel opgørelse erstatter det tal, siden bruger. Hver emneside har en boks med år og kilde for sidens nøgletal.</p>
        <h2>Fejl</h2>
        <p>Hvis et tal, et år eller en kilde er forkert, så skriv til <a href="mailto:{EMAIL}">{EMAIL}</a>. Skriv gerne siden, tallet og den kilde, du mener er rigtig. Når vi eller læsere finder en fejl, retter vi den mod kilden og noterer rettelsen.</p>
      </div>
    </section>
    <section class="section section-alt">
      <div class="wrap">
        <h2>Kilder brugt på sitet</h2>
        <div class="source-groups">
        {table}
        </div>
        <p>Hver emneside nævner de vigtigste kilder. År og kilde for nøgletal står i boksen Senest opdateret og definitioner.</p>
      </div>
    </section>
"""
    return layout(
        current="metode",
        title="Metode og kilder | Synlighed Nu",
        description="Metode og kilder for Synlighed Nu: officiel statistik først, løbende priser, hvordan beløb pr. dansker er regnet, og kilderne bag alle tallene.",
        canonical=f"{SITE}/metode",
        body=body,
        audio_slug="metode",
    )


def vi_har_spurgt() -> str:
    body = """
    <section class="hero page-hero">
      <div class="wrap">
        <p class="crumb"><a href="/">Synlighed Nu</a> · Vi har spurgt</p>
        <h1>Vi har spurgt</h1>
        <p class="lede">Her viser vi, hvilke spørgsmål vi har sendt til myndigheder, hvornår vi sendte dem, og om vi har fået svar, så alle kan følge med. Svar og tal lægger vi ind, når de kommer.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <h2>Vores spørgsmål</h2>
        <div class="table-wrap stack-wrap">
          <table class="stack-table spurgt-table">
            <thead><tr><th>Dato</th><th>Modtager</th><th>Spørgsmål</th><th>Status</th><th>Svar</th></tr></thead>
            <tbody>
              <tr>
                <td data-label="Dato">1. januar 2027</td>
                <td data-label="Modtager">Sundheds- og Kirkeministeriet</td>
                <td data-label="Spørgsmål">De samlede offentlige udgifter til fertilitetsbehandling 2020–2025 (klinikker og medicintilskud), antal offentlige behandlinger og aldersfordelingen for kvinder, der starter behandling.</td>
                <td data-label="Status">Modtaget 1. januar 2027. Ministeriet bestræber sig på at svare inden fire uger.</td>
                <td data-label="Svar">–</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>
"""
    return layout(
        current="vi-har-spurgt",
        title="Vi har spurgt: vores spørgsmål til myndigheder | Synlighed Nu",
        description="Se hvilke spørgsmål vi har sendt til myndigheder, hvornår vi sendte dem, og om vi har fået svar. Svar og tal lægger vi ind, når de kommer.",
        canonical=f"{SITE}/vi-har-spurgt",
        audio_slug="vi-har-spurgt",
        body=body,
    )


NYT_MONTHS = [
    (
        "Januar 2027",
        [
            ("2. januar 2027", "Ny side om skole og uddannelse: hvad får børnene ud af pengene, og forslaget om ét årligt overblik for hver skole. Fremtidssiden har fået kildehenvisninger og nyeste fraværstal.", "/fremtiden/skole-og-uddannelse"),
            ("2. januar 2027", "Ny side om daginstitutioner: hvor pengene bliver af, åbne regnskaber og udgifterne i faste priser.", "/fremtiden/daginstitutioner#faste-priser"),
            ("2. januar 2027", "Om os har fået et eksempel fra virkeligheden: hvorfor ingen vinder ved at gøre tingene enklere.", "/#eksempel-styresystemer"),
            ("2. januar 2027", "Nyt afsnit på fremtidssiden: fra at kende svaret til at stille spørgsmålet.", "/fremtiden#spoergsmaal"),
            ("2. januar 2027", "Fremtidssiden og forsiden viser, at vi sidst fik børn nok til at holde befolkningen stabil i 1968.", "/fremtiden/faerre-boern"),
            ("2. januar 2027", "Siden Nyt på siden viser, hvad der er nyt eller rettet.", "/nyt"),
            ("2. januar 2027", "Boligsiden fortæller, at kroppen ikke venter på boligmarkedet, og linker til bolig, alder og fertilitet.", "/fremtiden/bolig"),
            ("1. januar 2027", "Oplæsningen følger den nye tekst, og forsidens filmbillede fylder mindre.", "/"),
            ("1. januar 2027", "Fremtidssiden er delt op i en oversigt og tre undersider om bolig, færre børn og bolig, alder og fertilitet.", "/fremtiden"),
            ("1. januar 2027", "Sundhed og Fremtiden forklarer, hvorfor cirklens tal og sidens nøgletal ikke er det samme.", "/sundhed"),
            ("1. januar 2027", "Forsiden har et kort gættespørgsmål, og emnesiderne slutter med den samme invitation til at skrive eller følge med.", "/"),
            ("1. januar 2027", "Tabellerne kan læses på mobil, og overskrifterne viser emnets navn.", "/"),
            ("1. januar 2027", "Forsiden viser først, hvad Synlighed Nu er, og har genveje til bolig, uddannelse og energi.", "/"),
            ("1. januar 2027", "Energisiden er delt op i en oversigt og seks undersider.", "/energi"),
            ("1. januar 2027", "Om os har fået sin egen oplæsning og en tekst om arkitektens tilgang.", "/#om"),
            ("1. januar 2027", "Den nye side Vi har spurgt viser vores spørgsmål til myndigheder.", "/vi-har-spurgt"),
            ("1. januar 2027", "Fremtidssiden har fået et afsnit om bolig, alder og fertilitet, og alderen for førstegangsfødende er opdateret til 2025.", "/fremtiden/bolig-alder-fertilitet"),
            ("1. januar 2027", "Små rettelser: knap 28 procent, naturens beløb for en familie og ministeriets nye navn.", "/"),
        ],
    ),
    (
        "December 2026",
        [
            ("31. december 2026", "Kildelinjen på emnesiderne er gjort kortere.", "/energi"),
            ("31. december 2026", "Metode og kilder kan læses op.", "/metode"),
            ("31. december 2026", "Fire tal på energisiden er rettet, og tabellen kan læses på mobil.", "/energi"),
            ("31. december 2026", "Energisiden har links til kilderne bag tallene.", "/energi"),
            ("31. december 2026", "Hver emneside har en boks med år og kilde, og der er en side om metode.", "/metode"),
            ("31. december 2026", "Cirklerne kan trykkes, og midten viser det valgte felt eller totalen.", "/energi"),
            ("31. december 2026", "Når en side deles, vises sidens egen titel.", "/"),
            ("30. december 2026", "Teksten Om os på forsiden er skrevet om.", "/#om"),
            ("30. december 2026", "Inspiration og Visioner ligger uden for de seks cirkler.", "/inspiration"),
            ("30. december 2026", "Fremtidssiden har fået færre børn som målepunkt og en ny film.", "/fremtiden"),
            ("30. december 2026", "Sidefoden har links til YouTube, X og Instagram.", "/"),
            ("30. december 2026", "Filmene kan startes på mobil, uden at billedet dækker knappen.", "/"),
            ("29. december 2026", "Siderne kan læses op på dansk, og forsiden har pindsvinefilmen.", "/"),
            ("29. december 2026", "Den nye Synlighed Nu-side er åbnet.", "/"),
        ],
    ),
]


def nyt() -> str:
    months = []
    for title, entries in NYT_MONTHS:
        items = []
        for date, text, href in entries:
            items.append(
                f'<li><time>{date}</time> {text} <a href="{href}">Se siden</a></li>'
            )
        months.append(
            f'<section class="nyt-month"><h2>{title}</h2><ol class="nyt-list">{"".join(items)}</ol></section>'
        )
    body = f"""
    <section class="hero page-hero">
      <div class="wrap">
        <p class="crumb"><a href="/">Synlighed Nu</a> · Nyt på siden</p>
        <h1>Nyt på siden</h1>
        <p class="lede">Her kan du se, hvad der er nyt eller rettet på siden.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        {"".join(months)}
      </div>
    </section>
"""
    return layout(
        current="nyt",
        title="Nyt på siden | Synlighed Nu",
        description="Nyt på siden: se hvad der er nyt eller rettet på Synlighed Nu, med dato og link til den side, det gælder.",
        canonical=f"{SITE}/nyt",
        body=body,
        audio_slug="nyt",
    )


def not_found() -> str:
    body = """
    <section class="hero page-hero">
      <div class="wrap">
        <h1>Synlighed Nu</h1>
        <p class="lede">Siden findes ikke. Gå tilbage til forsiden eller vælg en af de seks cirkler.</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="/">Til forsiden</a>
        </div>
      </div>
    </section>
"""
    return layout(
        current="home",
        title="Synlighed Nu · Siden findes ikke",
        description="Siden findes ikke på Synlighed Nu. Gå til forsiden eller en af de seks cirkler.",
        canonical=f"{SITE}/",
        body=body,
    )


INSPIRATION_CARDS = [
    {
        "title": "Batteri ved en solcellepark, der allerede er i drift",
        "text": "Den 14. december 2026 satte European Energy et batteri på 31 MW / 125 MWh i kommerciel drift ved solcelleparken Holmen II i Ringkøbing-Skjern Kommune. Batteriet deler nettilslutning med den eksisterende park på 51 MWp.",
        "learn": "Hvad kan vi lære? Et anlæg, der allerede er bygget, kan få mere værdi, når lagring kobles på den samme nettilslutning.",
        "source_label": "European Energy, 14. december 2026",
        "source_url": "https://dk.europeanenergy.com/2026/12/14/european-energy-har-udbygget-fem-danske-solcelleparker-med-batterier-paa-et-aar/",
    },
    {
        "title": "Solceller på kommunale tage undersøges",
        "text": "Frederikssund Kommune vil undersøge solceller på kommunale bygninger. Den billigste af tre modeller er en analyse af 66 bygninger. Kommunen vil samtidig undersøge et lokalt energifællesskab, hvor overskudsstrøm kan deles med borgere og virksomheder.",
        "learn": "Hvad kan vi lære? Først et afgrænset regnestykke, derefter en beslutning. Der er endnu ikke afsat penge til selve anlæggene.",
        "source_label": "Dansk Byudvikling, 29. december 2026",
        "source_url": "https://dansk-byudvikling.dk/frederikssund-kommune-vil-undersoege-solceller-paa-66-kommunale-bygninger/",
    },
    {
        "title": "En stat bygget til den digitale tidsalder",
        "text": "Estlands officielle e-statsside oplyser, at 100 procent af de offentlige tjenester er online, og at 99 procent af indbyggerne har et id-kort. Digital identitet er adgangen til tjenesterne.",
        "learn": "Hvad kan vi lære? Når målet er borgerens tid, kan staten samle tjenesterne ét sted i stedet for at lade borgeren gå fra kontor til kontor.",
        "source_label": "e-Estonia: Facts and figures",
        "source_url": "https://e-estonia.com/facts-and-figures/",
    },
    {
        "title": "Billigere sol og batterier kan sænke regningen for alle",
        "text": "En analyse fra Synapse Energy Economics, bestilt af Permit Power og omtalt af pv magazine USA den 28. december 2026, finder, at billigere solceller og batterier i hjemmet kan sænke elregningen i syv amerikanske stater. Besparelsen gælder også husstande, der ikke selv sætter anlæg op.",
        "learn": "Hvad kan vi lære? Når mere strøm produceres tæt på forbruget, kan både energipris og behov for netudbygning falde. Det er en beregning for USA, ikke et dansk facit.",
        "source_label": "pv magazine USA, 28. december 2026",
        "source_url": "https://pv-magazine-usa.com/2026/12/28/lower-cost-of-home-solar-and-batteries-could-cut-electric-bills-over-6-billion-a-year-across-seven-states/",
    },
]


def inspiration_cards_html() -> str:
    cards = []
    for card in INSPIRATION_CARDS:
        cards.append(
            f"""
          <article class="glow-card">
            <h3>{card["title"]}</h3>
            <p>{card["text"]}</p>
            <p class="learn">{card["learn"]}</p>
            <p><a href="{card["source_url"]}" target="_blank" rel="noopener">Kilde: {card["source_label"]}</a></p>
          </article>"""
        )
    return "\n".join(cards)


def open_page(*, key: str, title: str, description: str, kicker: str, h1: str, lead: str, content: str) -> str:
    body = f"""
    <section class="hero page-hero open-hero">
      <div class="wrap">
        <p class="crumb"><a href="/">Synlighed Nu</a> · {kicker}</p>
        <p class="motto">Hurtigere. Bedre. Billigere.</p>
        <h1>{h1}</h1>
        <p class="lede">{lead}</p>
        <p class="question">Hvad hvis målet var borgeren?</p>
      </div>
    </section>
    {content}
    <section class="section">
      <div class="wrap">
        <h2>Skriv til os</h2>
        <p>Har du et lyspunkt eller en idé, så skriv til <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
        <div class="cta-row">
          <a class="btn btn-dark" href="/">Tilbage til forsiden</a>
        </div>
      </div>
    </section>
"""
    return layout(
        current=key,
        title=title,
        description=description,
        canonical=f"{SITE}/{key}",
        body=body,
        audio_slug=AUDIO_SLUG[key],
    )


def inspiration() -> str:
    content = f"""
    <section class="section open-section">
      <div class="wrap">
        <p>Vi samler lyspunkter fra Danmark og udlandet, hvor noget er gjort hurtigere, bedre eller billigere. Hvert kort har en kilde. Vi tager kun eksempler med, som vi kan efterprøve.</p>
        <div class="glow-grid">
{inspiration_cards_html()}
        </div>
        <p>Kender du et lyspunkt, vi har overset? Skriv til <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
      </div>
    </section>
"""
    return open_page(
        key="inspiration",
        title="Inspiration: det kan lade sig gøre | Synlighed Nu",
        description="Inspiration og lyspunkter fra Danmark og udlandet, hvor noget er gjort hurtigere, bedre eller billigere. Hvert eksempel har en kilde, vi kan efterprøve.",
        kicker="Inspiration",
        h1="Det kan lade sig gøre",
        lead="Vi leder efter det, der allerede virker. Ikke for at kopiere blindt, men for at se, hvad vi kan lære.",
        content=content,
    )


def visioner() -> str:
    content = """
    <section class="section open-section">
      <div class="wrap prose">
        <h2>Et penalhus, ikke en tung rygsæk</h2>
        <p>Det, vi giver videre til de næste generationer, skal være et penalhus med redskaber. Ikke en tung rygsæk med gamle systemer.</p>
        <p>Ligesom børn får blyanter og viskelæder med til skolen, skal de unge have mulighed for at bygge et liv, der kan hænge sammen.</p>
      </div>
    </section>

    <section class="section section-alt">
      <div class="wrap prose">
        <h2>Unge familier uden unødigt pres</h2>
        <p>Unge og nye familier skal ikke møde unødigt pres for at få hverdagen til at hænge sammen. Det gælder bolig, tid og økonomi.</p>
        <p>Vores vigtigste målepunkt er børn pr. kvinde. I 2025 var den samlede fertilitet 1,51 ifølge Danmarks Statistik. Sidst Danmark lå over 2,1 var i 1968. Tallene og kilderne står på siden om fremtiden.</p>
        <p><a href="/fremtiden#faerre-boern">Se målepunktet på Fremtiden</a></p>
      </div>
    </section>

    <section class="section">
      <div class="wrap prose">
        <h2>Systemer med et nyt mål</h2>
        <p>Mange systemer blev bygget til en gammel industriel opgave. Opgaven ændrede sig, men målet blev ikke skiftet ud.</p>
        <p>Hvad hvis hvert system fik et nyt, målbart mål pr. borger? Så kunne vi se, om resultatet blev hurtigere, bedre og billigere for det menneske, systemet er til for.</p>
      </div>
    </section>

    <section class="section section-alt">
      <div class="wrap">
        <h2>Åbne spørgsmål</h2>
        <ul class="wish-list">
          <li>Hvad hvis målet var de unge familier?</li>
          <li>Hvad hvis vi målte alt pr. borger?</li>
          <li>Hvad hvis borgerne kunne se data live?</li>
          <li>Hvad hvis målet var borgeren?</li>
        </ul>
        <p>Vi har ikke færdige svar. Vi har spørgsmål, der kan efterprøves.</p>
      </div>
    </section>
"""
    return open_page(
        key="visioner",
        title="Visioner for unge familier og børn | Synlighed Nu",
        description="Visioner for fremtiden: unge familier, børn og et samfund målt pr. borger. Åbne spørgsmål om det, vi giver videre til den næste generation i Danmark.",
        kicker="Visioner",
        h1="Hvad hvis ...",
        lead="Vi tænker højt om det, vi giver videre. Åbent, uden partifarve, og med borgeren som mål.",
        content=content,
    )


def main() -> None:
    write(ROOT / "index.html", home())
    write(ROOT / "energi" / "index.html", energi())
    write(ROOT / "energi" / "loesninger" / "index.html", energi_loesninger())
    write(ROOT / "energi" / "omraader" / "index.html", energi_omraader())
    write(ROOT / "energi" / "klimamaal" / "index.html", energi_klimamaal())
    write(ROOT / "energi" / "forude" / "index.html", energi_forude())
    write(ROOT / "energi" / "regnskabet" / "index.html", energi_regnskabet())
    write(ROOT / "energi" / "agilt" / "index.html", energi_agilt())
    write(ROOT / "sundhed" / "index.html", sundhed())
    write(ROOT / "forsvar" / "index.html", forsvar())
    write(ROOT / "fremtiden" / "index.html", fremtiden())
    write(ROOT / "fremtiden" / "bolig" / "index.html", fremtiden_bolig())
    write(ROOT / "fremtiden" / "faerre-boern" / "index.html", fremtiden_faerre_boern())
    write(ROOT / "fremtiden" / "bolig-alder-fertilitet" / "index.html", fremtiden_bolig_alder())
    write(ROOT / "fremtiden" / "daginstitutioner" / "index.html", fremtiden_daginstitutioner())
    write(ROOT / "fremtiden" / "skole-og-uddannelse" / "index.html", fremtiden_skole())
    write(ROOT / "natur" / "index.html", natur())
    write(ROOT / "folkestyre" / "index.html", folkestyre())
    write(ROOT / "inspiration" / "index.html", inspiration())
    write(ROOT / "visioner" / "index.html", visioner())
    write(ROOT / "metode" / "index.html", metode())
    write(ROOT / "vi-har-spurgt" / "index.html", vi_har_spurgt())
    write(ROOT / "nyt" / "index.html", nyt())
    write(ROOT / "404.html", not_found())


if __name__ == "__main__":
    main()
