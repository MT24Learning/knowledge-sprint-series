"""Builds docs/lab/, the MT24 Lab page: the animated episodes of the series.

Called by pages.build(). The data are in lab_data.py; the media sources (videos, covers, cast art) in assets/lab/.
Videos are copied unchanged; posters, cast portraits and the social card are derived here and skipped when
their source has not changed. Never edit docs/lab/ by hand.
"""
import math
import os
import shutil
from datetime import date

from PIL import Image

import lab_data as L
from icons import SOCIAL_ICON, icon
from pages import back_link, crumbs_ld, e, head, person, site_footer

PATH = "lab/"
MEDIA = "docs/lab/media"
SRC = "assets/lab"
CAST = [
    ("mt24", "MT24", "Independent Researcher · Philosophy of Science & Metascience",
     "Researches how science tests its claims and builds AI tools for it. He learns engineering in public, "
     "one sprint at a time, which means he is sometimes wrong on camera, and sometimes the one who catches the mistake.",
     "MT24, a cartoon of Mohammed Tahri: neat dark hair, black rectangular glasses, a short beard and a white lab coat "
     "with MT24 on it."),
    ("anatrope", "Anatropē", "The co-host who checks",
     "Its name is the Greek ἀνατροπή, “overturning”. An original character, a coral pebble with a teal antenna, "
     "whose job is overturning claims by checking them against the sources. It slips too, and then MT24 catches it.",
     "Anatropē, a smiling coral pebble mascot with a teal antenna, waving."),
    # guests: one card each, added when their first episode is made
    ("peira", "Peira", "Guest · The Examiners · from Episode 5",
     "Her name is the Greek πεῖρα, “trial, experiment”. A bubbling lab flask who tests every claim, starting with "
     "her own: her liquid turns amber while a test runs. Her line: “Let’s try it.”",
     "Peira, a smiling round lab flask with green liquid, a cork and a paper tag with the Greek letter pi, waving."),
    ("krisis", "Krisis", "Guest · The Examiners · from Episode 6",
     "Her name is the Greek κρίσις, “judgement”. A brass balance in a judge’s robe who decides only after the evidence "
     "speaks: her beam tilts with every piece of it. Her line: “Show me the evidence.”",
     "Krisis, a smiling brass balance in a dark red judge’s robe with a white collar, her beam tilted to one side."),
    ("skepsis", "Skepsis", "Guest · The Examiners · from Episode 7",
     "Her name is the Greek σκέψις, “a look, an examination”. A magnifying glass in a trench coat who follows every number "
     "back to its source; her right eye grows when she looks closely. Her line: “Where did this data come from?”",
     "Skepsis, a smiling magnifying glass with a violet ring, a brown hat and a trench coat, one eyebrow raised and one "
     "eye magnified."),
    ("diakrisis", "Diakrisis", "Guest · The Examiners · from Episode 8",
     "Her name is the Greek διάκρισις, “telling apart”. A glass prism in a rainbow scarf who splits a word the way she splits "
     "light, and finds the pieces that hide inside. Her line: “These two are not the same.”",
     "Diakrisis, a smiling glass prism with a small brass cap and a scarf in the colours of the rainbow, waving."),
    ("dokimasia", "Dokimasia", "Guest · The Examiners · from Episode 9",
     "Her name is the Greek δοκιμασία, the scrutiny that came before public office in ancient Athens. A wax seal who keeps "
     "the exam closed until it is time. Her line: “Not before the test.”",
     "Dokimasia, a smiling red wax seal on blue ribbons, wearing the brass handle of her stamp as a hat, waving."),
    ("episkepsis", "Episkepsis", "Guest · The Examiners · from Episode 10",
     "Her name is the Greek ἐπίσκεψις, “a visit of inspection”. A lantern who walks into black boxes and lights them from the "
     "inside. Her line: “Let’s look closer.”",
     "Episkepsis, a smiling brass lantern with a warm flame behind her face, waving."),
    ("basanos", "Basanos", "Guest · The Examiners · from Episode 14",
     "His name is the Greek βάσανος, “touchstone”: the dark stone on which gold was rubbed, because the streak it leaves shows "
     "what it is made of. Anatropē’s cousin, a block of black stone with a vein of gold. He says little, and you hear his steps "
     "first.",
     "Basanos, a tall block of black stone with a glowing vein of gold, a pale carved face with a calm smile, stone fists "
     "and a dark red cloak."),
    ("exetasis", "Exetasis", "Guest · The Examiners · from Episode 16",
     "Her name is the Greek ἐξέτασις, “a careful investigation”. An investigator’s notebook who writes everything down and asks "
     "the same question about every link between two facts. A page turns before each new case. Her line: “Correlation or cause?”",
     "Exetasis, a smiling notebook with teal covers like a cape, a wire spiral like curls, a red thread as a scarf and a "
     "fountain pen, one eyebrow raised; on her page, a tick next to the word “cause?”."),
    ("elenchus", "Elenchus", "Guest · The Examiners · from Episode 17",
     "His name is the Greek ἔλεγχος, “refutation”: the questioning of Socrates in Plato’s dialogues. He tells you nothing. He "
     "only asks, until you catch yourself. The eight points of his star are the eight Examiners who came before him.",
     "Elenchus, a question mark of blue glazed tiles set with stars, with a calm bearded face and one raised eyebrow, in a white "
     "robe with a border of small stars, his arms open, floating on a star with eight coloured points."),
]
# Elenchus has a card of his own, drawn after his entrance in Episode 17: the eight Examiners stand around him in the arch, from the
# lower left over the top to the lower right, each a link to its card. The three questions open one inside the other.
EIGHT = ["peira", "krisis", "skepsis", "diakrisis", "dokimasia", "episkepsis", "basanos", "exetasis"]
ASKS = ["Are you sure?", "What would show you that you are wrong?", "Have you looked for it?"]
ELENCHUS_LINE = "That contradicts what you said."
# Basanos has a card of his own too: the gate he fills, and under his feet the touchstone, where the visitor rubs two lumps that look
# alike. The streaks are true to the metals: gold leaves a golden line, pyrite a greenish black one (geology.com, streak test).
BASANOS_LINE = "Does it hold?"
LUMPS = [("gold", "First lump", "Gold."), ("pyrite", "Second lump", "Fool’s gold.")]
# The founders share the first card. Claims they made on camera, two each, from episodes that are out: who, episode, the claim, how the
# other one overturned it. LEADS: the guests with a card of their own; they stand right after the founders.
OVERTURNED = [
    ("mt", 2, "Positive test! It catches 90% of cases. I’m 90% sick!", "1 in 100 sick, 5% false alarms? About 15%."),
    ("cl", 4, "In code, 0.1 + 0.2 equals 0.3. True.", "Run it. False! 0.30000000000000004."),
    ("mt", 3, "I’m 98% sure of everything I say.", "People’s 98% ranges missed the truth about 40% of the time."),
    ("cl", 6, "So a rejected idea is always right!", "Perpetual motion was rejected too, and it’s still wrong."),
]
LEADS = ["elenchus", "basanos"]
STEPS = [
    ("One phase", "Each episode covers one phase of the series, in that phase’s colours, in about two minutes."),
    ("A claim, then a check", "One of them says what many people believe; the other checks it against the sources. "
                              "MT24 and Anatropē share the mistakes, half each across the series."),
    ("Real life", "From Episode 2 on, every idea is followed by an everyday example, animated on screen, so a "
                  "beginner gets it at once."),
    ("Myth busted, then the sprints", "Every episode overturns one common misconception, stamped on screen. "
                                      "The episode is the trailer; the study is in the sprints: concepts, sources "
                                      "and code."),
]
WHO = {"mt": "MT24", "cl": "Anatropē", "peira": "Peira", "krisis": "Krisis", "skepsis": "Skepsis",
       "diakrisis": "Diakrisis", "dokimasia": "Dokimasia", "episkepsis": "Episkepsis", "basanos": "Basanos",
       "exetasis": "Exetasis", "elenchus": "Elenchus",
       # the parts of the trial in Episode 6
       "judge": "Consensus, 1926", "drift": "Continental Drift", "geology": "70 years of geology", "meso": "Mesosaurus",
       "sea": "The sea floor", "science": "The scientific community",
       # the thief of Episode 7
       "leak": "The Leak",
       # the light hall of Episode 8
       "reader": "The Reader", "twins": "The Twins",
       # the candidates of Episode 9
       "sleeper": "The Sleeper", "parrot": "The Parrot",
       # the black box of Episode 10
       "neuron": "The Neuron", "trio": "Three Neurons",
       # the observatory of Episode 11
       "bank": "The word “bank”", "banks": "River Bank and Money Bank"}


# ---------------------------------------------------------------- media


def jpeg(b, name, rel, size):
    """JPEG from assets/lab/name, skipped when made from the same source (same rule as the thumbnails)."""
    b.thumb(os.path.join(b.ROOT, SRC, name), rel, size=size)


def webp(b, name, rel, width):
    """Transparent WebP from a PNG with alpha. Rewritten on every build: the encoder is deterministic, so an
    unchanged source gives the same bytes."""
    im = Image.open(os.path.join(b.ROOT, SRC, name)).convert("RGBA")
    im.thumbnail((width, width * 2), Image.LANCZOS)
    dst = os.path.join(b.ROOT, rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    im.save(dst, "WEBP", quality=88, method=6)


def copy_video(b, name):
    src = os.path.join(b.ROOT, SRC, name)
    dst = os.path.join(b.ROOT, MEDIA, name)
    if os.path.exists(dst) and b.sha256(dst) == b.sha256(src):
        return
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(src, dst)


def media(b):
    jpeg(b, "hero.png", f"{MEDIA}/hero.jpg", (880, 880))
    jpeg(b, "social.png", f"{MEDIA}/social.jpg", (1200, 676))
    for key, *_ in CAST:
        if key != "elenchus":
            webp(b, f"cast-{key}.png", f"{MEDIA}/cast-{key}.webp", 480)
    for name, width in (("elenchus-arch", 960), ("elenchus-figure", 640), ("elenchus-star", 200)):
        webp(b, f"{name}.png", f"{MEDIA}/{name}.webp", width)
    for name, width in (("gate", 1000), ("figure", 640), ("grain", 480), ("gold", 180), ("pyrite", 180), ("streak-gold", 1000), ("streak-pyrite", 1000)):
        webp(b, f"basanos-{name}.png", f"{MEDIA}/basanos-{name}.webp", width)
    for who in ("mt24", "anatrope"):
        for mood in ("calm", "claim", "oops", "check"):
            webp(b, f"founders-{who}-{mood}.png", f"{MEDIA}/founders-{who}-{mood}.webp", 520)
    for name, width in (("wide", 2208), ("middle", 1528), ("tall", 716)):
        webp(b, f"founders-band-{name}.png", f"{MEDIA}/founders-band-{name}.webp", width)
    for key in EIGHT:
        webp(b, f"seal-{key}.png", f"{MEDIA}/seal-{key}.webp", 160)
    for ep in L.EPISODES:
        jpeg(b, ep["cover"], f"{MEDIA}/{poster(ep)}", (720, 1280))
        if ep["video"]:
            copy_video(b, ep["video"])


# ---------------------------------------------------------------- page

def founders_card():
    """The first card: MT24 on one side, Anatropē on the other, and between them a claim that the visitor overturns."""
    mt, cl = CAST[0], CAST[1]
    w = ['      <article class="cast-card founders reveal" id="cast-founders" data-who="mt">',
         "        <header><p>The founders · since Episode 0</p>",
         '          <h3><span class="mt">MT24</span> <i>&amp;</i> <span class="cl">Anatropē</span></h3></header>']
    for who, (key, name, _, _, alt) in (("mt", mt), ("cl", cl)):
        w.append(f'        <div class="host {who}">')
        for mood in ("calm", "claim", "oops", "check"):
            w.append(f'          <img class="{mood}" src="media/founders-{key}-{mood}.webp" width="520" height="616" loading="lazy" '
                     f'alt="{e(alt) if mood == "calm" else ""}">')
        w.append("        </div>")
    w += ['        <div class="ring">', '          <ol class="claims">']
    for k, (who, n, claim, turn) in enumerate(OVERTURNED):
        a, z = ("MT24", "Anatropē") if who == "mt" else ("Anatropē", "MT24")
        w += [f'            <li class="{who}{" now" if k == 0 else ""}">',
              f'              <div class="say"><p>{a} claims · Episode {n}</p><blockquote>“{e(claim)}”</blockquote></div>',
              f'              <div class="turn"><p>{z} overturns it</p><blockquote>“{e(turn)}”</blockquote></div>',
              "            </li>"]
    w += ["          </ol>", '          <button type="button" class="over">Overturn it</button>',
          '          <p class="sr-only" role="status"></p>', "        </div>", '        <div class="both">']
    for who, greek, (key, name, role, text, _) in (("mt", "", mt), ("cl", ' <span lang="grc">ἀνατροπή</span>', cl)):
        w += [f'        <div class="about {who}" id="cast-{key}">',
              f"          <h4>{e(name)}{greek}</h4><p class=\"role\">{e(role)}</p>", f"          <p>{e(text)}</p>", "        </div>"]
    w += ["        </div>", '        <p class="pact">They share the mistakes, half each. That is the partnership. '
          "<span>The frame is a Möbius band: two colours, one side.</span></p>", "      </article>"]
    return w


def basanos_card(key, name, role, text, alt):
    """The card of Basanos: his gate, few words, and the touchstone to try. Each lump is a range input; site.js draws its streak."""
    w = [f'      <article class="cast-card {key} reveal" id="cast-{key}">',
         '        <div class="gate">',
         '          <img class="wall" src="media/basanos-gate.webp" width="1000" height="1000" loading="lazy" alt="">',
         f'          <img class="figure" src="media/basanos-figure.webp" width="640" height="768" loading="lazy" alt="{e(alt)}">',
         "        </div>",
         '        <div class="words">',
         f'          <hgroup><h3>{e(name)} <span lang="grc">βάσανος</span></h3><p>{e(role)}</p></hgroup>',
         f'          <p class="line">“{e(BASANOS_LINE)}”</p>',
         f"          <p>{e(text)}</p>",
         "        </div>",
         '        <div class="stone">',
         '          <p class="try">Two lumps. Both shine. Rub them on the stone:</p>']
    for kind, label, verdict in LUMPS:
        w += [f'          <div class="rub {kind}">',
              f'            <label for="rub-{kind}">{e(label)}</label>',
              f'            <div class="lane"><input type="range" id="rub-{kind}" min="0" max="100" value="0" autocomplete="off"></div>',
              f'            <output for="rub-{kind}">{e(verdict)}</output>',
              "          </div>"]
    w += ['          <p class="now">Now, your claim.</p>', "        </div>", "      </article>"]
    return w


def elenchus_card(key, name, role, text, alt):
    """The card of Elenchus: the arch of stars on one side, his words on the other."""
    names = {k: n for k, n, *_ in CAST}
    w = [f'      <article class="cast-card {key} reveal" id="cast-{key}">',
         '        <div class="arch">',
         '          <img class="wall" src="media/elenchus-arch.webp" width="960" height="864" loading="lazy" alt="">',
         f'          <img class="figure" src="media/elenchus-figure.webp" width="640" height="768" loading="lazy" alt="{e(alt)}">',
         '          <img class="star" src="media/elenchus-star.webp" width="200" height="200" loading="lazy" alt="">',
         '          <ul class="eight" aria-label="The eight Examiners before him">']
    for i, k in enumerate(EIGHT):
        a = math.radians((-121, -94, -68, -42, 42, 68, 94, 121)[i])
        x, y = (480 + 338 * math.sin(a)) / 9.6, (452 - 350 * math.cos(a)) / 8.64
        w.append(f'            <li class="{k}" style="--i:{i};left:{x:.1f}%;top:{y:.1f}%"><a href="#cast-{k}">'
                 f'<img src="media/seal-{k}.webp" width="160" height="160" loading="lazy" alt="{e(names[k])}"></a></li>')
    w += ["          </ul>", "        </div>",
          '        <div class="words">',
          f'          <hgroup><h3>{e(name)} <span lang="grc">ἔλεγχος</span></h3><p>{e(role)}</p></hgroup>',
          f'          <p class="line">“{e(ELENCHUS_LINE)}”</p>',
          f"          <p>{e(text)}</p>",
          '          <p class="try">Try him on something you believe:</p>',
          f'          <details class="ask"><summary>{e(ASKS[0])}</summary>',
          f'            <details class="ask"><summary>{e(ASKS[1])}</summary>',
          f'              <p class="ask">{e(ASKS[2])}</p>',
          "            </details>", "          </details>",
          "        </div>", "      </article>"]
    return w


def poster(ep):
    return f"episode-{ep['n']:02d}.jpg"


def released(ep, today=None):
    return bool(ep["video"]) and date.fromisoformat(ep["premiere"]) <= (today or date.today())


def nice(iso):
    d = date.fromisoformat(iso)
    return f"{d.day} {d.strftime('%b %Y')}"


def mmss(seconds):
    return f"{seconds // 60}:{seconds % 60:02d}"


def phase_link(b, ep, texts, up):
    p = next((p for p in b.PHASES if p["n"] == ep["phase"]), None)
    if not p:
        return None, None
    if p["n"] in texts:
        return f"{up}phases/{p['n']}/", p
    return f"{b.REPO_URL}/blob/main/phases/{b.phase_dir(p)}/README.md", p


def episode_card(b, ep, texts, up, first):
    live = released(ep)
    href, p = phase_link(b, ep, texts, up)
    cls = "ep" if live else "ep soon"
    w = [f'<article class="{cls} reveal" id="episode-{ep["n"]}" aria-labelledby="ep-{ep["n"]}-title">']
    if live:
        lazy = ' loading="lazy"'
        w.append(f'  <video controls playsinline preload="none"{lazy} width="720" height="1280" '
                 f'poster="media/{poster(ep)}" aria-labelledby="ep-{ep["n"]}-title" '
                 f'aria-describedby="ep-{ep["n"]}-line">'
                 f'<source src="media/{ep["video"]}" type="video/mp4">'
                 f'<a href="media/{ep["video"]}">Download Episode {ep["n"]} (MP4)</a></video>')
    else:
        w.append(f'  <div class="media"><img src="media/{poster(ep)}" width="720" height="1280" loading="lazy" '
                 f'alt=""><span class="ep-flag"><span class="dot"></span>Premieres '
                 f'<time datetime="{ep["premiere"]}">{nice(ep["premiere"])}</time></span></div>')
    w.append("  <header>")
    w.append(f'    <p class="meta"><span>Episode {ep["n"]:02d}</span><span>{e(ep["scope"])}</span></p>')
    w.append(f'    <h3 id="ep-{ep["n"]}-title">{e(ep["title"])}</h3>')
    w.append("  </header>")
    w.append("  <div>")
    w.append(f'    <p class="line" id="ep-{ep["n"]}-line">{e(ep["line"])}</p>')
    if ep["myth"]:
        w.append(f'    <p class="myth"><b>Myth busted</b> {e(ep["myth"])}</p>')
    facts = [f'{icon("clock")}<span>{mmss(ep["seconds"])}</span>',
             f'{icon("translate")}<span>English · <span lang="ar">العربية</span></span>']
    w.append('    <ul class="ep-facts">' + "".join(f"<li>{x}</li>" for x in facts) + "</ul>")
    if live:
        w.append('    <details class="script">')
        w.append(f'      <summary>{icon("journal-text")}Read the dialogue</summary>')
        w.append("      <ol>")
        for who, en, ar in ep["dialogue"]:
            w.append(f'        <li class="{who}"><b>{WHO[who]}</b><p>{e(en)}</p>'
                     f'<p lang="ar" dir="rtl">{e(ar)}</p></li>')
        w.append("      </ol>")
        w.append("    </details>")
    w.append("  </div>")
    w.append("  <footer>")
    if live and ep["posts"]:
        w.append('    <ul class="watch" aria-label="Watch Episode ' + str(ep["n"]) + ' on">')
        for name, url in ep["posts"].items():
            w.append(f'      <li><a href="{e(url)}">{icon(SOCIAL_ICON[name])}<span>{name}</span>'
                     f'<span class="sr-only"> (Episode {ep["n"]})</span></a></li>')
        w.append("    </ul>")
    if p:
        w.append(f'    <a class="more" href="{href}">Read Phase {p["n"]}<span class="sr-only">, {e(p["title"])},</span>'
                 f' sprints {icon("arrow-right")}</a>')
    elif not live:
        w.append('    <p class="more muted">Coming soon on all three accounts</p>')
    w.append("  </footer>")
    w.append("</article>")
    return w


def next_card(nxt):
    return ['<article class="ep next reveal" aria-labelledby="ep-next-title">',
            f'  <div class="media"><span class="ep-num" aria-hidden="true">{nxt["n"]:02d}</span>'
            f'<span class="ep-flag"><span class="dot"></span>In production</span></div>',
            "  <header>",
            f'    <p class="meta"><span>Episode {nxt["n"]:02d}</span><span>{e(nxt["scope"])}</span></p>',
            f'    <h3 id="ep-next-title">{e(nxt["title"])}</h3>',
            "  </header>",
            '  <p class="line">Being written and animated now. It follows the colours of its phase.</p>',
            "</article>"]


def video_ld(b, ep):
    url = b.SITE_URL + PATH
    return {"@type": "VideoObject", "name": f"MT24 Lab · Episode {ep['n']}: {ep['title']}",
            "description": ep["line"], "thumbnailUrl": url + "media/" + poster(ep),
            "uploadDate": ep["premiere"], "duration": f"PT{ep['seconds']}S", "contentUrl": url + "media/" + ep["video"],
            "inLanguage": "en", "url": f"{url}#episode-{ep['n']}"}


def page(b, texts):
    up = "../"
    live = [ep for ep in L.EPISODES if released(ep)]
    description = ("MT24 Lab: the Knowledge Sprint Series in short animated episodes, one per phase, with English "
                   "dialogue and Arabic subtitles. MT24 makes a claim; his co-host Anatropē checks it.")
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "MT24 Lab",
          "url": b.SITE_URL + PATH, "description": description, "inLanguage": "en", "author": person(b),
          "isPartOf": {"@type": "CreativeWorkSeries", "name": "MT24 Learning — Knowledge Sprint Series", "url": b.SITE_URL},
          "hasPart": [video_ld(b, ep) for ep in live]}
    w = head(b, title="MT24 Lab · Animated episodes · Knowledge Sprint Series", description=description, path=PATH,
             image="lab/media/social.jpg", image_size=(1200, 676), depth=1,
             jsonld=[ld, crumbs_ld(b, [("Home", ""), ("MT24 Lab", PATH)])], kind="website")
    latest = live[-1] if live else None
    w += ['<main id="main" class="lab">',
          '<nav class="crumbs wrap" aria-label="Breadcrumb" data-pagefind-ignore>',
          "  " + back_link(up, "the series") + f'<a href="{up}">Home</a><span>/</span>'
          '<span aria-current="page">MT24 Lab</span>', "</nav>",
          '<section class="lab-hero" aria-labelledby="lab-title">',
          '  <div class="wrap lab-hero-grid">',
          '    <div class="lab-hero-text">',
          f'      <p class="label">{icon("camera-reels")} MT24 Lab · animated episodes</p>',
          '      <h1 id="lab-title">The series, <em>one phase per episode</em>.</h1>',
          '      <p class="lede">MT24 and his co-host Anatropē turn each phase of the Knowledge Sprint Series into a '
          "short animated episode, with English dialogue and Arabic subtitles. MT24 makes a claim; Anatropē checks "
          "it against the sources.</p>",
          '      <div class="actions">']
    if latest:
        w.append(f'        <a class="btn primary" href="#episode-{latest["n"]}">{icon("play-fill")}'
                 f'Watch Episode {latest["n"]}</a>')
    w += [f'        <a class="btn ghost" href="#follow-lab">Follow {e(L.HANDLE)}</a>',
          "      </div>",
          '      <ul class="lab-facts">',
          f'        <li><b>{len(live)}</b><span>episode{"s" if len(live) != 1 else ""} out</span></li>',
          f'        <li><b>{b.TOTAL_PHASES}</b><span>phases, one episode each</span></li>',
          '        <li><b>EN · AR</b><span>English and Arabic subtitles</span></li>',
          "      </ul>",
          "    </div>",
          '    <figure class="lab-art">',
          '      <img src="media/hero.jpg" width="880" height="880" fetchpriority="high" '
          'alt="MT24, in a white lab coat and black glasses, smiling, with Anatropē, a coral pebble mascot with a '
          'teal antenna, waving from his shoulder">',
          "    </figure>",
          "  </div>",
          "</section>",
          '<section id="episodes" class="block" aria-labelledby="episodes-title">',
          '  <div class="wrap">',
          '    <p class="label">Episodes</p>',
          '    <h2 id="episodes-title">One phase, one episode</h2>',
          '    <p class="sub">Each episode runs about two minutes and covers one phase. The captions are part of the '
          "video, in English and Arabic, and every card holds the full dialogue to read.</p>",
          '    <div class="ep-grid">']
    for k, ep in enumerate(L.EPISODES):
        w += ["      " + line for line in episode_card(b, ep, texts, up, first=(k == 0))]
    if L.NEXT:
        w += ["      " + line for line in next_card(L.NEXT)]
    w += ["    </div>", "  </div>", "</section>",
          '<section id="how" class="block alt" aria-labelledby="how-title">',
          '  <div class="wrap">',
          '    <p class="label">How an episode works</p>',
          '    <h2 id="how-title">A claim, a check, an example</h2>',
          '    <ol class="parts lab-steps">']
    for k, (title, text) in enumerate(STEPS, 1):
        w.append(f'      <li class="reveal"><span class="n">{k:02d}</span><h3>{title}</h3><p>{text}</p></li>')
    w += ["    </ol>", "  </div>", "</section>",
          '<section id="cast" class="block" aria-labelledby="cast-title">',
          '  <div class="wrap">',
          '    <p class="label">The cast</p>',
          '    <h2 id="cast-title">Meet the cast</h2>',
          '    <p class="sub">Two hosts, MT24 and Anatropē. From Episode 5 on, a guest joins them: The Examiners, characters '
          "named after Greek words for testing.</p>",
          '    <div class="cast leads">']
    w += founders_card()
    cards = {c[0]: c for c in CAST}
    for key in LEADS:
        w += {"basanos": basanos_card, "elenchus": elenchus_card}[key](*cards[key])
    w += ["    </div>", '    <div class="cast">']
    for key, name, role, text, alt in CAST[2:]:
        if key in LEADS:
            continue
        w += [f'      <article class="cast-card {key} reveal" id="cast-{key}">',
              f'        <img src="media/cast-{key}.webp" width="480" height="576" loading="lazy" alt="{e(alt)}">',
              f"        <hgroup><h3>{e(name)}</h3><p>{e(role)}</p></hgroup>",
              f"        <p>{e(text)}</p>",
              "      </article>"]
    w += ["    </div>", "  </div>", "</section>",
          '<section id="follow-lab" class="block alt" aria-labelledby="follow-lab-title">',
          '  <div class="wrap lab-follow">',
          "    <div>",
          '      <p class="label">Follow MT24 Lab</p>',
          f'      <h2 id="follow-lab-title">New episodes on {e(L.HANDLE)}</h2>',
          '      <p class="sub">Each episode is posted on TikTok, Instagram and Facebook, after the sprint images of its '
          "phase, and then added here.</p>",
          '      <ul class="pills follow-pills" aria-label="MT24 Lab online">']
    for name, url in L.ACCOUNTS:
        w.append(f'        <li><a href="{url}">{icon(SOCIAL_ICON[name])}<span>{name}</span></a></li>')
    w += ["      </ul>",
          "    </div>",
          '    <aside class="made" aria-labelledby="made-title">',
          f'      <h3 id="made-title">{icon("patch-check")}How the episodes are made</h3>',
          "      <p>Each episode is drawn and animated in code. The voices are AI-generated with the open Kokoro "
          "text-to-speech model, and the episodes are written and produced with Claude, an AI assistant by "
          "Anthropic. Every fact is checked against the sources of its sprints before the episode is made, and "
          "each post carries an AI label.</p>",
          "    </aside>",
          "  </div>",
          "</section>",
          "</main>"]
    w += site_footer(b, up)
    return "\n".join(w)


def build(b, texts):
    media(b)
    b.write("docs/lab/index.html", page(b, texts))
