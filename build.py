#!/usr/bin/env python3
"""Builds the Ian Cecil Scott site: shared header/footer, home, music & research, one page per work.
Edit WORKS below to add or change a composition, then run: python3 build.py"""
import html, json, pathlib, re

ROOT = pathlib.Path(__file__).parent
E = html.escape

import hashlib as _h, pathlib as _p
# version stamp from the shared files' contents, so browsers fetch them again whenever they change
VER = _h.sha1(b"".join(_p.Path(__file__).with_name("assets").joinpath(f).read_bytes() for f in ("base.css", "site.js"))).hexdigest()[:8]
SPX_VER = _h.sha1(b"".join(_p.Path(__file__).with_name("assets").joinpath(f).read_bytes() for f in ("spatial.js", "spatial-rotate.js"))).hexdigest()[:8]  # the 3D room script has its own stamp, so a change to it reaches returning visitors
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:ital,wght@0,400;0,500;0,600;1,400&family=Red+Hat+Display:wght@500;600;700&family=Spline+Sans+Mono:wght@400;500&display=swap" rel="stylesheet">'
DL = '<svg class="ar" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v12M6 11l6 6 6-6M5 20h14"/></svg>'
AR = '<svg class="ar" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17L17 7M9 7h8v8"/></svg>'
BACK = '<svg class="ar bkar" viewBox="0 0 24 24" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg>'
# Public address of the site. When a custom domain is set in Settings → Pages, GitHub adds a CNAME file
# to the repository and every following build switches canonical links, sitemap, robots and the 404 page to it.
_CNAME = _p.Path(__file__).with_name("CNAME")
SITE = f"https://{_CNAME.read_text().strip()}/" if _CNAME.exists() and _CNAME.read_text().strip() else "https://iancecilscott1989.github.io/website/"
BASE = "/" + SITE.split("/", 3)[3]  # path of the site on its host, for the 404 page
SHARE = "img/og.jpg"  # image shown when a page is shared (1200 x 630)
FORM = "https://docs.google.com/forms/d/e/1FAIpQLSdXKj0rUi1263i6_4mICHJiOPkB_OI9S_hbMTtZL4k-lpKZRg/viewform"
# Public contact address: info@ on the domain, forwarded to Ian's inbox (set up at LetsHost, Dec 2026).
# The repository variable SITE_EMAIL, if set, takes its place. Never put a private address here.
import os
EMAIL = os.environ.get("SITE_EMAIL", "").strip() or "info@iancecilscott.com"

NAV = [("home", "Home", "index.html"), ("about", "About", "about.html"), ("music", "Scores", "music.html"), ("media", "Media", "media.html"),
       ("research", "Research", "research.html"), ("podcast", "Podcast", "podcast.html"),
       ("lab", "Open Lab", "lab.html"), ("photo", "Photo", "photo.html")]

# ---------------------------------------------------------------- works
WORKS = [
 dict(slug="millennium-sunset-concert", no="01", title="Millennium Sunset Concert", year="2018", kind="Orchestra",
      instr="Orchestra: flute, oboe, clarinet, bassoon, horn, trumpet, suspended cymbal, tambourine, celesta, harp and strings", dur="", dur_short="Orchestra",
      list_line="Four movements after the four elements, for the thousandth anniversary of the Abbey of San Miniato al Monte, Florence.",
      context="Commissioned by Associazione Passignano for the millenary of the Abbey of San Miniato al Monte, founded in 1018, and conceived after conversations with Abbot Bernardo.",
      premiere="Orchestra La Filharmonie, conducted by Nima Keshavarzi; Abbey of San Miniato al Monte, Florence, June 2018", performers="Orchestra La Filharmonie, cond. Nima Keshavarzi",
      p1="A four-movement orchestral work written for the thousandth anniversary of the Abbey of San Miniato al Monte in Florence. The movements follow the four elements and the Benedictine tradition of the Abbey.",
      p2="Each movement draws on a different sound culture — East Asian, Yiddish, Middle Eastern and North African, and Western — so that music becomes a shared language for dialogue between cultures.",
      form="I Acqua (Water) · II Aria (Air) · III Fuoco (Fire) · IV Terra (Earth)",
      hero="img/ml-hero.jpg", hero_alt="The title page of the score, Millennium Composition",
      pages=[("img/ml-p01.jpg", "Cover", "Title page of the full score."),
             ("img/ml-p02.jpg", "Instrumentation", "The orchestra, and the dedication to Abbot Bernardo and the brothers of San Miniato, 21 June 2018."),
             ("img/ml-p05.jpg", "I · Acqua", "Opening of the first movement, Adagio: echoes of China, Japan and Mongolia."),
             ("img/ml-p18.jpg", "II · Aria", "Opening of the second movement, Andante: Yiddish music, from Russia to the Balkans."),
             ("img/ml-p39.jpg", "III · Fuoco", "Opening of the third movement."),
             ("img/ml-p60.jpg", "IV · Terra", "Opening of the fourth movement, Andante.")],
      score_total=83, paper="A4", video="1_MCIEJ0Rk8kF5l_ygZHIizpBEhA_qxS_"),
 dict(slug="grey-light", no="02", title="Grey Light", year="2022–23", kind="Wind ensemble & choir",
      instr="Wind ensemble with timpani and three percussionists; SATB choir", dur="c. 4′", dur_short="4′",
      list_line="Long sustained clusters, “stripes of sound”, trading places between foreground and background.",
      context="Doctoral portfolio, TU Dublin (3.4 Conceptual and stochastic compositions).",
      premiere="TU Dublin Wind Ensemble, cond. Connor O’Riordan, with the Choir Society prepared by Simon Harden; Concert Hall, TU Dublin, May 2024", performers="Wind ensemble, cond. Connor O’Riordan · Choir Society, prepared by Simon Harden",
      p1="Grey Light is built from long sustained clusters of notes — “stripes of sound” — orchestrated to blend one on top of another, switching continuously between foreground and background. The idea of foreground and background comes from M. C. Escher’s Relativity.",
      p2="A choir sings Psalm 43, “Júdica me, Deus”. In the central section the syllables of the words are divided between the voices, creating a mixture of vowels.",
      form="A Explosive and blinding · B Softly fragile · C Mysteriously dangerous · D Suspended · E Furiously · F Exhausted",
      hero="img/gl-hero.jpg", hero_alt="Grey sky with a blurred burst of light, from the cover of the score",
      pages=[("img/gl-p01.jpg", "Cover", "Cover of the full score."),
             ("img/gl-p05.jpg", "Notes", "Performance instructions, choir text and translation."),
             ("img/gl-p06.jpg", "Bars 1–5", "A — Explosive and blinding. Full ensemble and choir, ff."),
             ("img/gl-p09.jpg", "Bars 18–22", "C — Mysteriously dangerous."),
             ("img/gl-p12.jpg", "Bars 35–41", "E — Furiously.")],
      score_total=15, paper="A3", video="1-ZD4kPP0Fs-n8-EbB81mx5uwBSFTI2o0"),
 dict(slug="interference", no="03", title="Interference", year="2023", kind="Chamber ensemble",
      instr="Flute, bass clarinet in B♭, violin, cello", dur="c. 4′", dur_short="4′",
      list_line="Extended techniques that imitate the distortion of radio waves and electrical devices, on acoustic instruments.",
      context="Doctoral portfolio, TU Dublin (3.3 Alternative notation and instrumental research). Irish Research Council, Government of Ireland Postgraduate Scholarship.",
      premiere="Concorde Ensemble, Recital Hall, TU Dublin, May 2023", performers="Concorde Ensemble",
      p1="Interference uses extended techniques to recreate the distortions and interferences you hear when sound travels through radio waves or electrical devices — but with four acoustic instruments only.",
      p2="The score is interactive: most of its extended-technique symbols link to an audio or video demonstration of the sound required. It also introduces a violin multiphonic played with the bow hair divided across both sides of the bridge, so the two sides produce a mix of unstable harmonics.",
      form="A Delicate but with character · B Deep and metallic · C Deep and metallic · D Loud, static and distorted",
      hero="img/int-hero.jpg", hero_alt="Detail of the score: flute flutter-tongue sextuplets rising from ppp to ff",
      pages=[("img/int-p01.jpg", "Title page", "Title page of the full score."),
             ("img/int-p02.jpg", "Notes", "Ensemble, notes and performance instructions."),
             ("img/int-p04.jpg", "Bars 1–14", "A — Delicate but with character. Multiphonics in flute and bass clarinet, split tones in the cello."),
             ("img/int-p07.jpg", "Bars 40–49", "C — Deep and metallic. Flutter-tongue sextuplets rising from ppp to ff."),
             ("img/int-p09.jpg", "Bars 56–60", "D — Loud, static and distorted. The violin multiphonic across the bridge.")],
      score_total=11, paper="A4", video="1V9OQ6RI7K4akvrAp797ZNdHE-wvP5JGr"),
 dict(slug="reverso", no="04", title="Reverso", year="2024", kind="Chamber ensemble",
      instr="Flute, bass clarinet in B♭, violin, cello", dur="c. 7′", dur_short="7′",
      list_line="The “rewind” sound of tape, written for acoustic instruments.",
      context="Doctoral portfolio, TU Dublin (3.3 Alternative notation and instrumental research).",
      premiere="Concorde Ensemble: Meadhbh O’Rourke, flute; Patrick Burke, bass clarinet; Larissa O’Grady, violin; Martin Johnson, cello. Recital Hall, TU Dublin, 2 May 2024", performers="Concorde Ensemble",
      p1="Reverso mixes the traditional techniques of countermotion, retrograde and inversion with a new one: reverse. It explores the familiar sound of “rewind” on acoustic instruments, writing reversed audio processes and ADSR envelopes as playable notation.",
      p2="Accents are used against their usual meaning: placed at the end of a crescendo, they punctuate the last sound, as a reversed note does. Written-out accelerandi and ritardandi, multiphonics, slap tongue and bowing that moves between sul ponticello and sul tasto complete the palette.",
      form="",
      hero="img/rev-hero.jpg", hero_alt="Detail of the score of Reverso: a flute multiphonic over bass clarinet, violin and cello",
      pages=[("img/rev-p01.jpg", "Title page", "Title page of the full score."),
             ("img/rev-p02.jpg", "Notes", "Ensemble, notes, interpretation and performance instructions."),
             ("img/rev-p04.jpg", "Opening", "The opening page."),
             ("img/rev-p08.jpg", "Bridge B–C", "The bridge between sections B and C, with slap tongue in the bass clarinet."),
             ("img/rev-p14.jpg", "Middle", "A page from the middle of the work.")],
      score_total=23, paper="A4", video="1aXQN1ic7GKQ5EjHkanrVkGdxS5vsU52S"),
 dict(slug="all-day-i-hear-the-noise-of-waters", no="05", title="All Day I Hear the Noise of Waters", year="2021", kind="Soprano & piano",
      instr="Soprano and piano", dur="c. 2′40″", dur_short="2′40″",
      list_line="James Joyce’s poem set as waves: random, then ferocious, then calm again.",
      context="Written for a composition workshop with Dr Rhona Clarke, TU Dublin. Doctoral portfolio (3.4 Conceptual and stochastic compositions). Setting of the poem from Joyce’s Chamber Music (1907).",
      premiere="Elizabeth Hilliard, soprano; David Bremner, piano. East Quad Concert Hall, TU Dublin, April 2021", performers="Elizabeth Hilliard, soprano · David Bremner, piano",
      p1="A setting of James Joyce’s poem from Chamber Music. The piano represents the endless, random waves of the sea — first calm, then ferocious, then calm again — through arpeggiated patterns that spread from a centre like a drop in a pond and come back as a wave.",
      p2="Recordings of sea waves were translated into musical structure, with natural motion used as a stochastic generator. The singer is also an actor: markings such as “Frightened” or “Exhausted” ask for rough, extreme sounds — talking, heavy breathing, screaming — not shallow ones.",
      form="",
      hero="img/ad-hero.jpg", hero_alt="Detail of the score: a wave of piano arpeggios under the soprano line",
      pages=[("img/ad-p02.jpg", "Poem & notes", "The poem and the composer’s notes for the musicians."),
             ("img/ad-p03.jpg", "Pattern cells", "The pattern cells of the piano and the voice."),
             ("img/ad-p04.jpg", "Wave representation", "How the waves are written."),
             ("img/ad-p06.jpg", "Opening", "The first page of music."),
             ("img/ad-p09.jpg", "Waves", "Arpeggio waves in the piano.")],
      score_total=13, paper="A4 landscape", video="1vMxusXOHNhuE-L7wfJMRwbqq5Ns0O1C2"),
 dict(slug="studio-n1", no="06", title="Studio N.1", year="2025", kind="Two bowed guitars",
      instr="Two acoustic guitars played with a violin bow", dur="", dur_short="Study",
      list_line="A violin bow on the acoustic guitar: cello, bagpipes, organ and hurdy-gurdy colours.",
      context="Doctoral portfolio, TU Dublin (3.3 Alternative notation and instrumental research).",
      premiere="", performers="",
      p1="Studio N.1 explores what happens when a violin bow is drawn across an acoustic guitar. Through long experimentation the technique gave a range of unexpected timbres: the cello, bagpipes, organ tones, the viola da gamba and the drone of a hurdy-gurdy.",
      p2="The guitar is held upright like a cello. Because its strings lie flat, the angle of the bow decides how many strings sound together, and harmonics appear so easily that lightly touching the strings while gliding along the fingerboard gives a “seagull” effect.",
      form="",
      hero="img/sn-hero.jpg", hero_alt="Detail of the score of Studio N.1: chords for two bowed guitars",
      pages=[("img/sn-p01.jpg", "Title page", "Title page of the full score."),
             ("img/sn-p02.jpg", "Technique", "Technique, precautions, playing guide and bowing areas."),
             ("img/sn-p03.jpg", "Harmonics & legend", "Harmonics, the seagull effect and the legend of symbols."),
             ("img/sn-p04.jpg", "Opening", "The first page of music."),
             ("img/sn-p07.jpg", "Later page", "A later page of the score.")],
      score_total=9, paper="A4", video=""),
 dict(slug="zapping", no="07", title="Zapping", year="2022–23", kind="Wind ensemble",
      instr="Wind ensemble: piccolo, two flutes, oboe, two clarinets, bassoon, four saxophones, two trumpets, two horns, two trombones, euphonium, tuba and three percussionists", dur="", dur_short="Wind ens.",
      list_line="A theme flips through the great film and TV soundtracks, like a remote control.",
      context="Written for a call for scores of the TU Dublin Wind Ensemble. Doctoral portfolio (3.2 Media and applied works).",
      premiere="TU Dublin Wind Ensemble, conducted by David Brophy. Concert Hall, TU Dublin, 9 May 2023", performers="TU Dublin Wind Ensemble · David Brophy, conductor",
      p1="Zapping is a playful soundtrack puzzle: an original theme travels through some of the most famous film and television music, as if someone kept changing channel. It is a joke about the requests of directors and producers, who so often ask for a cue “like that other film”.",
      p2="From the opening credits of a 1990s family film to a 1970s police series, a car chase, spy and adventure films, westerns and space operas, up to a classic hero finale: the theme tries to make its way through every change of mind of the producer.",
      form="A ’90s opening credits · B ’70s crime series · C ’80s chase · D Spy films · E Adventure · F Western · G Space and magic · H Hero finale",
      hero="img/zp-hero.jpg", hero_alt="The cover of the score, designed like an old video cassette",
      pages=[("img/zp-p332.jpg", "Programme note", "The eight sections and the idea of the piece."),
             ("img/zp-p333.jpg", "Notes", "Notes for the conductor and the players."),
             ("img/zp-p334.jpg", "Opening", "The first page of music."),
             ("img/zp-p338.jpg", "Funk", "The 1970s crime-series section."),
             ("img/zp-p342.jpg", "Later page", "A later page of the full score.")],
      score_total=21, paper="A4", video="1ZzKHmb2ltPmdkbSVQDy6xNdATqX3LpJX",
      video_label="Video score", video_title="Video score (MIDI mock-up)", video_kind="Video score"),
 dict(slug="a-portrait-of-the-artist-as-a-young-man", no="08", title="A Portrait of the Artist as a Young Man", year="2023", kind="Music and 3D sound for the stage",
      instr="Voices, piano, strings, organ, harp, bells and electronic sound design, spatialised on eight loudspeakers", dur="c. 2h 30′ (the play)", dur_short="Theatre",
      list_line="Music and immersive sound for Joyce on stage, with the audience inside the scene.",
      context="TU Dublin Drama, adaptation by Arthur Riordan, directed by Prof. Peter McDermott. Black Box Theatre, TU Dublin. Doctoral portfolio (3.2 Media and applied works).",
      premiere="TU Dublin Conservatoire, final-year B.A. Drama (Performance); Black Box Theatre, TU Dublin, 14–16 December 2023", performers="TU Dublin Drama · director Peter McDermott",
      p1="Music and the complete sound of a two-and-a-half-hour staging of Joyce’s novel: original songs and arrangements, from Brigid’s Song to Thomas Moore’s melodies, and a sound design that moves from rain, bells and crowds to the universe, and to waves that turn from sea into fire.",
      p2="Eight loudspeakers around the Black Box Theatre put the audience inside the scene rather than in front of it. Every cue was built in layers that could be reorchestrated and moved around the room during rehearsals.",
      form="",
      hero="img/pt-hero.jpg", hero_alt="The opening of Brigid’s Song: tenor, voices, organ and tubular bells",
      pages=[("img/pt-p309.jpg", "Brigid’s Song", "Brigid’s Song, words by James Joyce: tenor and music box."),
             ("img/pt-p311.jpg", "Brigid’s Song, choir", "Brigid’s Song for tenor, voices, organ and tubular bells."),
             ("img/pt-p315.jpg", "Emma motif", "Emma’s motif, for piano."),
             ("img/pt-p317.jpg", "Love Is Teasing", "Love Is Teasing, after Thomas Moore, arranged for the play."),
             ("img/pt-p323.jpg", "Oft in the Stilly Night", "Oft in the Stilly Night, after Thomas Moore.")],
      score_total=20, paper="A4", video="1MHJOJjZL0fiZuWShwKjQCD0EyqDm64Pa",
      video_label="Recording", video_title="Pre-show soundtrack, extract", video_kind="Audio",
      extra_links=[("Cue list (PDF)", "https://drive.google.com/file/d/1vPr2zct9U308DhNzdUdldUfNLV6vx6EJ/view")]),
]

# Newest first, by the last year in the range (2022–23 counts as 2023); numbers follow the order.
def _yr(w):
    ys = [int(x) for x in __import__("re").findall(r"\d{4}", w["year"])] or [0]
    return (max(ys), min(ys))
WORKS.sort(key=_yr, reverse=True)
for _i, _w in enumerate(WORKS, 1): _w["no"] = f"{_i:02d}"
# Earlier works (from the CV): listed on the Music page without scores
MORE = [("Shell Shock", "Percussion ensemble and magnetic tape, for the centenary of the First World War, City of Florence", "2018"),
        ("Sebastiano all’Opera", "Orchestration, commissioned by Teatro dell’Opera di Firenze", "2016"),
        ("Chains", "Ensemble, in memory of Claudio José Boncompagni", "2016"),
        ("Io ve ne priego", "Soprano and ensemble, on the Seikilos Epitaph and Poliziano", "2015"),
        ("Tomorrow, and Tomorrow, and Tomorrow", "Baritone and ensemble, after Macbeth", "2015"),
        ("Polifoneco", "Spatial chamber work for two trumpets, trombone and organ", "2014"),
        ("Après Avant", "Tenor, alto and ensemble", "2013"),
        ("Crystal Oxidation", "Compositional study", "")]

# ---------------------------------------------------------------- shell
def head(title, desc, fname="index.html", extra=""):
    url = SITE + ("" if fname == "index.html" else fname)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="claude:search" content="{E(desc)}">
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Ian Cecil Scott">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{SHARE}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Ian Cecil Scott, composer and researcher in spatial audio, Belfast">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="icon" href="favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="theme-color" content="#F1EDE6" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#151311" media="(prefers-color-scheme: dark)">
<script>try{{var t=localStorage.getItem("theme");if(t==="light"||t==="dark")document.documentElement.dataset.theme=t}}catch(e){{}}</script>
{extra}{FONTS}
<link rel="stylesheet" href="assets/base.css?v={VER}">
'''

# ---------------------------------------------------------------- structured data (schema.org, JSON-LD)
# Tells search engines and assistive tools what each page is about and which real organisations are involved,
# so that "TU Dublin" on this site is the same TU Dublin everywhere else. Invisible on the page.
# Location: Belfast only, never an address or phone number.
ME = SITE + "#ian"
ORGS = {  # official site and, where verified, the Wikipedia/ROR entry that identifies the organisation without ambiguity
    "tud": {"@type": "CollegeOrUniversity", "name": "Technological University Dublin", "alternateName": "TU Dublin",
            "url": "https://www.tudublin.ie", "sameAs": ["https://en.wikipedia.org/wiki/Technological_University_Dublin"]},
    "cherubini": {"@type": "CollegeOrUniversity", "name": "Conservatorio Luigi Cherubini", "alternateName": "Florence Conservatory",
                  "url": "https://www.consfi.it", "sameAs": ["https://en.wikipedia.org/wiki/Florence_Conservatory", "https://ror.org/02zkr7r20"]},
    "irc": {"@type": "Organization", "name": "Irish Research Council", "url": "https://research.ie",
            "sameAs": ["https://en.wikipedia.org/wiki/Irish_Research_Council"]},
    "tcd": {"@type": "CollegeOrUniversity", "name": "Trinity College Dublin", "url": "https://www.tcd.ie",
            "sameAs": ["https://en.wikipedia.org/wiki/Trinity_College_Dublin"]},
    "passignano": {"@type": "Organization", "name": "Associazione Passignano"},
    "flipper": {"@type": "Organization", "name": "Flipper Music", "alternateName": "Flipper Music International", "url": "https://www.flippermusic.it"},
    "skyarte": {"@type": "Organization", "name": "Sky Arte", "parentOrganization": {"@type": "Organization", "name": "Sky Italia"}},
    "sky": {"@type": "Organization", "name": "Sky"},
}

def org(key_or_name):
    """A known organisation by key, or a plain Organization for any other name (Trinity units get their parent)."""
    if key_or_name in ORGS:
        return dict(ORGS[key_or_name])
    o = {"@type": "Organization", "name": key_or_name}
    if "Trinity College" in key_or_name and key_or_name != "Trinity College Dublin":
        o["parentOrganization"] = dict(ORGS["tcd"])
    return o

PERSON = {
    "@type": "Person", "@id": ME, "name": "Ian Cecil Scott", "alternateName": "Ian C. Scott",
    "url": SITE, "image": SITE + "img/portrait.jpg",
    "jobTitle": "Composer, orchestrator and researcher in spatial and immersive audio",
    "description": "Composer, orchestrator and researcher in spatial and immersive audio, based in Belfast. PhD in Music Composition, Technological University Dublin.",
    "homeLocation": {"@type": "Place", "name": "Belfast"},
    "alumniOf": [org("tud"), org("cherubini")],
    "hasCredential": [
        {"@type": "EducationalOccupationalCredential", "credentialCategory": "degree", "name": "PhD in Music Composition", "recognizedBy": org("tud")},
        {"@type": "EducationalOccupationalCredential", "credentialCategory": "degree", "name": "Master’s degree in composition", "recognizedBy": org("cherubini")},
        {"@type": "EducationalOccupationalCredential", "credentialCategory": "degree", "name": "Bachelor’s degree in composition", "recognizedBy": org("cherubini")},
    ],
    "knowsAbout": ["Music composition", "Orchestration", "Spatial audio", "Immersive audio", "Ambisonics", "3D orchestration",
                   "Electroacoustic music", "Film music", "Sound design", "Science communication"],
    "knowsLanguage": ["en", "it"],
    "identifier": {"@type": "PropertyValue", "propertyID": "ORCID", "value": "0000-0003-2292-9382"},
    "email": EMAIL,
    "sameAs": ["https://orcid.org/0000-0003-2292-9382", "https://www.linkedin.com/in/ian-cecil-scott-2663424b", "https://www.instagram.com/ianc.scott"],
}
ME_REF = {"@type": "Person", "@id": ME, "name": "Ian Cecil Scott", "url": SITE}

def ld(*nodes):
    """One <script type="application/ld+json"> block holding the given nodes."""
    data = {"@context": "https://schema.org", "@graph": [n for n in nodes if n]}
    txt = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return f'<script type="application/ld+json">{txt}</script>\n'

WEBSITE = {"@type": "WebSite", "@id": SITE + "#site", "name": "Ian Cecil Scott", "url": SITE, "inLanguage": "en", "publisher": {"@id": ME}}
PERSON_LD = ld(WEBSITE, PERSON)

def year_of(s):
    m = re.search(r"(19|20)\d\d", s or "")
    return m.group(0) if m else None

MBTN = '<button class="mbtn" id="mbtn" aria-label="Open menu" aria-expanded="false" aria-controls="nav"><svg class="ar" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>'

def header(active, target="content"):
    mbtn = MBTN
    items = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if k == active else ""}>{t}</a></li>' for k, t, h in NAV)
    return f'''<a class="skip" href="#{target}">Skip to content</a>
<header class="hd">
 <div class="c">
  <div class="brand"><a href="index.html">Ian Cecil Scott</a><span class="mono"><span class="dot" aria-hidden="true"></span>PhD · Composer &amp; Researcher</span></div>
  <nav class="navw" aria-label="Main"><ul class="nav" id="nav">{items}</ul></nav>
  <div class="hact"><button class="tbtn" id="tbtn" type="button" aria-label="Switch to dark mode"><svg class="ar i-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M19.5 14.5A7.5 7.5 0 0 1 9.5 4.5a7.5 7.5 0 1 0 10 10z"/></svg><svg class="ar i-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2.5M12 19v2.5M2.5 12H5M19 12h2.5M5.3 5.3l1.8 1.8M16.9 16.9l1.8 1.8M5.3 18.7l1.8-1.8M16.9 7.1l1.8-1.8"/></svg></button>{mbtn}</div>
 </div>
</header>
'''

FOOTER = f'''<footer class="sf" id="contact">
 <div class="c"><div class="cell fg">
  <div><b>Ian Cecil Scott</b><p>PhD, composer and researcher in spatial and immersive audio, and photographer. Archive of scores, lab instruments and photographs.</p></div>
  <nav aria-label="Directory"><span class="mono">Directory</span><ul class="two"><li><a href="index.html">Home</a></li><li><a href="about.html">About</a></li><li><a href="music.html">Scores</a></li><li><a href="media.html">Media</a></li><li><a href="research.html">Research</a></li><li><a href="podcast.html">Podcast</a></li><li><a href="lab.html">Open Lab</a></li><li><a href="photo.html">Photo</a></li></ul></nav>
  <div><span class="mono">Connect</span><ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{FORM}" target="_blank" rel="noopener">Contact form</a></li><li><a href="https://orcid.org/0000-0003-2292-9382" target="_blank" rel="noopener me">ORCID</a></li><li><a href="https://www.linkedin.com/in/ian-cecil-scott-2663424b" target="_blank" rel="noopener">LinkedIn</a></li><li><a href="https://www.instagram.com/ianc.scott" target="_blank" rel="noopener">Instagram @ianc.scott</a></li></ul></div>
 </div></div>
 <div class="fb"><div class="c"><span class="mono">© Ian Cecil Scott 2026</span><span class="mono">Swiss Galleria</span></div></div>
</footer>
<script src="assets/site.js?v={VER}"></script>
</body>
</html>
'''

PAGES = []  # filled as pages are written, for the sitemap

def page(fname, active, title, desc, style, body, extra=""):
    PAGES.append(fname)
    if fname in LD_PAGES:
        extra += LD_PAGES[fname]()
    work = next((w for w in WORKS if w["slug"] + ".html" == fname), None)
    if work:
        extra += ld_work(work)
    # the "Skip to content" link jumps to the page's <main>, whatever its id
    m = re.search(r'<main id="([^"]+)"', body)
    if m:
        target = m.group(1)
    else:
        target = "content"
        body = body.replace("<main", '<main id="content"', 1)
    body = body.replace("<main", '<main tabindex="-1"', 1)
    (ROOT / fname).write_text(head(title, desc, fname, extra) + (f"<style>\n{style}\n</style>\n" if style else "") + "</head>\n<body>\n" + header(active, target) + body + FOOTER)

# ---------------------------------------------------------------- home (from the Stitch "Home" screen)
def build_home():
    src = (ROOT / "home.part.html").read_text()
    style = "\n".join(re.findall(r"<style>(.*?)</style>", src, re.S))
    body = re.sub(r"<style>.*?</style>", "", src, flags=re.S)
    style += LATEST_CSS + SPATIAL_CSS + HOME_ROOM_CSS
    tpl, ui = home_room_html()
    spx_data_ver = _h.sha1((ROOT / "spatial.json").read_bytes()).hexdigest()[:8]
    body = (body.replace("<!--ROOM-TPL-->", tpl).replace("<!--ROOM-UI-->", ui)
                .replace("{SPX_VER}", SPX_VER).replace("{SPX_DATA_VER}", spx_data_ver))
    body = body.replace("<!--LATEST-->", re.sub(r"<style>.*?</style>", "", latest_html(), flags=re.S))
    page("index.html", "home", "Ian Cecil Scott, composer and researcher",
         "Ian Cecil Scott, composer and researcher in spatial and immersive audio, Belfast. PhD, TU Dublin: concert works, music for film and advertising, research, podcast.",
         style, body, PERSON_LD)

# ---------------------------------------------------------------- music & research (from the Stitch "Music & Research" screen)
MUSIC_CSS = """
.alb .g{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);border-top:1px solid var(--line)}
.alb .cv{padding:32px;border-right:1px solid var(--line);background:var(--lowest)}
.alb .cv img{display:block;width:100%;aspect-ratio:1;object-fit:cover;filter:grayscale(1);transition:filter .3s}
.alb .cv:hover img{filter:none}
.alb .tx{padding:32px;display:flex;flex-direction:column;gap:20px}
.alb .t{display:flex;gap:16px;align-items:baseline}
.alb .tx>p{margin:0;max-width:62ch;color:var(--ink2);font-size:16px;line-height:25px}
.alb .meta{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin:0;padding:16px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.alb .meta dd{margin:4px 0 0;font-size:14px;line-height:20px}
.alb .acts{display:flex;flex-wrap:wrap;gap:12px}
.alb .trk summary{cursor:pointer;padding:8px 0;border-bottom:1px solid var(--line);list-style:none}
.alb .trk summary::before{content:"+ "}.alb .trk[open] summary::before{content:"− "}
.alb .trk ol{list-style:none;margin:12px 0 0;padding:0;columns:2;column-gap:32px;font-size:14px;line-height:28px}
.alb .trk li .mono{display:inline-block;width:2.6em;color:var(--ink2)}
@media(max-width:900px){.alb .g{grid-template-columns:1fr}.alb .cv{border-right:0;border-bottom:1px solid var(--line);padding:24px 20px}.alb .cv img{max-width:420px;margin:0 auto}.alb .tx{padding:24px 20px}.alb .meta{grid-template-columns:1fr}.alb .trk ol{columns:1}}
.mast{display:grid;grid-template-columns:repeat(12,minmax(0,1fr))}
.mast .l{grid-column:span 8;padding:32px;border-right:1px solid var(--line);display:flex;flex-direction:column;gap:16px}
.mast h1{font:700 64px/66px var(--disp);letter-spacing:-2px;margin:8px 0 0}
.mast .l p{font-size:17px;line-height:26px;color:var(--ink2);max-width:62ch;margin:0}
.mast .r{grid-column:span 4;padding:32px;background:var(--lowest);display:flex;flex-direction:column;justify-content:space-between;gap:24px}
.mast .r>div:first-child{display:flex;flex-direction:column;gap:4px}
.mast .r b{font:600 20px/26px var(--disp)}
.jmp{display:flex;flex-direction:column;margin-top:8px}
.jmp a{display:flex;justify-content:space-between;gap:12px;padding:7px 0;border-bottom:1px solid var(--line);font:500 15px/20px var(--disp);color:inherit;text-decoration:none}
.jmp a:hover{color:var(--red)}
.jmp a .mono{color:var(--ink2)}
.stats{display:grid;grid-template-columns:1fr 1fr;gap:16px;border-top:1px solid var(--line);padding-top:16px}
.stats div{display:flex;flex-direction:column;gap:4px}.stats div+div{border-left:1px solid var(--line);padding-left:16px}
.stats span:last-child{font:500 13px/18px var(--body)}
.rep{background:var(--low);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.rep .g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr))}
.rep .l{grid-column:span 5;padding:32px;border-right:1px solid var(--line);background:var(--bg);display:flex;flex-direction:column;justify-content:space-between;gap:24px}
.rep .l>div{display:flex;flex-direction:column;gap:16px}
.rep .l p{color:var(--ink2);margin:0}
.rep .frame{border:1px solid var(--line);background:var(--lowest);padding:8px}
.rep .frame img{width:100%;height:256px;object-fit:cover;filter:grayscale(1)}
.rep .r{grid-column:span 7;background:var(--lowest)}
.wl{list-style:none;margin:0;padding:0}
.wl li+li{border-top:1px solid var(--line)}
.wl a,.wl .x{display:flex;align-items:center;justify-content:space-between;gap:24px;padding:32px}
.wl .n{display:flex;align-items:center;gap:24px}
.wl h3{font:600 20px/26px var(--disp);letter-spacing:-.25px;margin:0 0 4px}
.wl p{margin:0;color:var(--ink2)}
.wl .m{display:flex;align-items:center;gap:16px;flex:none}
.wl .ib{padding:8px;border:1px solid var(--line);display:inline-flex;transition:color .12s,border-color .12s}
.wl a:hover .ib{border-color:var(--prim);color:var(--red)}
.wl a:hover h3{color:var(--red)}
.wl .x{opacity:.72}
.ehd{margin:0;padding:14px 32px;border-top:1px solid var(--line);color:var(--ink2)}
.wl.early .x{padding:16px 32px}.wl.early h3{font-size:17px;line-height:22px}
@media(max-width:760px){.ehd{padding:12px 20px}.wl.early .x{padding:14px 20px}}
.wlx{display:grid;grid-template-rows:1fr;transition:grid-template-rows .6s cubic-bezier(.2,0,0,1)}
.wlx>div{overflow:hidden;min-height:0}
.wlx>div>.wl{border-top:1px solid var(--line)}
.js .wlx:not(.open){grid-template-rows:0fr}
.wlbtn{display:none}
.js .wlbtn{all:unset;box-sizing:border-box;width:100%;cursor:pointer;display:grid;grid-template-columns:minmax(0,1fr) auto 40px;align-items:center;gap:16px;padding:22px 32px;border-top:1px solid var(--line);background:var(--prim);color:var(--onprim);transition:background .2s}
.js .wlbtn:hover{background:var(--accent);color:var(--onaccent)}
.js .wlbtn:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.wlbtn .t{font:600 14px/18px var(--body);letter-spacing:1.6px;text-transform:uppercase}
.wlbtn .mono{color:inherit;opacity:.75}
.wlbtn .ic{width:40px;height:40px;border:1px solid currentColor;position:relative}
.wlbtn .ic::before,.wlbtn .ic::after{content:"";position:absolute;left:50%;top:50%;width:14px;height:1.5px;margin:-.75px 0 0 -7px;background:currentColor;transition:transform .3s cubic-bezier(.2,0,0,1)}
.wlbtn .ic::after{transform:rotate(90deg)}
.wlbtn[aria-expanded=true] .ic::after{transform:rotate(0)}
@media(max-width:760px){.js .wlbtn{padding:18px 20px}}

.wl .tag{font:400 12px/16px var(--mono);letter-spacing:.6px;text-transform:uppercase;padding:4px 8px;border:1px solid var(--line)}
.res .g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr))}
.res .l{grid-column:span 7;padding:32px;border-right:1px solid var(--line);display:flex;flex-direction:column;justify-content:space-between;gap:32px}
.res .t{display:flex;align-items:center;gap:24px;margin-bottom:16px}
.res .t>div{display:flex;flex-direction:column;gap:4px}
.blocks{border-top:1px solid var(--line)}
.blocks div{padding:24px 0;display:flex;flex-direction:column;gap:4px}.blocks div+div{border-top:1px solid var(--line)}
.blocks h3{font:600 20px/26px var(--disp);margin:0}.blocks p{margin:0;color:var(--ink2);max-width:62ch}
.res .r{grid-column:span 5;padding:32px;background:var(--lowest);display:flex;flex-direction:column;justify-content:space-between;gap:16px}
.res .plate{height:380px;position:relative;background:var(--lowest)}
.res .plate img{height:100%}
.res canvas{position:absolute;inset:0;width:100%;height:100%}
@media(max-width:1000px){.mast .l,.mast .r,.rep .l,.rep .r,.res .l,.res .r{grid-column:span 12;border-right:0}.mast .r,.rep .r,.res .r{border-top:1px solid var(--line)}}
@media(max-width:760px){.mast .l,.mast .r,.rep .l,.res .l,.res .r{padding:24px 20px}.mast h1{font-size:32px;line-height:36px;letter-spacing:-1px}.wl a,.wl .x{padding:20px;align-items:flex-start}.wl .n{gap:16px;align-items:flex-start}.res .plate{height:280px}}
.wl li.pv{display:flex;align-items:center;position:relative}
.wl li.pv>a{flex:1;min-width:0;padding-left:20px}
.pp{all:unset;box-sizing:border-box;flex:none;margin-left:32px;width:48px;height:48px;display:inline-flex;align-items:center;justify-content:center;border:1px solid var(--outline);color:var(--ink);cursor:pointer;transition:background .12s,color .12s,border-color .12s}
.pp svg{width:14px;height:14px;fill:currentColor}.pp .i2{display:none}
.pp:hover{border-color:var(--prim)}.pp:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.pv.on .pp{background:var(--accent);border-color:var(--accent);color:var(--onaccent)}.pv.on .pp .i1{display:none}.pv.on .pp .i2{display:block}
.pv.on h3{color:var(--red)}
.pv .pb{position:absolute;left:0;bottom:-1px;height:2px;width:100%;background:var(--accent);transform:scaleX(0);transform-origin:left;pointer-events:none}
@media(max-width:760px){.wl li.pv{display:block}.wl li.pv>a{padding:20px 20px 80px}.pp{position:absolute;left:20px;bottom:20px;margin:0;width:44px;height:44px;z-index:1}}
"""

# One shared player for the listen buttons in the works list: a second click pauses, another button switches excerpt
MUSIC_JS = """
<script>(function(){var au=null,cur=null,raf=0;
function stop(){if(!cur)return;cur.classList.remove('on');cur.querySelector('.pb').style.transform='scaleX(0)';cur.querySelector('.pp').setAttribute('aria-pressed','false');cur=null;cancelAnimationFrame(raf)}
function tick(){if(cur&&au&&au.duration){cur.querySelector('.pb').style.transform='scaleX('+(au.currentTime/au.duration)+')'}raf=requestAnimationFrame(tick)}
document.querySelectorAll('.wl li.pv').forEach(function(li){var b=li.querySelector('.pp');var bar=document.createElement('span');bar.className='pb';li.appendChild(bar);
 b.addEventListener('click',function(){
  if(cur===li){if(au.paused){au.play();li.classList.add('on');b.setAttribute('aria-pressed','true')}else{au.pause();li.classList.remove('on');b.setAttribute('aria-pressed','false')}return}
  if(au){au.pause()}stop();
  au=new Audio(b.dataset.src);au.preload='auto';var t=parseFloat(b.dataset.t)||0;
  au.addEventListener('loadedmetadata',function(){if(t)au.currentTime=t},{once:true});
  au.addEventListener('ended',stop);
  cur=li;li.classList.add('on');b.setAttribute('aria-pressed','true');au.play().catch(stop);raf=requestAnimationFrame(tick)})})})();</script>
"""

ALBUM = dict(  # Ian's own album, production music for Flipper Music (Deneb Records)
    title="SteamPunk", genre="Fantasy rock", year="2014", date="26 February 2014", label="Deneb Records · Flipper Music International",
    cat="DNB 791", length="20 tracks · 1 h 5′", cover="img/steampunk-cover.jpg",
    tracks=["Wall of Ice", "Ancient World", "In the Cage", "Root of All Evil", "Dead King", "Disloyalty", "Witchcraft",
            "Witchcraft (Gramophone Version)", "Witchcraft (Toy Version)", "Arcadia", "Smoke & Mirrors", "Face the Darkness",
            "Creatures of the Night", "Rubber Game", "Mutiny", "Crusaders", "Razor Sharp", "Mortal Engines", "Steam Rocket", "End of Eternity"],
    spotify="https://open.spotify.com/album/28tZ2JYkzDF9w5XLHcvX7w",
    apple="https://music.apple.com/us/album/steampunk/838748387",
    youtube="kH9T8km45jY",
)


def album_html():
    a = ALBUM
    tr = "".join(f'<li><span class="mono">{k:02d}</span>{E(t)}</li>' for k, t in enumerate(a["tracks"], 1))
    return f'''<section class="alb" id="album"><div class="c"><div class="cell g">
 <div class="cv"><img src="{a["cover"]}" alt="Cover of the album SteamPunk, Fantasy Rock: gears, an eye and hot-air balloons around a Victorian title frame" loading="lazy"></div>
 <div class="tx"><div class="t"><span class="idx">.03</span><div><span class="mono">Album · {E(a["genre"])}</span><h2 class="h2">{E(a["title"])}</h2></div></div>
  <p>A fantasy-rock album of twenty tracks, composed and produced by Ian Cecil Scott for the production-music catalogue of Flipper Music: machines, myths and steam, written to be placed under pictures.</p>
  <dl class="meta"><div><dt class="mono">Label</dt><dd>{E(a["label"])}</dd></div><div><dt class="mono">Released</dt><dd>{E(a["date"])} · {E(a["cat"])}</dd></div><div><dt class="mono">Length</dt><dd>{E(a["length"])}</dd></div></dl>
  <div class="acts"><a class="btn p" href="{a["spotify"]}" target="_blank" rel="noopener">Listen on Spotify {AR}</a><a class="btn" href="{a["apple"]}" target="_blank" rel="noopener">Apple Music {AR}</a><button class="btn" type="button" data-play="https://www.youtube-nocookie.com/embed/{a["youtube"]}?autoplay=1&amp;rel=0" data-title="SteamPunk, Ian Cecil Scott">Watch on YouTube</button></div>
  <details class="trk"><summary class="mono">Track list</summary><ol>{tr}</ol></details>
 </div>
</div></div></section>'''


def build_music():
    rows = []
    for w in WORKS:
        pv = w.get("preview")  # optional: path of a short mp3 excerpt, e.g. "audio/grey-light.mp3"
        btn = (f'<button class="pp" type="button" data-src="{E(pv)}" data-t="{w.get("preview_start", 0)}" aria-pressed="false" aria-label="Listen to an excerpt of {E(w["title"])}">'
               f'<svg class="i1" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 1.5l7.5 4.5L3 10.5z"/></svg><svg class="i2" viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 1.5h2.5v9H2.5zM7 1.5h2.5v9H7z"/></svg></button>') if pv else ""
        rows.append(f'<li{" class=\"pv\"" if pv else ""}>{btn}<a href="{w["slug"]}.html"><div class="n"><span class="mono">{w["no"]}</span><div><h3>{E(w["title"])}</h3><p>{E(w["instr"])}. {E(w["list_line"])}</p></div></div><div class="m"><span class="mono">{E(w["year"])}</span><span class="ib">{AR}</span></div></a></li>')
    early = [f'<li><div class="x"><div class="n"><div><h3>{E(t)}</h3><p>{E(d)}</p></div></div><div class="m"><span class="mono">{E(y) if y else "—"}</span></div></div></li>'
             for t, d, y in MORE]
    body = f'''<main id="music">
<section><div class="c"><div class="cell mast">
 <div class="l"><div class="row1"><span class="mono">Archive / scores</span><span class="plus" aria-hidden="true">+</span></div>
  <h1>Scores</h1>
  <p>A selection of concert and stage works, for orchestra, chamber and wind ensemble, voice and spatial electronics, each with score excerpts and a recording. Music for film, advertising and games is in <a href="media.html">Media</a>.</p></div>
 <div class="r"><div><span class="mono">On this page</span><nav class="jmp" aria-label="On this page"><a href="#music-works">Selected scores</a><a href="research.html">The research behind the works</a><a href="media.html">Film, advertising &amp; games</a></nav></div>
  <div class="stats"><div><span class="mono">Concert</span><span>Scores &amp; recordings</span></div><div><span class="mono">Stage</span><span>Theatre &amp; 3D sound</span></div></div></div>
</div></div></section>
<section class="rep" id="music-works"><div class="c"><div class="cell g">
 <div class="l"><div><span class="idx">.01</span><span class="mono">Selected repertoire</span><h2 class="h2">Compositions &amp; scores</h2><p>From orchestra to two bowed guitars: works on space, interference and beating, sustained clusters, extended techniques and the instrument itself as material. Each work opens its own page, with score excerpts, a recording and the research behind it. Earlier works, 2013–2018, are listed below without scores.</p></div>
  <div class="frame"><img src="img/int-hero.jpg" alt="Detail of the score of Interference" loading="lazy"></div></div>
 <div class="r"><ul class="wl">{"".join(rows)}</ul>
  <div class="wlx" id="more-works"><div><p class="ehd mono">Earlier works, 2013–2018 · without scores</p><ul class="wl early">{"".join(early)}</ul></div></div>
  <button class="wlbtn" type="button" aria-expanded="false" aria-controls="more-works" data-open="Hide earlier works"><span class="t">Earlier works</span><span class="mono">{len(MORE)} works, 2013–2018</span><span class="ic" aria-hidden="true"></span></button></div>
</div></div></section>
</main>
''' + MUSIC_JS
    page("music.html", "music", "Scores — Ian Cecil Scott",
         "Selected concert and stage works by Ian Cecil Scott, with score excerpts, recordings and the research behind each piece, plus a list of earlier works.",
         MUSIC_CSS, body)

# ---------------------------------------------------------------- work page (from the Stitch "Composition detail" screen)
WORK_CSS = """
.bk{max-width:1120px;margin:0 auto;padding:24px 48px 0;display:flex;justify-content:space-between;align-items:center;gap:16px}
.bk a{display:inline-flex;align-items:center;gap:4px;transition:color .12s}.bk a:hover{color:var(--ink)}
.sheet{max-width:1040px;margin:0 auto;padding:48px 48px 0;display:flex;flex-direction:column;align-items:center}
.mh{text-align:center;display:flex;flex-direction:column;gap:4px;padding-bottom:48px}
.mh b{font:600 13px/18px var(--body);letter-spacing:1.6px;text-transform:uppercase}
.sp{width:100%;display:grid;grid-template-columns:repeat(12,minmax(0,1fr))}
.sp .l{grid-column:span 6;padding-top:80px}
.hero{position:relative;overflow:hidden;background:#000;height:460px}
.hero img{width:100%;height:100%;object-fit:cover;filter:grayscale(1)}
/* the score image dissolves diagonally from the bottom-left corner into the page */
.hero:has(img){background:transparent}
.hero img{-webkit-mask-image:linear-gradient(to top right,transparent 0%,rgba(0,0,0,.15) 22%,rgba(0,0,0,.6) 45%,#000 72%);mask-image:linear-gradient(to top right,transparent 0%,rgba(0,0,0,.15) 22%,rgba(0,0,0,.6) 45%,#000 72%)}
.hero.hx{display:flex;flex-direction:column;justify-content:flex-start;gap:16px;padding:28px;color:#fff}
.hero.hx .mono{color:#bbb}
.hero.hx b{font:700 52px/54px var(--disp);letter-spacing:-1.8px;max-width:9ch;position:relative;z-index:1}
.vid .vt{position:absolute;left:20px;top:18px;right:20px;color:#fff;font:700 26px/30px var(--disp);letter-spacing:-.5px}
.vid.ph{display:grid;place-items:center;background:var(--lowest)}
.vid.nos{aspect-ratio:auto;min-height:220px}
.hero .gl{position:absolute;right:0;bottom:16px;font:700 200px/1 Georgia,"Times New Roman",serif;color:#fff;mix-blend-mode:difference;pointer-events:none;user-select:none}
.sp .r{grid-column:span 6;border-left:1px solid var(--line);padding:0 0 24px 32px;display:flex;flex-direction:column;gap:24px}
.sp h1{font:700 64px/66px var(--disp);letter-spacing:-2px;margin:4px 0 0;text-wrap:balance}
.sp .lab{font:500 12px/16px var(--body);letter-spacing:1.2px;text-transform:uppercase;color:var(--ink2)}
.sp .txt{display:flex;flex-direction:column;gap:16px;max-width:65ch}
.sp .txt p{margin:0}.sp .txt p+p{color:var(--ink2)}
.det{display:flex;flex-direction:column;gap:16px}
.det>b,.det dt{font:600 14px/20px var(--body);letter-spacing:.2px}
.det dl{display:flex;flex-direction:column;gap:16px;margin:0}
.det dl div{display:flex;flex-direction:column;gap:4px}
.det dd{margin:0;font-size:13px;line-height:20px;color:var(--ink2)}
.det dd a{text-decoration:underline;text-underline-offset:3px;transition:color .12s}.det dd a:hover{color:var(--red)}
.colo{padding:48px 0 24px;text-align:center}
.media{border-top:1px solid var(--line);background:var(--low)}
.media .g{max-width:1040px;margin:0 auto;padding:48px;display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:32px}
.media .l{grid-column:span 6;padding-right:24px;display:flex;flex-direction:column;justify-content:space-between;gap:24px}
.media .r{grid-column:span 6;border-left:1px solid var(--line);padding-left:32px;display:flex;flex-direction:column;justify-content:space-between;gap:24px}
.media .l>div:first-child,.media .r>div:first-child{display:flex;flex-direction:column;gap:16px}
.media h2{font:600 26px/32px var(--disp);letter-spacing:-.5px;margin:0}
.mh2{display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid var(--line);padding-bottom:8px}
.mh2 .mono:first-child{color:var(--ink)}
.folio{border:1px solid var(--line);background:var(--lowest);padding:16px;display:flex;flex-direction:column;gap:16px}
.ftabs{display:flex;gap:4px;flex-wrap:wrap}
.ftabs button{font:400 12px/16px var(--mono);letter-spacing:.6px;text-transform:uppercase;padding:4px 8px;border:1px solid var(--line);background:var(--bg);color:var(--ink);cursor:pointer;transition:background .12s,color .12s,border-color .12s}
.ftabs button:hover{border-color:var(--prim)}
.ftabs button[aria-pressed=true]{background:var(--prim);border-color:var(--prim);color:var(--onprim)}
.fview{border:1px solid var(--line);height:300px;overflow:hidden;background:#fff;cursor:zoom-in;position:relative;padding:0;display:block;width:100%}
.fview img{width:100%;height:100%;object-fit:cover;object-position:top}
.fview .zm{position:absolute;right:8px;bottom:8px;background:var(--lowest);border:1px solid var(--line);padding:2px 6px}
.vid{position:relative;border:1px solid var(--line);background:#000;aspect-ratio:16/10;overflow:hidden}
.vid img{width:100%;height:100%;object-fit:cover;opacity:.55;filter:grayscale(1)}
.vid iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.vid .pl{position:absolute;left:50%;top:44%;transform:translate(-50%,-50%);width:56px;height:56px;background:var(--lowest);color:var(--ink);border:1px solid var(--prim);display:grid;place-items:center;cursor:pointer;transition:background .12s,color .12s}
.vid .pl:hover{background:var(--prim);color:var(--onprim)}
.vid .pl svg{width:22px;height:22px;fill:currentColor}
.vid .bar{position:absolute;left:0;right:0;bottom:0;background:var(--lowest);border-top:1px solid var(--line);padding:8px 16px;display:flex;justify-content:space-between}
.vid .bar .mono:first-child{color:var(--ink)}
.foot2{display:flex;justify-content:space-between;align-items:center;gap:16px;border-top:1px solid var(--line);padding-top:16px;font-size:13px;color:var(--ink2)}
.zoom{position:fixed;inset:0;z-index:60;background:rgba(251,249,249,.97);display:none;flex-direction:column}
.zoom.on{display:flex}
.zoom .zb{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:12px 20px;border-bottom:1px solid var(--line);background:var(--bg)}
.zoom .zb div{display:flex;gap:8px}
.zoom .zb button{min-height:40px;padding:0 14px;border:1px solid var(--line);background:var(--bg);color:var(--ink);font:600 12px var(--body);letter-spacing:.8px;text-transform:uppercase;cursor:pointer}
.zoom .zs{flex:1;overflow:auto;display:flex;justify-content:center;align-items:flex-start;padding:20px}
.zoom img{max-width:100%;height:auto;background:#fff;border:1px solid var(--line);cursor:zoom-in}
.zoom.full img{max-width:none;width:min(1800px,220%);cursor:zoom-out}
@media(max-width:900px){.sp .l,.sp .r,.media .l,.media .r{grid-column:span 12}.sp .l{padding-top:0}.sp .r{border-left:0;padding:32px 0 24px}.media .r{border-left:0;padding-left:0;border-top:1px solid var(--line);padding-top:32px}.media .l{padding-right:0}}
@media(max-width:760px){.bk{padding:16px 20px 0}.sheet{padding:32px 20px 0}.mh{padding-bottom:24px}.hero{height:280px}.hero .gl{font-size:140px}.sp h1{font-size:32px;line-height:36px;letter-spacing:-1px}.media .g{padding:48px 20px}}
"""

def dd(v, fallback="To add"):
    return f'<dd>{v}</dd>' if v else f'<dd class="todo">{fallback}</dd>'

# ---------------------------------------------------------------- research on the work pages (summaries from the thesis)
# One entry per work: shown under the score and the video as section "03 / Research". Blocks are (heading, html).
WORK_RESEARCH = {
    "studio-n1": dict(
        title="The bowed guitar", section="3.3.2", pages="188–199",
        intro="Studio N.1 grew out of a technique developed during the doctorate: playing the acoustic guitar with a violin bow, the instrument held upright like a cello. Bowed, the guitar recalls the warmth of the cello, the nasal drone of bagpipes, the breath of an organ, the viola da gamba and the hurdy-gurdy. They are not imitations but spectral suggestions, born from the friction of bow and string and amplified by the body of the guitar.",
        blocks=[
            ("Holding the guitar",
             '<p>The guitar stands vertically, like a cello. Its base rests on the left foot and the left calf holds the body, so the instrument does not spin or tilt under the pressure of the bow, much as cellists held their instrument before the endpin arrived in the nineteenth century. The bow needs a generous amount of rosin to make the metal strings speak; the strings become slightly tacky, so plucked passages are best kept apart.</p>'
             '<div class="rf3"><figure><img src="img/research/sn-posture-a.jpg" alt="Ian Cecil Scott bowing an acoustic guitar held upright, in the studio" loading="lazy"><figcaption class="mono">a · Posture</figcaption></figure>'
             '<figure><img src="img/research/sn-posture-b.jpg" alt="The base of the guitar resting on the left foot" loading="lazy"><figcaption class="mono">b · The foot holds the guitar</figcaption></figure>'
             '<figure><img src="img/research/sn-posture-c.jpg" alt="The foot under the guitar, seen from the floor" loading="lazy"><figcaption class="mono">c · Foot position</figcaption></figure></div>'),
            ("Four bowing zones",
             '<p>Each zone meets the strings and the body differently, from rich and full to thin and noisy. In order of preference:</p>'
             '<div class="rz">'
             '<figure><img src="img/research/sn-zone-a.jpg" alt="The bow across the strings directly over the sound hole" loading="lazy"><figcaption><span class="sg"><img src="img/research/sn-sym-a.png" alt="Score sign for zone A"></span><b>A</b> Directly over the sound hole</figcaption></figure>'
             '<figure><img src="img/research/sn-zone-b.jpg" alt="The bow across the strings just below the sound hole" loading="lazy"><figcaption><span class="sg"><img src="img/research/sn-sym-b.png" alt="Score sign for zone B"></span><b>B</b> Just below the sound hole</figcaption></figure>'
             '<figure><img src="img/research/sn-zone-c.jpg" alt="The bow across the strings near the bridge" loading="lazy"><figcaption><span class="sg tx"><i>pont.</i></span><b>C</b> Near the bridge: harsher and brittle, good for contrast, hard to control on the curved body</figcaption></figure>'
             '<figure><img src="img/research/sn-zone-d.jpg" alt="The bow across the strings at the fourteenth fret, over the upper bout" loading="lazy"><figcaption><span class="sg"><img src="img/research/sn-sym-d.png" alt="Score sign for zone D"></span><b>D</b> At the 14th fret, across the upper bout</figcaption></figure>'
             '</div><p>The bow can take all six strings together, the lower trio (E A D), the upper trio (G B E), or a single pair, such as B and E or E and A.</p>'),
            ("Harmonics and the seagull",
             '<p>The bow excites the overtone series so easily that the lightest touch on a node makes a harmonic sound. Brushing the strings while moving along the fingerboard gives the “seagull” glissando, possible on all six strings and strongest near the bridge. To avoid unwanted harmonics in ordinary passages, keep at least twelve frets between the stopped note and the point where the bow plays.</p>'),
            ("Where it began",
             '<div class="rbg"><div><p>The technique comes from earlier experiments on violin and cello. Bowing the cello tailpiece, with rosin added to it, gave a deep, nasal, whale-like resonance at three resonant points, but proved too invasive for players to accept on their instruments. On the violin, the “1.5” bowing divides the bow hair on both sides of the bridge, blending a metallic tone with unstable harmonics: it is heard in <a href="interference.html">Interference</a>.</p>'
             '<p><a class="more" href="https://sites.google.com/view/iancecilscott/3-0-scores-sound-research/3-3-2-the-bow-as-instrument" target="_blank" rel="noopener">Video compendium of the bowing techniques ↗</a></p></div>'
             '<figure><img src="img/research/bow-15.jpg" alt="Close-up of the bow hair divided on both sides of a bridge, the 1.5 technique" loading="lazy"><figcaption class="mono">The 1.5 bowing</figcaption></figure></div>'),
        ]),
}

def _fig(src, alt, cap, cls=""):
    return f'<figure class="{cls}"><img src="img/research/{src}" alt="{E(alt)}" loading="lazy"><figcaption class="mono">{E(cap)}</figcaption></figure>'

def _drive(fid, label):
    return f'<a class="more" href="https://drive.google.com/file/d/{fid}/view" target="_blank" rel="noopener">{E(label)} ↗</a>'

REVERSO_SVG = '''<figure class="rsvg"><svg viewBox="0 0 640 170" role="img" aria-label="Two sound envelopes: a normal note starts with a sharp attack and decays slowly; the Reverso gesture starts from silence, grows, rises steeply and ends on an accent">
<g fill="none" stroke-width="2.5"><path d="M20 140 L34 30 C80 70 160 118 280 138" stroke="currentColor"/><path d="M360 138 C470 128 540 100 580 62 L600 30 L604 140" stroke="var(--accent)"/></g>
<g font-family="var(--mono)" font-size="12" fill="currentColor" letter-spacing=".6"><text x="20" y="162">NORMAL NOTE: ATTACK, THEN DECAY</text><text x="360" y="162">REVERSO: FROM NOTHING TO THE ACCENT</text>
<text x="40" y="26">attack</text><text x="150" y="96">decay</text><text x="372" y="122">crescendo from nothing</text><text x="500" y="56">steep</text><text x="590" y="22">&gt;</text></g>
<line x1="20" y1="140" x2="290" y2="140" stroke="var(--line)"/><line x1="360" y1="140" x2="620" y2="140" stroke="var(--line)"/></svg><figcaption class="mono">The envelope, turned round</figcaption></figure>'''

WORK_RESEARCH.update({
    "interference": dict(
        title="Noise from acoustic instruments", section="3.3.1.4–3.3.1.5 and 3.3.4", pages="182–188, 204–212",
        intro="Interference recreates the distortions of radio waves and electrical devices with four acoustic instruments only. The research behind it has three strands: a palette of multiphonics that can be combined, a score that teaches its own sounds, and a page laid out like the room.",
        blocks=[
            ("A palette of multiphonics",
             '<p>More than 138 samples were gathered: flute multiphonics from Wil Offermans, bass clarinet multiphonics catalogued by Heather Roche, the cello multiphonic technique codified by Ellen Fallowfield, and the composer’s own research on violin and cello. Layered and tested in the DAW, seven bass clarinet and five flute multiphonics proved compatible with the four open-string cello multiphonics: a palette of ninety-five combinations.</p>'
             '<p>Multiphonics change with every instrument and every player, so the score also gives alternative flute fingerings, ready to swap in if one does not speak.</p>'
             '<p>' + _drive("1wf4bOPgyzxJYFcoQjKSdS1Ymho-HcIky", "Listen to the multiphonic combinations") + '</p>'),
            ("The interactive score",
             '<div class="rbg"><div><p>The score is a clickable PDF. A bar, a note or a symbol opens a folder with a recording of the sound, a video tutorial and, where it exists, the paper that explains the technique: for example Fallowfield’s cello multiphonics, produced by lightly touching the string between two natural harmonics.</p>'
             '<p>It follows the logic of the online tutorials musicians already use, and makes a demanding score readable without a teacher at hand. Any PDF editor that creates links will do; the material can sit in a cloud folder or on a private, non-indexed web page.</p>'
             '<p>' + _drive("1eJrJuZtlZd80AVLmcDhITLSNTQ_nF2vF", "Open the interactive score (PDF)") + '</p></div>'
             '<figure><img src="img/int-p02.jpg" alt="The notes page of the score of Interference" loading="lazy"><figcaption class="mono">The notes page</figcaption></figure></div>'),
            ("The page as a map of the room",
             '<p>The score exists in two layouts: the traditional order, from the highest woodwind to the lowest string, and an order by where the players sit. In immersive orchestration the staves can follow the direction of the sound, from south-west to west, north, east and south-east, so the score becomes a map of the sound field. A conductor in the middle of a circle cannot see everyone: the workable position proved to be on the edge of a semicircle.</p>'
             '<div class="rf2">' + _fig("int-layout-ab.jpg", "A string score reordered by direction, and the same score drawn around the stage from south-west to south-east", "a · b  The score reordered by direction") + _fig("int-layout-c.jpg", "The reordered score placed in the plan of the Black Box Theatre, with loudspeakers and the cardinal points", "c  The score in the room") + '</div>'
             '<p>The performance was recorded with a portable second-order surround microphone array, built for the 3D projects, to keep the spatial image of the piece.</p>'),
            ("Singing into the flute",
             '<p>In section B the flautist sings a note while playing the same note, then bends the voice by a semitone: the beating between the two pitches sounds like an AM radio drifting between stations. In rehearsal the flautist sang an octave lower and the effect still worked, which opened a new question for the research on beat frequencies: how they behave at other intervals and with other instruments.</p>'
             '<p><a class="more" href="lab.html#beat-frequency">Beat Frequency Calculator, in the Open Lab {AR}</a></p>'.replace("{AR}", AR)),
            ("The metallic violin",
             '<p>At the close, the violin bows over the bridge with overpressure, the hair divided on both sides of it, for an electrical noise that stands for the charge and discharge of energy. The technique comes from the bowing experiments described on the page of <a href="studio-n1.html#research">Studio N.1</a>.</p>'),
        ]),
    "reverso": dict(
        title="Playing a sound backwards", section="3.3.5", pages="213–222",
        intro="Can music be played backwards, live, and still be music? Reverso turns the sound of a tape being rewound, familiar to anyone who grew up with cassettes and VHS, into a technique for violin, cello, flute and bass clarinet.",
        blocks=[
            ("Beyond the retrograde",
             '<p>Counterpoint already knows inversion, retrograde and retrograde inversion. The Reverso technique goes further: it reverses the order of the notes, inverts their dynamics and doubles the note values, so a passage sounds rewound rather than simply mirrored.</p>'),
            ("From the audio to the score",
             '<p>Chord patterns were rendered, reversed in Cubase and transcribed into Sibelius, then reversed again to compare. The first transcription sounded like an ordinary retrograde. Two things were missing: a reversed decrescendo is far steeper than a written crescendo, and a reversed sound has no release, because before an attack there is only silence.</p>'
             '<p>Mapping the whole envelope solved it. A long crescendo from nothing mirrors the decay, a steep crescendo on a dotted note pulls the sound back, and the attack arrives last, on an accented semiquaver.</p>' + REVERSO_SVG),
            ("Writing it down",
             '<div class="rbg"><div><p>Mirrored beams were tried first and dropped: they looked awkward and got in the way of sight-reading. The final notation is conventional except for one gesture: the steep crescendo on the dotted note is slurred to an accented final semiquaver. Accents rarely end a slur, and that is the point: the player makes one continuous swipe that lands on the accent.</p></div>'
             + _fig("rev-notation.png", "Notation of the Reverso technique: a crescendo from nothing slurred to an accented semiquaver", "The Reverso gesture", "wht") + '</div>'),
            ("With the players",
             '<p>Tested with the Concorde Ensemble in the annual workshop at TU Dublin. In the studio, swapping the original and the rewound version made it genuinely hard to tell which was which.</p>'),
        ]),
    "all-day-i-hear-the-noise-of-waters": dict(
        title="The sea as a stochastic generator", section="3.4.3", pages="234–241",
        intro="Iannis Xenakis used probability, from Poisson and Gaussian distributions to Markov chains and Brownian motion, to recreate natural processes in sound. This song looks at nature directly: real waves, filmed and recorded at Killiney Beach in Co. Dublin, become the writing of the piano.",
        blocks=[
            ("Four phases of a wave",
             '<p>The arpeggios follow the life of a wave, read as energy: the swell gathers it, the break releases it, the foam spreading on the sand dissipates it, and the withdrawing water takes it back. In the piano a cluster builds up, disperses from low to high like foam, holds, and is drawn back into the sea.</p>'
             '<div class="rf2">' + _fig("ad-phases.jpg", "Score excerpts marked wave swell, breaking wave, foam on the sand and withdrawing wave", "Swell, break, foam, withdrawal", "wht") + _fig("ad-sea.jpg", "A wave breaking on the shore above the piano arpeggio that represents it", "From the footage to the arpeggio") + '</div>'
             '<p>' + _drive("1JclSZgE9WTm0IxyvlFecKO2OlWfoFgZV", "Watch the study video") + '</p>'),
            ("Notes shaped like water",
             '<p>Yo Tomita’s research on Bach’s manuscripts shows that the shape and the beaming of the notes can guide interpretation. Here the phrasing slurs are drawn as waves over feathered beams, showing where each wave starts, ends, overlaps and clashes. With an isorhythmic pattern, the result is precisely notated and still sounds suspended in time: clear for the performers, fluid for the listener.</p>'
             + _fig("ad-talea.png", "The rhythmic cell of the song", "The talea, the rhythmic cell", "wht")),
            ("A drop in the water",
             '<p>The voice uses the same rhythmic cell. Its pitches come from a twelve-tone series that ripples outward in semitones from a central C, like a drop falling into water. As the storm in the poem grows, the series breaks into sections, and “to and fro” becomes a heavy breath.</p>'
             + _fig("ad-ripple.png", "The pitches of the vocal line drawn as circles spreading from a central C", "The vocal line as a ripple", "wht")),
            ("Letting the noise build",
             '<p>The pedal was the one thing worked out in rehearsal: it is held so the “noise” builds through the whole song, a veil of sound under the clashing waves, until the coda releases all the accumulated energy. Nothing is created and nothing is destroyed: everything is transformed.</p>'
             '<ul class="refs"><li>Tomita, Y. (2016). Deciphering the performance hints hidden in J. S. Bach’s quaver beams. <i>Early Music</i> 44(1), 89–104.</li><li>Joyce, J. (1907). <i>Chamber Music</i>. London: Elkin Mathews.</li></ul>'),
        ]),
    "grey-light": dict(
        title="Masses of sound from a storm", section="3.4.4", pages="242–258",
        intro="Grey Light began with a storm approaching Maynooth, Co. Kildare, filmed as a time-lapse. The alternation of light and dark in the moving clouds became masses of sound for a large wind ensemble, with composition and orchestration written together rather than one after the other.",
        blocks=[
            ("The storm as a generator",
             '<div class="rbg"><div><p>Like the waves of <a href="all-day-i-hear-the-noise-of-waters.html#research">All Day I Hear the Noise of Waters</a>, the storm works as a stochastic generator: its returning weather patterns shape the form, and certain chords come back as the clouds do.</p>'
             '<p>Research on perception adds a second image: hearing and sight begin before birth, with responses to tones from 100 to 3000 Hz and, later, to light. Emergence is imagined here not as a calm process but as a storm of shifting grey light.</p></div>'
             + _fig("gl-storm.jpg", "Dark storm clouds over trees, from the time-lapse footage", "The storm footage") + '</div>'),
            ("Why fourths",
             '<p>A fifth (3:2) is stable: the third partial of the lower note meets the second partial of the upper one. Turn it into a fourth (4:3) and the meeting point moves up a partial, from the fourth of the lower note to the third of the upper. One partial of difference makes the fourth more fragile, at once consonant and dissonant, and that ambiguity is what Grey Light builds on: stacks of fourths, from the parallel fourths of medieval organum to modern quartal harmony.</p>'),
            ("The cycle of fourths",
             '<p>The timpani open with a stack of fourths, F–B♭–E♭, before a glissando to their lowest note. The ensemble then divides into two quartal stacks, G♯–C♯–F♯ below and D–G–C–F above, which grow until they join. The only note missing from the full cycle of fourths is E♭, and it was already there, at the top of the opening arpeggio.</p>'
             + _fig("gl-theme.png", "The main theme in the timpani part", "The main theme, timpani", "wht")),
            ("Six states of the storm",
             '<p>Explosive and blinding; softly fragile; mysteriously dangerous; suspended; furiously; exhausted. Along the way the fourths are fragmented across the ensemble like strands of light, weighed down by low clusters, enriched with seconds, and held in free tremolos whose small mismatches add an irregular shimmer, until a last cluster fades on a repeated D in the timpani.</p>'),
            ("The choir",
             '<p>For a second performance a choir was added. It reinforces the existing lines rather than adding new ones, mostly in fourths, and sings a verse of Psalm 42 in the Vulgate, “Júdica me, Deus”: the psalm that Buck Mulligan intones at the opening of Joyce’s <i>Ulysses</i>. The arrangement may become part of the opening of a long-term opera on <i>Ulysses</i>.</p>'),
        ]),
})



def _rsr(r, sid, label):
    blocks = "".join(f'<div class="blk"><h3><span class="mono">{k:02d}</span>{E(h)}</h3>{html}</div>' for k, (h, html) in enumerate(r["blocks"], 1))
    return f'''<section class="rsr" id="{sid}"><div class="g">
 <div class="l"><div><span class="mono">{label}</span><h2>{E(r["title"])}</h2>
  <p>A summary from the doctoral thesis <i>Sculpting sound through space and tempo</i>, section {E(r["section"])}.</p>
  <div><a class="btn p" href="{THESIS}" target="_blank" rel="noopener">Read it in the thesis {AR}</a></div>
  <p class="mono">Section {E(r["section"])} · pp. {E(r["pages"])}</p></div></div>
 <div class="r"><p class="lead">{E(r["intro"])}</p>{blocks}</div>
</div></section>
'''



# ---------------------------------------------------------------- study pages without a score of their own (same layout as the work pages)
def _sc(track, secret, title):
    src = f"https://w.soundcloud.com/player/?url=https%3A//api.soundcloud.com/tracks/{track}%3Fsecret_token%3D{secret}&color=%23de5138&auto_play=false&hide_related=true&show_comments=false&show_user=false&show_reposts=false&show_teaser=false&visual=false"
    return f'<div class="aud"><span class="mono">{E(title)}</span><iframe title="{E(title)}" src="{src}" height="120" loading="lazy" allow="autoplay"></iframe></div>'

PORT_CUES = [
    ("2", "Universe", "1YyDvGHQrcJquYM63RjIl8J5u98g1ZUUV"),
    ("4", "Brigid’s Song, with voice", "1WEUo5mNbdIk4QdlWOsBGd4yU1vsPoCSr"),
    ("5", "Fire waves", "1qvnjjy2WtoNUbLarYiq0GVE5NrTX74NY"),
    ("7", "Class bells", "1sa8ryHcIf20FoSR9-4EmN_0CrxGzGXbP"),
    ("10", "Cricket bat, to drops, to water", "14EWqSzDb6AuWavyeiDnWlFdQlPjpkUeC"),
    ("12", "Emma motif", "1IgpkimJwongCgjfjWCX-C03NZ_YRktOO"),
    ("12–13", "Carriage and horse", "1oXFtUNFkS6j2KKWHE5hTw99-Cqz-KqPH"),
    ("14", "Downhill run", "1pPDfhuzsqUJbSRiwG3L7Y9Oc9uCTOGqF"),
    ("15", "Love Is Teasing", "1oY8GY32tmiIJDJH61BYOQern2kdRnKYx"),
    ("16", "The pub", "1Qadeg6SNciK3Ca0V2zKOX6HkjuRHfy1w"),
    ("17", "Red district", "10yyT96gNu7oRT4ayYgt2lvxgVTBJ9pZJ"),
    ("20", "Oft in the Stilly Night", "1ahnD8VNaRoQ3wmkYThwLw3UB2qmcmIuC"),
    ("21", "The beach", "1eBBdVncyPXOn9MZbS3OigvgaOJXU58fu"),
    ("24", "The ball", "1YqGWYCdan5eJirTHpskPsajURAqY1vgx"),
    ("25", "Rain, interior", "1Tv9S5yc0n3Olyb3XVS2YlOWkYVv8gfq-"),
    ("27", "Final scene", "1lageT1RvZSqeCuCjrYqrVfHo3zXD9Y-9"),
]


def _cues(items):
    rows = "".join(f'<li><span class="mono">{E(n)}</span><span>{E(t)}</span><button type="button" class="lsn" data-play="https://drive.google.com/file/d/{i}/preview" data-title="Cue {E(n)} · {E(t)}">Listen</button></li>' for n, t, i in items)
    return f'<ol class="cues">{rows}</ol>'


def _dra(fid, title):
    return f'<div class="aud"><span class="mono">{E(title)}</span><iframe title="{E(title)}" src="https://drive.google.com/file/d/{fid}/preview" height="96" loading="lazy" allow="autoplay"></iframe></div>'

STUDY_WORKS = [
 dict(slug="i-am-legend-scoring-in-3d", no="S1", title="I Am Legend: scoring in 3D", year="2023–25", kind="Film scoring in the 16.1 room",
      instr="Orchestra of woodwinds, brass, strings, two percussionists and synthesiser, placed on sixteen loudspeakers", dur="c. 3′ (scene from 2:09 to 5:00)", dur_short="Film",
      context="A demonstration of 3D orchestration on a mainstream film: a scene from I Am Legend (Francis Lawrence, 2007) rescored and mixed in the Black Box Theatre, TU Dublin. Doctoral research (3.2.3).",
      premiere="", no_premiere=True, performers="Orchestral mock-up · 16.1 mix, Black Box Theatre, TU Dublin",
      p1="A scene from I Am Legend, the empty New York of 2007 overgrown by nature, rescored for orchestra and mixed directly in the sixteen-loudspeaker room of the Black Box Theatre, used like the dubbing stage of a film studio.",
      p2="The point is a demonstration: 3D orchestration is not only for experimental work, but can serve a mainstream production. The score exists in two versions, a standard full score and an immersive score whose staves follow the positions of the players around the audience.",
      form="", hero="img/lg-hero.jpg", hero_alt="The first page of the score of I Am Legend",
      pages=[("img/lg-p367.jpg", "Orchestra and plan", "The orchestra and the stage plan of the immersive score."),
             ("img/lg-p368.jpg", "Empty city", "The opening, in the immersive layout."),
             ("img/lg-p370.jpg", "Page 3", "The staves follow the positions of the players."),
             ("img/lg-p374.jpg", "The car", "The second section."),
             ("img/lg-p376.jpg", "The chase", "The chase.")],
      score_total=13, paper="A4, immersive layout", video="", vimeo="1118131862",
      video_label="Video score", video_title="Video score, stereo mock-up", video_kind="Video",
      extra_links=[("Immersive 3D score (PDF)", "https://drive.google.com/file/d/1oS2Gi8NCV_slgVpkomMGzMTrbwGqlB_N/view"),
                   ("Standard full score (PDF)", "https://drive.google.com/file/d/1O09u7_b8EtjxyVQzrCZ3CxeMEY378tRX/view"),
                   ("5.1 mix of the room (audio)", "https://drive.google.com/file/d/1pmBu1vxH_4hdSs-bPXrty1JFbKv2HL3E/view")],
      media_l_foot='<div class="foot2"><a class="btn p" href="https://drive.google.com/file/d/1oS2Gi8NCV_slgVpkomMGzMTrbwGqlB_N/view" target="_blank" rel="noopener">Open the 3D score (PDF)</a><span class="mono">Immersive layout</span></div>',
      desc="I Am Legend scored in 3D by Ian Cecil Scott: a film scene rescored for orchestra in the 16.1 room of the Black Box Theatre, TU Dublin, with the immersive score and the video score."),
 dict(slug="hybrid-recording", no="S2", title="Hybrid recording", year="2023–24", kind="Recording for surround",
      instr="Two ORTF pairs of small-diaphragm cardioids, a central large-diaphragm microphone and a portable recorder with its own XY pair", dur="", dur_short="Recording",
      context="Developed while recording concerts at TU Dublin, and tested with the TU Dublin Harp Ensemble, Concert Hall, May 2024. Doctoral research (2.3.2).",
      premiere="", no_premiere=True, performers="TU Dublin Harp Ensemble · directors Rachel Duffy and Fiona Gryson",
      p1="Concert halls leave little time and space for a full surround array. The answer was a hybrid rig: two ORTF pairs and a centre microphone on a single stand, with a portable recorder, taking no more room than one seat.",
      p2="The recordings are surround, stereo and mono compatible, and can be mixed in Ambisonics, for binaural listening with head tracking, or for Dolby systems. Listen to the same eight harps in stereo and in surround, and Interference in stereo and in a Dolby mix.",
      form="", hero="img/hy-hero.jpg", hero_alt="Two ORTF pairs and a large-diaphragm microphone on a stand, in front of the harps",
      pages=[], score_total=0, paper="", video="",
      media_l='<div class="mh2"><span class="mono">01 / Eight harps</span><span class="mono">Headphones</span></div><h2>Stereo and surround</h2>'
              + _sc("2170825893", "s-9hkAOL7a127", "Eight harps · stereo recording") + _sc("2170821888", "s-VBLixukRlYW", "Eight harps · surround recording"),
      media_l_foot='<div class="foot2"><span>TU Dublin Harp Ensemble, rehearsal, Concert Hall</span><span class="mono">Audio</span></div>',
      media_r='<div class="mh2"><span class="mono">02 / Interference</span><span class="mono">Headphones</span></div><h2>Stereo and Dolby</h2>'
              + _dra("1utAiyCkgU-p8fa6bNa8bS4qbB6w3v13V", "Interference · stereo export, live 2023") + _dra("1rCcBiyeOMCYazBYsRaTGdqKyx2oFf5Yq", "Interference · Dolby export (the piece starts at 1:40)"),
      video_kind="Audio",
      desc="Hybrid recording by Ian Cecil Scott: a low-footprint surround rig of two ORTF pairs and a centre microphone, tested with the TU Dublin Harp Ensemble, with stereo and surround recordings."),
]
STUDY_CSS2 = """
.aud{display:flex;flex-direction:column;gap:8px}
.aud iframe{width:100%;border:1px solid var(--line);background:var(--lowest);display:block}
.media .l .aud+.aud,.media .r .aud+.aud{margin-top:8px}
"""

WORK_RESEARCH.update({
    "zapping": dict(
        title="Film music in space", section="3.2.2", pages="143–150",
        intro="Zapping was the first piece written for players in the room after the lockdowns, for a call for scores of the TU Dublin Wind Ensemble. It is deliberately approachable: a way to show craft within a style players enjoy, and a platform for the immersive research.",
        blocks=[
            ("Flipping channels",
             '<p>An original eight-bar theme tries to assert itself while the accompaniment turns into a puzzle of famous themes, counterpointed and layered: the opening of a family film, the fanfare of a studio logo, a 1970s police-show funk in the manner of Lalo Schifrin, a chase scored hit by hit, spy films, and a finale that ends on a famous studio fanfare.</p>'
             + _fig("zap-theme.png", "The eight-bar main theme of Zapping with its harmonies", "The main theme", "wht")),
            ("The video score",
             '<p>A video version of the score moves with the music, so the jumps between idioms can be followed on screen as they happen.</p>'),
            ("A platform for space",
             '<p>The piece is quick to rehearse and easy to enjoy, which makes it a good first candidate to reimagine in 3D. The question it leaves open: do the clichés of film music still work when they are spread around the audience?</p>'),
        ]),
    "a-portrait-of-the-artist-as-a-young-man": dict(
        title="Theatre in 3D", section="3.2.1 and 2.4.2", pages="65–70, 114–118",
        intro="The production put the spatial research to work in a real theatre, under the time pressure of a staging, and led to the permanent 16.1 system in the Black Box Theatre.",
        blocks=[
            ("The production",
             '<div class="rbg"><div><p>James Joyce’s novel, adapted for the stage by Arthur Riordan and directed by Peter McDermott, performed by the final-year students of the B.A. (Hons) in Drama (Performance) of TU Dublin Conservatoire: Black Box Theatre, East Quad, Grangegorman, 14–16 December 2023.</p>'
             '<p>The music and the whole sound of the play, from the pre-show to the final scene, were written, recorded and spatialised for the room.</p></div>'
             + _fig("port-poster.jpg", "Poster of the production: a boy in a sailor suit beside a chair, with the title and credits", "The poster", "wht") + '</div>'),
            ("Sound mapping",
             '<div class="rbg"><div><p>Six loudspeakers and two subwoofers under the seats, placed around the room with the head technician, Eamon Fox, put the audience inside the scene, standing on the beach beside the actors rather than watching from a distance. Sounds moved through the room and changed character with their position.</p></div>'
             + _fig("port-speakers.jpg", "Plan of the theatre with the loudspeakers around the audience and the stage", "The speakers for the play", "wht") + '</div>'),
            ("Modular cues",
             '<div class="rbg"><div><p>Technical rehearsals in theatre are short, so every cue was built in synchronised stems: a solo piano could become a string ensemble or a harp on the spot, and each layer could go to a different part of the room. A cue sheet kept track of every version and variation the director asked for.</p>'
             '<p>' + _drive("1vPr2zct9U308DhNzdUdldUfNLV6vx6EJ", "Open the cue list") + '</p></div>'
             + _fig("port-cues.jpg", "The cue sheet of the production, with stereo and 3D settings for each cue", "The cue sheet") + '</div>'),
            ("Running the show in QLab",
             '<div class="rbg"><div><p>The show was run from QLab, the theatre playback software built around cues grouped into cue lists. Each cue of the script started its own sounds, already prepared in a stereo and a 3D setting, so the sound could follow the actors scene by scene and be changed on the spot in rehearsal. Transitions, writing sounds and back-pocket options sat in their own lists, ready if the director asked for them.</p></div>'
             + _fig("port-qlab.jpg", "QLab on the laptop at the sound desk, with the cue list of the play", "QLab at the desk") + '</div>'),
            ("The show, cue by cue",
             '<p>Mock-up previews of the cues, as they were prepared for the director before the technical rehearsals: music, sound design, and the two together.</p>'
             + _cues(PORT_CUES)),
            ("What it led to",
             '<p>The production convinced the theatre to install the permanent sixteen-loudspeaker system, which became the instrument of the rest of the research: <a href="research.html#room-results">what the room showed</a>.</p>'),
        ]),
    "i-am-legend-scoring-in-3d": dict(
        title="The room as an orchestration studio", section="3.2.3", pages="150–162",
        intro="Film music is normally mixed in dubbing stages built like cinemas. Here the 16.1 room took that role, and more: it became a place to orchestrate directly in space, with the orchestra mapped across four 5.1 clusters, front, left, right and rear.",
        blocks=[
            ("Why a Hollywood film",
             '<p>To show that the method is not limited to new or experimental films, a box-office production was chosen, and a scene with very little music of its own: the empty, overgrown city, the drive, the chase. The score was written in Sibelius, played from Cubase with orchestral samples, and routed over Dante to the room.</p>'),
            ("Space as part of the harmony",
             '<div class="rbg"><div><p>A clarinet adds the missing E♭ to a chord: on a flat stage it would be buried, but placed apart in the room it keeps its presence. A line passed between instruments on opposite sides crosses the theatre without a break. Basses and cellos behind, violins in front, give a full-and-empty sound that moves from low to high and from back to front. Space does part of the work of orchestration.</p></div>'
             + _fig("leg-seating.jpg", "The orchestra placed around the sixteen loudspeakers of the Black Box Theatre", "The seating around the speakers", "wht") + '</div>'),
            ("Two scores",
             '<p>The standard full score keeps the usual order of the orchestra. The immersive score reorders the staves by where the players sit, so the page becomes a map of the room, the idea explored in <a href="interference.html#research">Interference</a>.</p>'),
        ]),
    "hybrid-recording": dict(
        title="A surround rig the size of a seat", section="2.3.2", pages="52–63",
        intro="Most concerts allow no time to set up a full surround array, and no space for its stands and cables. The research looked for the smallest rig that still captures the room.",
        blocks=[
            ("Hybrid stereo",
             '<p>Recording concerts at TU Dublin, the ORTF pair stood out for warmth and clarity. A fixed ORTF pair was then combined with a variable A–B pair using the same cardioid microphones: the first gives a stable, mono-compatible image, the second a wider field to blend in. “Hybrid” became the key word of the research.</p>'),
            ("The rig",
             '<div class="rbg"><div><p>Two ORTF pairs of small-diaphragm cardioids on stereo bars, a large-diaphragm microphone in the centre, as in a Decca tree, and a portable recorder that also captures its own XY pair, with no laptop or interface. Everything fits in the space of one audience seat.</p></div>'
             + _fig("sur-rig.jpg", "The microphone array on a stand, the harp ensemble rehearsing, and a diagram of the rig", "The rig, and the harps rehearsing") + '</div>'),
            ("Tested with the harps",
             '<p>The eight harpists of the TU Dublin Harp Ensemble allowed the rig to be tested during their rehearsals, changing distance and spacing between takes. In the best take the pairs were 17 cm apart; a door slamming at the back of the hall comes out so real that listeners turn round.</p>'),
            ("Why not Ambisonics",
             '<p>In classical and acoustic music the recording is expected to stay faithful to the performance, the players and the hall: the aim is to capture the space, not to build it afterwards. The surround recordings can still be mixed in Ambisonics, binaural or Dolby.</p>'),
        ]),
})

ROOM_SCHEMA = [
    ("Strings", "Double basses", "Rear, centre or rear sides", "Below about 80 Hz sound is almost omnidirectional: they blend like a subwoofer and support the whole room."),
    ("Strings", "Cellos", "Rear left and right", "A warm bridge between the basses and the rest; mirrored or staggered."),
    ("Strings", "Violas", "Mid-left and mid-right", "The harmonic and timbral glue between the violins and the low strings."),
    ("Strings", "Violins", "Front left and right, or interlaced", "The widest stereo field; interlacing firsts and seconds weaves the texture. Placing both sections together unbalances the rest."),
    ("Woodwinds", "Piccolo, flutes", "Front or front sides", "The highest and most directional sounds."),
    ("Woodwinds", "Oboes, clarinets", "A middle layer, offset", "Avoids clustering; on opposite sides their colours sharpen the counterpoint."),
    ("Woodwinds", "Bassoons", "Sides or rear sides", "They act like the violas, or echo the low strings."),
    ("Brass", "Horns", "Rear sides", "Their round tone blends with the room."),
    ("Brass", "Trombones", "Middle-rear", "A powerful vertical support; they can come forward for impact."),
    ("Brass", "Tuba", "Rear centre or rear sides", "Reinforces the bass with the double basses."),
    ("Percussion", "Cymbals, glockenspiel, snare", "Front sides", "High and sharp; mind sudden bursts close to the audience."),
    ("Percussion", "Timpani, bass drum", "Rear or rear centre", "Low register, like the basses."),
    ("Keyboards", "Piano", "Front or front sides", "A visual and thematic anchor."),
    ("Keyboards", "Harps, pitched percussion", "Front, sides or rear", "Versatile: mirrored harps make echoes; spread mallets widen the image."),
    ("Soloist", "Concerto soloist or singer", "Centre", "The focus of the space, with the conductor on the edge."),
]
ROOM_AUDIO = [
    ("Mozart, Don Giovanni: aria of Donna Elvira", ["1ENvH1ubWMG88Fr_xowP3LIg-bSBmoW1H", "1l4R2wbh8b6k-xSi05h4G5qX0D5SVR3ue", "1jlQk-M6vh2vdtrxIuEUQVlfx7Zn8oJqh"]),
    ("Beethoven, Symphony No. 7, I, bars 1–53", ["1Df9SJipsRQ7Q1AX-78aYFkcOrGipac5_", "1bFJdnfnYloM3RsavqYtcLFH0Ux1j_oym", "15YawclZoahwjQq8-gH0Bt0w904LAsFuj"]),
    ("Puccini, Gianni Schicchi: “O mio babbino caro”", ["1Gis08C8LSd_eUIipFpisqSUdL7eGkV0N", "1waGnytFNuIB-gk2iwcdBaTDiH3Apaczl", "1SX56OJ1ymBWxOs8PZPe4m-IpBcw9I_Gf"]),
    ("Verdi, Il Trovatore: “Di tale amor”", ["1eMeu8C74bMf3xOy0-wKEGaGoTPH6LZu6", "1fx7b6H6Bs9ucsN68-cWY8DtGtNnnzX23"]),
    ("Mahler, Symphony No. 1, IV, bars 1–85 (5.1)", ["1TLvm0tMIEswhaf21sHGSnPA8fz4vRuiQ"]),
]
ROOM_CSS = """
.rrs{padding:32px;display:flex;flex-direction:column;gap:28px}
.rrs p{margin:0;font-size:17px;line-height:27px;max-width:64ch}
.rrs h3{font:600 22px/28px var(--disp);letter-spacing:-.3px;margin:0}
.rrs .mono.k{color:var(--red)}
.lst{border-top:1px solid var(--prim)}
.lst .rw{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:16px;align-items:center;padding:12px 0;border-bottom:1px solid var(--line);font-size:15px}
.lst .ab{display:flex;gap:6px}
.lst .ab a{min-width:36px;padding:6px 10px;border:1px solid var(--line);text-align:center;font:500 12px/16px var(--mono)}
.lst .ab a:hover{background:var(--prim);color:var(--onprim);border-color:var(--prim)}
.sch{width:100%;border-collapse:collapse;font-size:14px;line-height:20px}
.sch th{text-align:left;font:400 11px/16px var(--mono);letter-spacing:.6px;text-transform:uppercase;color:var(--ink2);padding:8px 12px 8px 0;border-bottom:1px solid var(--prim)}
.sch td{padding:10px 12px 10px 0;border-bottom:1px solid var(--line);vertical-align:top}
.sch td:first-child{font:400 11px/20px var(--mono);letter-spacing:.6px;text-transform:uppercase;color:var(--red);white-space:nowrap}
.sch td:nth-child(2){font-weight:600}
.sch td:last-child{color:var(--ink2)}
.cnd{display:grid;grid-template-columns:minmax(0,1fr) 260px;gap:24px;align-items:start}
.cnd figure{margin:0;display:flex;flex-direction:column;gap:8px}
.cnd img{width:100%;background:#fff;padding:8px;border:1px solid var(--line);box-sizing:border-box}
@media(max-width:760px){.rrs{padding:24px 20px}.cnd{grid-template-columns:1fr}.cnd figure{max-width:300px}.sch thead{display:none}.sch tr{display:grid;grid-template-columns:1fr;padding:10px 0;border-bottom:1px solid var(--line)}.sch td{border:0;padding:2px 0}}
"""

def room_results_html(n=2):
    lst = "".join(f'<div class="rw"><span>{E(t)}</span><span class="ab">' + "".join(f'<a href="https://drive.google.com/file/d/{f}/view" target="_blank" rel="noopener" aria-label="{E(t)}, scenario {"ABC"[k]}">{"ABC"[k]}</a>' for k, f in enumerate(ids)) + '</span></div>' for t, ids in ROOM_AUDIO)
    rows = "".join(f'<tr><td>{E(a)}</td><td>{E(b)}</td><td>{E(c)}</td><td>{E(d)}</td></tr>' for a, b, c, d in ROOM_SCHEMA)
    inner = f'''<div class="rrs">
 <p>With no orchestra available, the tests used anechoic recordings from Aalto University and the University of Bologna: every player recorded separately in a silent room, so that each instrument could be placed anywhere among the sixteen loudspeakers, in three seating scenarios. The result was clear: the different layouts kept the music coherent, and showed that traditional orchestration already contains layers of fullness and emptiness, as if it had been written for this space. Moving the players does not weaken the texture; it brings out spatial relationships that were already in the score.</p>
 <p style="font-size:13px;line-height:20px;color:var(--ink2)">Recordings: anechoic symphonic recordings, Aalto University — J. Pätynen, V. Pulkki, T. Lokki, “Anechoic recording system for symphony orchestra”, <i>Acta Acustica united with Acustica</i> 94(6), 856–865 (2008), <a href="https://doi.org/10.3813/AAA.918104" target="_blank" rel="noopener">doi:10.3813/AAA.918104</a>; anechoic recordings of Italian opera, University of Bologna — D. D’Orazio, “Anechoic recordings of Italian opera played by orchestra, choir, and soloists”, <i>J. Acoust. Soc. Am.</i> 147(2), EL157–EL163 (2020), <a href="https://doi.org/10.1121/10.0000739" target="_blank" rel="noopener">doi:10.1121/10.0000739</a>, <a href="https://zenodo.org/records/3628247" target="_blank" rel="noopener">dataset</a>. Used for academic research, as the authors allow.</p>
 <div><span class="mono k">Listen · binaural, with headphones</span><div class="lst" style="margin-top:8px">{lst}</div></div>
 <div><h3>Where each instrument works best</h3><p style="margin-top:8px">Higher registers work best in front and lower ones behind: low frequencies carry less directional information, while the overtones of every instrument still place it in the room.</p></div>
 <table class="sch"><thead><tr><th>Family</th><th>Instrument</th><th>Position</th><th>Why</th></tr></thead><tbody>{rows}</tbody></table>
 <div class="cnd"><div><h3>Where the conductor stands</h3>
  <p style="margin-top:8px">In the middle of a circle the conductor would have to turn all the time to keep eye contact and the beat with every player. Four conductors, one per side, cannot stay reliably together, even with in-ear clicks, least of all in rhythmically complex music: works like Stockhausen’s Gruppen use several conductors because they are written for several orchestras. The workable answer is the edge of a semicircle: every player is in sight, the tempo is under control, and the centre stays free for the audience, for spatialised sound or for a soloist.</p></div>
  <figure><img src="img/research/room-layout.jpg" alt="Four seating diagrams: conductor in the centre, four conductors, conductor on the perimeter, audience in the centre" loading="lazy"><figcaption class="mono">a centre · b four conductors · c perimeter · d audience in the centre</figcaption></figure></div>
 <div><a class="btn" href="{THESIS}" target="_blank" rel="noopener">Read it in the thesis, sections 2.4.2–2.4.3 {AR}</a></div>
</div>'''
    return _stk(n, "Spatial study · results", "What the room showed", inner, sid="room-results")


RSR_CSS = """
.rsr{border-top:1px solid var(--line);scroll-margin-top:60px}
.rsr .g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr))}
.rsr .l{grid-column:span 4;padding:32px;border-right:1px solid var(--line)}
.rsr .l>div{position:sticky;top:92px;display:flex;flex-direction:column;gap:14px}
.rsr .l h2{font:700 40px/44px var(--disp);letter-spacing:-1.2px;margin:0;text-wrap:balance}
.rsr .l p{margin:0;font-size:14px;line-height:21px;color:var(--ink2)}
.rsr .r{grid-column:span 8;background:var(--lowest)}
.rsr .lead{padding:32px;margin:0;font-size:19px;line-height:29px;max-width:62ch;border-bottom:1px solid var(--line)}
.rsr .blk{padding:28px 32px 32px;border-bottom:1px solid var(--line);display:flex;flex-direction:column;gap:16px}
.rsr .blk:last-child{border-bottom:0}
.rsr .blk h3{font:600 24px/30px var(--disp);letter-spacing:-.4px;margin:0;display:flex;gap:14px;align-items:baseline}
.rsr .blk h3 .mono{color:var(--red)}
.rsr .blk p{margin:0;font-size:16px;line-height:25px;max-width:64ch}
.rsr .blk p a{text-decoration:underline;text-underline-offset:3px}
.rsr figure{margin:0;display:flex;flex-direction:column;gap:8px}
.rsr figure>img{width:100%;display:block;filter:grayscale(1);transition:filter .24s}
.rsr figure:hover>img{filter:none}
.rf3{display:grid;grid-template-columns:1.4fr 1.5fr 1.05fr;gap:12px;align-items:start}
.rf3 figure>img{aspect-ratio:auto;height:220px;object-fit:cover}
.rz{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.rz figure>img{aspect-ratio:16/10;object-fit:cover}
.rz figcaption{display:grid;grid-template-columns:44px 1.4em minmax(0,1fr);gap:10px;align-items:center;font-size:14px;line-height:20px}
.rz figcaption b{font:700 18px/1 var(--disp);color:var(--red)}
.rz .sg{width:44px;height:36px;background:#fff;border:1px solid var(--line);display:grid;place-items:center}
.rz .sg img{max-width:34px;max-height:28px}
.rz .sg.tx{font:italic 12px/1 Georgia,serif;color:#111}
.rbg{display:grid;grid-template-columns:minmax(0,1fr) 240px;gap:24px;align-items:start}
.cues{list-style:none;margin:16px 0 0;padding:0;border-top:1px solid var(--line);columns:2;column-gap:32px}
.cues li{display:grid;grid-template-columns:3.6em minmax(0,1fr) auto;gap:12px;align-items:center;padding:9px 0;border-bottom:1px solid var(--line);break-inside:avoid;font-size:15px;line-height:20px}
.cues .mono{color:var(--ink2)}
.cues .lsn{font:500 11px/14px var(--mono);letter-spacing:.6px;text-transform:uppercase;padding:6px 10px;border:1px solid var(--line);background:transparent;color:inherit;cursor:pointer}
.cues .lsn:hover,.cues .lsn:focus-visible{background:var(--accent);border-color:var(--accent);color:var(--onaccent)}
@media(max-width:760px){.cues{columns:1}}
.rbg>div{display:flex;flex-direction:column;gap:12px}
.rf2{display:grid;grid-template-columns:1fr 1fr;gap:16px;align-items:start}
.rsr figure.wht>img{background:#fff;padding:10px;border:1px solid var(--line);box-sizing:border-box}
.rsr .refs{margin:4px 0 0;padding:0 0 0 1.2em;font-size:14px;line-height:22px;color:var(--ink2);display:flex;flex-direction:column;gap:6px}
.rsr .blk>figure.wht{max-width:680px}
.rsvg{color:var(--ink)}.rsvg svg{width:100%;max-width:640px;height:auto;display:block}
@media(max-width:1000px){.rsr .l,.rsr .r{grid-column:span 12;border-right:0}.rsr .l>div{position:static}.rsr .r{border-top:1px solid var(--line)}}
@media(max-width:760px){.rsr .l,.rsr .lead,.rsr .blk{padding:24px 20px}.rsr .l h2{font-size:30px;line-height:34px}.rsr .lead{font-size:17px;line-height:26px}.rf3{grid-template-columns:1fr 1fr}.rf3 figure:first-child{grid-column:1 / -1}.rf3 figure>img{height:auto;aspect-ratio:4/3}.rf3 figure:first-child>img{aspect-ratio:auto}.rz{grid-template-columns:1fr}.rbg{grid-template-columns:1fr}.rbg figure{max-width:260px}.rf2{grid-template-columns:1fr}}
"""


def research_html(w):
    r = WORK_RESEARCH.get(w["slug"])
    if not r:
        return ""
    blocks = "".join(f'<div class="blk"><h3><span class="mono">{k:02d}</span>{E(h)}</h3>{html}</div>' for k, (h, html) in enumerate(r["blocks"], 1))
    return f'''<section class="rsr" id="research"><div class="g">
 <div class="l"><div><span class="mono">03 / Research</span><h2>{E(r["title"])}</h2>
  <p>A summary from the doctoral thesis <i>Sculpting sound through space and tempo</i>, section {E(r["section"])}.</p>
  <div><a class="btn p" href="{THESIS}" target="_blank" rel="noopener">Read it in the thesis {AR}</a></div>
  <p class="mono">Section {E(r["section"])} · pp. {E(r["pages"])}</p></div></div>
 <div class="r"><p class="lead">{E(r["intro"])}</p>{blocks}</div>
</div></section>
'''


def build_work(i, w, seq=None, back=("Scores", "music.html"), head=("Catalogue of compositions", "Score &amp; performance archive"), numlab="Work no."):
    seq = seq or WORKS
    prev_w, next_w = seq[(i - 1) % len(seq)], seq[(i + 1) % len(seq)]
    perf = E(w["performers"]) if w["performers"] else '<span class="todo">Performers to add</span>'
    vid = w["video"]
    poster = w["pages"][2][0] if len(w["pages"]) > 2 else w["hero"]
    poster_html = f'<img src="{poster}" alt="" loading="lazy">' if poster else f'<span class="vt">{E(w["title"])}</span>'
    vsrc = f"https://player.vimeo.com/video/{w['vimeo']}" if w.get("vimeo") else f"https://drive.google.com/file/d/{vid}/preview"
    vopen = (f"https://vimeo.com/{w['vimeo']}", "Open on Vimeo ↗") if w.get("vimeo") else (f"https://drive.google.com/file/d/{vid}/view", "Open in Google Drive ↗")
    vid = vid or w.get("vimeo")
    video_html = f'''<div class="vid" data-title="{E(w["title"])}" data-video="{vsrc}">
      {poster_html}
      <button class="pl" type="button" aria-label="Play the performance video of {E(w["title"])}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l10.5-6.5z"/></svg></button>
      <div class="bar"><span class="mono">{E(w.get("video_kind", "Ready"))}</span><a class="mono" href="{vopen[0]}" target="_blank" rel="noopener">{vopen[1]}</a></div>
     </div>''' if vid else '<div class="vid ph"><span class="mono">Add a performance video</span></div>'
    hero_html = (f'<div class="hero"><img src="{w["hero"]}" alt="{E(w["hero_alt"])}"><span class="gl" aria-hidden="true">{E(w["title"][0].lower())}</span></div>' if w["hero"]
                 else f'<div class="hero hx"><span class="mono">{E(w["kind"])} · {E(w["year"])}</span><b>{E(w["title"])}</b><span class="gl" aria-hidden="true">{E(w["title"][0].lower())}</span></div>')
    mats = []
    if w["pages"]: mats.append(f'<a href="#score">Perusal score ({len(w["pages"])} of {w["score_total"]} pp.)</a>')
    elif not w.get("media_l"): mats.append('<a href="#score">Score on request</a>')
    if vid: mats.append(f'<a href="#video">{E(w.get("video_label", "Performance video"))}</a>')
    for l_, h_ in w.get("extra_links", []): mats.append(f'<a href="{h_}" target="_blank" rel="noopener">{E(l_)} ↗</a>')
    if w["slug"] in WORK_RESEARCH: mats.append('<a href="#research">Research</a>')
    if w["pages"]:
        tabs = "".join(f'<button type="button" data-i="{k}" aria-pressed="{str(k == 0).lower()}">{k + 1:02d}</button>' for k in range(len(w["pages"])))
        pages_json = E(json.dumps([dict(src=s_, label=l, cap=c) for s_, l, c in w["pages"]]))
        p0 = w["pages"][0]
        score_html = f'''<div class="mh2"><span class="mono">01 / Perusal score</span><span class="mono">{w["score_total"]} pages · {w["paper"]}</span></div>
   <h2>Full score, excerpts</h2>
   <div class="folio" data-pages="{pages_json}">
    <div class="mh2"><span class="mono fl">Folio 01 / {len(w["pages"]):02d} — {E(p0[1])}</span><div class="ftabs" role="group" aria-label="Score pages">{tabs}</div></div>
    <button class="fview" type="button" aria-label="Enlarge this page of the score"><img src="{p0[0]}" alt="{E(w["title"])}, {E(p0[1])}"><span class="zm mono">Enlarge</span></button>
    <p class="mono fc" style="text-transform:none;margin:0">{E(p0[2])}</p>
   </div>'''
    else:
        score_html = f'''<div class="mh2"><span class="mono">01 / Score</span><span class="mono">On request</span></div>
   <h2>Full score</h2>
   <div class="vid ph nos"><span class="mono">The full score is available on request.</span></div>'''
    body = f'''<main id="composition-detail">
<div class="bk"><a class="mono" href="{back[1]}">{BACK}{back[0]}</a><span class="mono">{numlab} {w["no"]} · {E(w["year"])}</span></div>
<section class="sheet">
 <div class="mh"><b>{head[0]}</b><span class="mono">{head[1]}</span></div>
 <div class="sp">
  <div class="l">{hero_html}</div>
  <div class="r">
   <div><span class="lab">{E(w["kind"])}</span><h1>{E(w["title"])}.</h1></div>
   <div class="txt"><p>{E(w["p1"])}</p><p>{E(w["p2"])}</p></div>
   <div class="det"><b>Work details</b><dl>
    <div><dt>Instrumentation:</dt><dd>{E(w["instr"])}</dd></div>
    <div><dt>Duration &amp; year:</dt><dd>{(E(w["dur"]) + " · ") if w["dur"] else ""}{E(w["year"])}</dd></div>
    {f'<div><dt>Form:</dt><dd>{E(w["form"])}</dd></div>' if w["form"] else ""}
    <div><dt>Context:</dt><dd>{E(w["context"])}</dd></div>
    {"" if w.get("no_premiere") else f'<div><dt>Premiere:</dt>{dd(E(w["premiere"]), "Performers, venue and date to add")}</div>'}
    <div><dt>Materials:</dt><dd>{" · ".join(mats)}</dd></div>
   </dl></div>
  </div>
 </div>
 <div class="colo"><span class="mono">© {E(w["year"][:4])} Ian Cecil Scott</span></div>
</section>
<section class="media"><div class="g">
 <div class="l" id="score"><div>
   {w.get("media_l") or score_html}</div>
  {w.get("media_l_foot") if "media_l_foot" in w else f'<div class="foot2"><a class="btn p" href="{FORM}" target="_blank" rel="noopener">Request the full score</a><span class="mono">Perusal copy</span></div>'}
 </div>
 <div class="r" id="video"><div>
   {w.get("media_r") or f'<div class="mh2"><span class="mono">02 / {E(w.get("video_label", "Video performance"))}</span><span class="mono" style="color:var(--red)">{"Live" if not w.get("video_label") else ""}</span></div><h2>{E(w.get("video_title", "Concert recording"))}</h2>' + video_html}
  </div>
  <div class="foot2"><span>{perf}</span><span class="mono">{E(w.get("video_kind", "Video"))}</span></div>
 </div>
</div></section>
{research_html(w)}<section style="border-top:1px solid var(--line)"><div class="c" style="display:flex;justify-content:space-between;gap:16px;padding-top:24px;padding-bottom:24px;flex-wrap:wrap">
 <a class="more" href="{prev_w["slug"]}.html">{BACK}{E(prev_w["title"])}</a><a class="more" href="{next_w["slug"]}.html">{E(next_w["title"])}{AR}</a>
</div></section>
<div class="zoom" id="zoom" role="dialog" aria-modal="true" aria-label="Score page"><div class="zb"><span class="mono zl"></span><div><button type="button" data-z="prev">Prev</button><button type="button" data-z="next">Next</button><button type="button" data-z="size">Actual size</button><button type="button" data-z="close">Close</button></div></div><div class="zs"><img alt=""></div></div>
</main>
'''
    page(f'{w["slug"]}.html', "research" if back[1] == "research.html" else "music", f'{w["title"]} — Ian Cecil Scott',
         w.get("desc") or f'Page of the composition {w["title"]} by Ian Cecil Scott: programme note, work details, perusal score pages you can flip through and enlarge, and a performance video.',
         WORK_CSS + (RSR_CSS if w["slug"] in WORK_RESEARCH else "") + STUDY_CSS2, body)

# ---------------------------------------------------------------- research (content from the CV and the doctoral e-portfolio)
THESIS = "https://drive.google.com/file/d/1zZsfM925kwlZkIVnPPQTlP3uV80_JIax/view?usp=sharing"
EPORT = "https://sites.google.com/view/iancecilscott"
SCORES = EPORT + "/3-0-scores-sound-research"
PORTFOLIO = [
    ("2.0", "Technology", EPORT + "/2-0-technology", [
        ("2.2", "Proof of concept", ""), ("2.3", "Stereo recording and surround", ""), ("2.4", "Theatre & film", ""),
        ("2.5.2", "3D Orchestration software", ""), ("2.5.3", "Beat Frequency", "")]),
    ("3.2", "Media and applied works", SCORES, [
        ("3.2.1", "A Portrait of the Artist as a Young Man", ""), ("3.2.2", "Zapping", ""),
        ("3.2.3", "I Am Legend, scoring in 3D", ""), ("3.2.4", "Feathered Homes, videogame", "")]),
    ("3.3", "Alternative notation and instrumental research", SCORES, [
        ("3.3.1.3", "Crystal Oxidation", ""), ("3.3.1.4", "The Interactive Score", ""), ("3.3.2", "The Bow as Instrument", ""),
        ("3.3.3", "Studio N.1 for two bowed guitars", "studio-n1.html"), ("3.3.4", "Interference", "interference.html"), ("3.3.5", "Reverso", "reverso.html")]),
    ("3.4", "Conceptual and stochastic compositions", SCORES, [
        ("3.4.2", "Pitch Class Set", ""), ("3.4.3", "All Day I Hear the Noise of Waters", "all-day-i-hear-the-noise-of-waters.html"), ("3.4.4", "Grey Light", "grey-light.html")]),
]
PUBS = [
    ("Under revision", "Reassessing Vector Integrity and Redundancy in Pitch-Class Set Theory", "Ian Cecil Scott. Journal of Music Theory.", "Article"),
    ("2026", "3D Orchestration in Virtual Space: An Open-Source VR Environment for Spatial Music and Immersive Audio", "Scott, I. C., Clarke, J., Dunne, S., Mulvey, G., Duggan, B. Linux Audio Conference 2026, Maynooth, 19 June 2026.", "Conference"),
    ("2025", "Where is the melody? Spontaneous attention orchestrates melody formation during polyphonic music listening", "Winchester, M., Reynolds, K., Nebo, C., Scott, I. C., Di Liberto, G. M. eLife 14.", "Article"),
    ("2024", "Avant-Garde What?", "Public talk on contemporary and avant-garde music. Pint of Science, Dublin, 13 May 2024.", "Public talk"),
    ("2023", "Looking at Nature as a Stochastic Generator", "Research Symposium, TU Dublin, 27 April 2023.", "Talk"),
    ("2023", "Pitch Class Set: Redundancies and Vector Integrity Issues", "Research Seminar, TU Dublin, 9 February 2023.", "Talk"),
]
TOOLS = [
    ("2026", "Pitch Class Set Matrix", "Browser tool for pitch-class set theory: transposition navigation, interval-vector analysis, Forte set identification and audio playback.", "Open source"),
    ("2025", "Beat Frequency Calculator", "Based on an original model of beat-frequency generation: compute and audition detuned frequencies to build rhythm from acoustic interference.", "Open source"),
    ("2024", "16.1 loudspeaker system, Black Box Theatre, TU Dublin", "One of the largest experimental immersive audio systems in the Republic of Ireland, for composition and performance research. With Prof. Gráinne Mulvey and Eamon Fox.", "Infrastructure"),
    ("2023", "3D Orchestration, VR environment", "Virtual-reality platform in Unity for placing audio sources in space in real time and trying alternative orchestral layouts. With Jamie Clarke, Seán Dunne and Bryan Duggan, Computer Science, TU Dublin.", "Open source"),
]
TEACH = [
    ("2025–26", "Teaching assistant, marking", "Queen’s University Belfast. MUS 2033 Experimental Popular Musics."),
    ("2025", "Co-supervisor, Master’s Erasmus+ placement", "Trinity College Dublin, Di Liberto Lab: design of auditory stimuli for a neuroscience study."),
    ("2024", "Co-supervisor, final-year project", "TU Dublin: a digital 3D orchestration environment in virtual reality."),
    ("2015–16", "Teaching assistant, History of Music", "Conservatorio Luigi Cherubini, Florence."),
]
TEACH_EARLY = [
    ("2014", "Instructor, PMI Independent Music Project workshops", "Ecoframes Film and TV. Workshops on music production and media strategy in Florence and Siena."),
    ("2013–17", "Music theory and instrument instructor", "Lizard Academy / Casalpiano Studios. Piano, guitar, solfeggio and music theory for primary-level students."),
    ("2013", "Lizard Academy teaching certification", "CERDIM. Certified instructor, guitar and piano, primary level."),
]
TEACH_HTML = ('<div class="cat">' + "".join(
    f'<div class="rw"><span class="mono">{y}</span><div><h3>{t}</h3><p>{m}</p></div><span></span></div>' for y, t, m in TEACH)
    + '<div class="ear"><span class="mono">Earlier teaching</span>' + "".join(
    f'<div class="rw"><span class="mono">{y}</span><div><h3>{t}</h3><p>{m}</p></div><span></span></div>' for y, t, m in TEACH_EARLY)
    + '</div></div>')
RESEARCH_CSS = MUSIC_CSS + """
.doc{border-top:1px solid var(--line)}
.doc .g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr))}
.doc .l{grid-column:span 7;padding:32px;border-right:1px solid var(--line);display:flex;flex-direction:column;gap:16px}
.doc .l h2{font:700 44px/48px var(--disp);letter-spacing:-1.2px;margin:0;text-wrap:balance}
.doc .l p{font-size:17px;line-height:26px;color:var(--ink2);max-width:62ch;margin:0}
.doc .acts{display:flex;flex-wrap:wrap;gap:16px;margin-top:8px}
.doc .r{grid-column:span 5;padding:32px;background:var(--lowest)}
.facts{display:grid;grid-template-columns:auto minmax(0,1fr);margin:0;border-top:1px solid var(--prim)}
.facts dt,.facts dd{margin:0;padding:12px 0;border-bottom:1px solid var(--line)}
.facts dt{padding-right:24px}
.facts dd{font-size:14px;line-height:21px}
.rs{border-top:1px solid var(--line)}
.shd{display:flex;align-items:flex-end;justify-content:space-between;gap:24px;padding:32px;border-bottom:1px solid var(--line)}
.shd .t{display:flex;align-items:baseline;gap:24px}.shd .t>div{display:flex;flex-direction:column;gap:4px}
.pfg{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));background:var(--lowest)}
.pfg>div{padding:24px;display:flex;flex-direction:column;gap:12px}
.pfg>div+div{border-left:1px solid var(--line)}
.pfg h3{font:600 20px/26px var(--disp);margin:0;min-height:52px}
.pfg ul{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}
.pfg li{display:grid;grid-template-columns:4.4em minmax(0,1fr);gap:8px;padding:9px 0;border-bottom:1px solid var(--line);font-size:14px;line-height:20px}
.pfg li a{text-decoration:underline;text-underline-offset:3px}.pfg li a:hover{color:var(--red)}
.pfg .go{margin-top:auto;padding-top:8px}
.cat .rw{display:grid;grid-template-columns:8em minmax(0,1fr) 9em;gap:24px;align-items:baseline;padding:20px 32px;border-bottom:1px solid var(--line)}
.cat .rw:last-child{border-bottom:0}
.cat h3{font:600 20px/26px var(--disp);letter-spacing:-.25px;margin:0 0 4px;max-width:60ch}
.cat p{margin:0;color:var(--ink2);font-size:14px;line-height:21px;max-width:72ch}
.cat .tg{justify-self:end;font:400 12px/16px var(--mono);letter-spacing:.6px;text-transform:uppercase;padding:4px 8px;border:1px solid var(--line);white-space:nowrap}
.cat .tg.a{color:var(--red);border-color:currentColor}
.cat .ear{border-top:1px solid var(--line)}
.cat .ear>.mono{display:block;padding:16px 32px 4px;color:var(--ink2)}
.cat .ear .rw{padding:10px 32px;border-bottom:0}
.cat .ear h3{font:600 15px/20px var(--disp);letter-spacing:0;margin:0 0 2px}
.cat .ear p{font-size:13px;line-height:19px}
.cat .ear .rw:last-child{padding-bottom:20px}
@media(max-width:760px){.cat .ear>.mono{padding:16px 20px 4px}.cat .ear .rw{padding:8px 20px}}
@media(max-width:1000px){.doc .l,.doc .r{grid-column:span 12;border-right:0}.doc .r{border-top:1px solid var(--line)}.pfg{grid-template-columns:1fr 1fr}.pfg>div:nth-child(3){border-left:0}.pfg>div:nth-child(n+3){border-top:1px solid var(--line)}}
@media(max-width:760px){.doc .l,.doc .r,.shd{padding:24px 20px}.doc .l h2{font-size:30px;line-height:34px}.pfg{grid-template-columns:1fr}.pfg>div+div{border-left:0;border-top:1px solid var(--line)}.pfg h3{min-height:0}.cat .rw{grid-template-columns:1fr;gap:6px;padding:18px 20px}.cat .tg{justify-self:start}.shd{flex-wrap:wrap}}
"""


PUB_LINKS = {
    "Where is the melody? Spontaneous attention orchestrates melody formation during polyphonic music listening": "https://doi.org/10.7554/eLife.108767",
    "3D Orchestration in Virtual Space: An Open-Source VR Environment for Spatial Music and Immersive Audio": "https://lac2026.sciencesconf.org/program/details",
}


def _rows(items, tag=True):
    out = []
    for y, t, m, k in items:
        if t in PUB_LINKS:
            out.append(f'<div class="rw"><span class="mono">{E(y)}</span><div><h3><a href="{PUB_LINKS[t]}" target="_blank" rel="noopener">{E(t)} {AR}</a></h3><p>{E(m)}</p></div><span class="tg{" a" if k == "Article" else ""}">{E(k)}</span></div>')
            continue
        cls = " a" if k == "Article" else ""
        badge = f'<span class="tg{cls}">{E(k)}</span>' if k else "<span></span>"
        out.append(f'<div class="rw"><span class="mono">{E(y)}</span><div><h3>{E(t)}</h3><p>{E(m)}</p></div>{badge}</div>')
    return "".join(out)


def _sec(idx, label, title, inner, extra=""):
    return (f'<section class="rs"><div class="c"><div class="cell"><div class="shd"><div class="t"><span class="idx">{idx}</span>'
            f'<div><span class="mono">{label}</span><h2 class="h2">{title}</h2></div></div>{extra}</div>{inner}</div></div></section>')


STK_CSS = """
/* sticky section numbers: the number stays while its content passes, the next one pushes it away */
.stk{border-top:1px solid var(--line);scroll-margin-top:60px}
.sg{display:grid;grid-template-columns:repeat(12,minmax(0,1fr))}
.sn{grid-column:1 / span 4;align-self:start;position:sticky;top:60px;padding:32px;display:flex;flex-direction:column;gap:10px}
.sn b{font:700 clamp(96px,10vw,168px)/.82 var(--disp);letter-spacing:-.06em;font-variant-numeric:tabular-nums;margin:0 0 14px -.04em}
.sn h2{font:600 30px/34px var(--disp);letter-spacing:-.7px;margin:0;border-top:1px solid var(--prim);padding-top:14px;text-wrap:balance}
.sn .more{margin-top:10px}
.sc{grid-column:5 / span 8;border-left:1px solid var(--line);min-height:70vh;background:var(--lowest)}
.sc .cat .rw{grid-template-columns:7em minmax(0,1fr) 8em}
.thx{padding:32px;display:flex;flex-direction:column;gap:24px}
.thx h3{font:700 44px/48px var(--disp);letter-spacing:-1.2px;margin:0;text-wrap:balance}
.thx p{font-size:17px;line-height:26px;color:var(--ink2);margin:0;max-width:62ch}
.thx .acts{display:flex;flex-wrap:wrap;gap:16px}
.thx .facts{max-width:640px}
.sc .pfg{grid-template-columns:1fr 1fr}
.sc .pfg>div:nth-child(3){border-left:0}
.sc .pfg>div:nth-child(n+3){border-top:1px solid var(--line)}
@media(max-width:1000px){.sn,.sc{grid-column:1 / -1}.sn{position:static;flex-direction:row;flex-wrap:wrap;align-items:end;gap:8px 20px;padding:32px 24px 20px}.sn b{font-size:72px;margin:0}.sn h2{border:0;padding:0;font-size:24px;line-height:28px}.sn .mono{order:-1;width:100%}.sc{border-left:0;border-top:1px solid var(--line);min-height:0}}
@media(max-width:760px){.sn{padding:24px 20px 16px}.sn b{font-size:56px}.thx{padding:24px 20px}.thx h3{font-size:30px;line-height:34px}.sc .pfg{grid-template-columns:1fr}.sc .pfg>div+div{border-left:0;border-top:1px solid var(--line)}.sc .cat .rw{grid-template-columns:1fr}}
"""
RESEARCH_CSS = RESEARCH_CSS + STK_CSS


def _stk(n, label, title, inner, extra="", sid=""):
    i = f' id="{sid}"' if sid else ""
    return (f'<section class="stk"{i}><div class="c"><div class="cell sg"><div class="sn"><b>.{n:02d}</b><span class="mono">{label}</span>'
            f'<h2>{title}</h2>{extra}</div><div class="sc">{inner}</div></div></div></section>')



# ---------------------------------------------------------------- research studies (from the doctoral e-portfolio, the scores and Ian's Drive)
STUDIES = [
    dict(t="The violin bow on the acoustic guitar", y="2025", media=("img", "img/sn-p02.jpg", "The technique page of Studio N.1"),
         q="What can an acoustic guitar sound like when it is bowed rather than plucked?",
         m="Long experimentation with a violin bow on a guitar held upright like a cello, mapping bowing areas, string groups and harmonics, and writing a notation for them.",
         o="Timbres close to the cello, bagpipes, organ, viola da gamba and hurdy-gurdy, and a “seagull” glissando of harmonics. The result is Studio N.1 for two bowed guitars.",
         links=[("Studio N.1", "studio-n1.html")]),
    dict(t="Multiphonics", y="2024", media=("drive", "1wf4bOPgyzxJYFcoQjKSdS1Ymho-HcIky", "audio", ""),
         q="Which multiphonics can the ensemble rely on, and how do they combine?",
         m="A recorded collection of multiphonics, played together in combinations, for the chamber works.",
         o="Multiphonics are written into Interference and Reverso.",
         links=[("Interference", "interference.html"), ("Reverso", "reverso.html")]),
    dict(t="The interactive score", y="2023", media=("img", "img/int-p02.jpg", "Notes page of the score of Interference"),
         q="How can a score teach a performer an unfamiliar sound?",
         m="The full score and the parts are interactive PDFs: clicking most extended-technique symbols opens a recording of the sound, a video tutorial on how to play it, and further notes.",
         o="The interactive score of Interference.",
         links=[("Interactive score (PDF)", "https://drive.google.com/file/d/1eJrJuZtlZd80AVLmcDhITLSNTQ_nF2vF/view"), ("Interference", "interference.html")]),
    dict(t="The immersive score layout", y="2023–25", media=("img", "img/legend-plan.jpg", "Stage plan of the immersive score of I Am Legend: orchestra and sixteen loudspeakers around the audience"),
         q="Can the page show where the sound is in the room?",
         m="Staves are reordered to follow the positions of the players around the audience. In Interference the four instruments sit in a circle, so the clockwise movement of the sound can be read on the page; I Am Legend applies the idea to an orchestra in the 16.1 loudspeaker room of the Black Box Theatre.",
         o="The 3D score of Interference and the immersive score of I Am Legend.",
         links=[("I Am Legend, immersive score (PDF)", "https://drive.google.com/file/d/1oS2Gi8NCV_slgVpkomMGzMTrbwGqlB_N/view"), ("Interference", "interference.html")]),
    dict(t="Waves as a stochastic generator", y="2021–22", media=("drive", "1JclSZgE9WTm0IxyvlFecKO2OlWfoFgZV", "video", "img/ad-p04.jpg"),
         q="Can the motion of the sea become musical structure?",
         m="Recorded sea waves were translated into arpeggio patterns that spread from a centre like a drop in a pond and return as a wave, written partly in graphic notation.",
         o="The piano writing of All Day I Hear the Noise of Waters.",
         links=[("All Day I Hear the Noise of Waters", "all-day-i-hear-the-noise-of-waters.html")]),
    dict(t="The video score", y="2022–24", media=("drive", "1ZzKHmb2ltPmdkbSVQDy6xNdATqX3LpJX", "video", ""),
         q="What does a score look like when it moves with the music?",
         m="A video version of the score of Zapping, a wind-ensemble piece that jumps between television idioms, from film logos to Western and blockbuster finales.",
         o="The video score of Zapping.",
         links=[("Zapping in the e-portfolio", "https://sites.google.com/view/iancecilscott/3-0-scores-sound-research/3-2-2-zapping")]),
    dict(t="The bow as instrument", y="2022", media=("none", "Video studies on cello and violin, in the doctoral e-portfolio"),
         q="What can the bow itself produce on the cello and the violin?",
         m="Filmed research sessions on the cello and on the violin.",
         o="A vocabulary of bowing sounds for the chamber works.",
         links=[("Watch in the e-portfolio", "https://sites.google.com/view/iancecilscott/3-0-scores-sound-research/3-3-2-the-bow-as-instrument")]),
    dict(t="Recording for surround", y="2023–24", media=("img", "img/ortf.jpg", "A double ORTF microphone array in front of a harp"),
         q="How do you capture an ensemble so that it can be heard in surround?",
         m="Stereo and surround recording, with double ORTF arrays and Dolby mixes of the ensemble works.",
         o="Surround recordings for the doctoral portfolio.",
         links=[("Stereo recording and surround, in the e-portfolio", "https://sites.google.com/view/iancecilscott/2-0-technology/2-3-stereo-recording-and-surround")]),
]

STUDY_CSS = """
.stg{display:grid;grid-template-columns:1fr 1fr}
.stu{display:flex;flex-direction:column;border-bottom:1px solid var(--line)}
.stu:nth-child(odd){border-right:1px solid var(--line)}
.stu .md{aspect-ratio:16/10;background:var(--low);border-bottom:1px solid var(--line);position:relative;overflow:hidden}
.stu .md>img{width:100%;height:100%;object-fit:cover;object-position:top;filter:grayscale(1)}
.stu .md .vid{position:absolute;inset:0;border:0;aspect-ratio:auto}
.stu .md .vid .vt{position:absolute;left:20px;top:18px;right:20px;color:#fff;font:700 26px/30px var(--disp);letter-spacing:-.5px}
.stu .md .nomedia{position:absolute;inset:0;display:grid;place-items:center;text-align:center;padding:24px;background:repeating-linear-gradient(135deg,transparent 0 9px,var(--line) 9px 10px)}
.stu .md .nomedia span{background:var(--bg);padding:8px 12px;border:1px solid var(--line)}
.stu .tx{padding:22px 24px 26px;display:flex;flex-direction:column;gap:12px}
.stu h3{font:600 22px/28px var(--disp);letter-spacing:-.3px;margin:0}
.stu dl{margin:0;display:grid;grid-template-columns:6.2em minmax(0,1fr);gap:8px 12px;font-size:14px;line-height:21px}
.stu dt{font:400 11px/21px var(--mono);letter-spacing:.6px;text-transform:uppercase;color:var(--ink2)}
.stu dd{margin:0}
.stu .lk{display:flex;flex-wrap:wrap;gap:8px 20px;margin-top:4px}
@media(max-width:760px){.stg{grid-template-columns:1fr}.stu:nth-child(odd){border-right:0}.stu .tx{padding:20px}}
"""
RESEARCH_CSS = RESEARCH_CSS + STUDY_CSS


def _study_media(md, title):
    if md[0] == "img":
        return f'<img src="{md[1]}" alt="{E(md[2])}" loading="lazy">'
    if md[0] == "drive":
        _, fid, kind, poster = md
        pimg = f'<img src="{poster}" alt="" loading="lazy">' if poster else f'<span class="vt">{E(title)}</span>'
        return (f'<div class="vid" data-title="{E(title)}" data-video="https://drive.google.com/file/d/{fid}/preview">{pimg}'
                f'<button class="pl" type="button" aria-label="Play {E(title)}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l10.5-6.5z"/></svg></button>'
                f'<div class="bar"><span class="mono">{"Audio" if kind == "audio" else "Video"}</span><a class="mono" href="https://drive.google.com/file/d/{fid}/view" target="_blank" rel="noopener">Open in Google Drive ↗</a></div></div>')
    return f'<div class="nomedia"><span class="mono">{E(md[1])}</span></div>'


def _studies_html():
    out = []
    for n, st in enumerate(STUDIES, 1):
        links = "".join(f'<a class="more" href="{h}"{" target=_blank rel=noopener" if h.startswith("http") else ""}>{E(l)} {AR}</a>' for l, h in st["links"])
        out.append(f'''<article class="stu"><div class="md">{_study_media(st["media"], st["t"])}</div>
 <div class="tx"><span class="mono">Study {n:02d} · {E(st["y"])}</span><h3>{E(st["t"])}</h3>
 <dl><dt>Question</dt><dd>{E(st["q"])}</dd><dt>Method</dt><dd>{E(st["m"])}</dd><dt>Outcome</dt><dd>{E(st["o"])}</dd></dl>
 <div class="lk">{links}</div></div></article>''')
    return '<div class="stg">' + "".join(out) + "</div>"


# ---------------------------------------------------------------- the 16.1 room in 3D (Research, section "spatial")
# Room and works live in spatial.json: add a work there (instruments with id, name, family, position in metres,
# optional "audio" = binaural mp3, optional "rotate" = 13-channel Opus from which the sound turns with the room,
# made by the rotation-basis script described in claude/studio-3d-repertorio-piano.md) and set "ready": true to show it. The drawing is done by assets/spatial.js.
SPATIAL = json.loads((ROOT / "spatial.json").read_text())
SPATIAL_CSS = """
.spx .sc{background:var(--lowest)}
.spx-stage{position:relative;border-bottom:1px solid var(--line)}
.spx-canvas{display:none;width:100%;height:min(64vh,620px);min-height:380px;outline:none;cursor:grab}
.spx-canvas:active{cursor:grabbing}
.spx-canvas:focus-visible{outline:2px solid var(--prim);outline-offset:-3px}
.spx-on .spx-canvas{display:block}.spx-on .spx-fb{display:none}
.spx-fb{display:block;width:100%;height:auto}
.spx-tools{position:absolute;left:16px;bottom:16px;display:none;gap:6px;flex-wrap:wrap}
.spx-on .spx-tools,.spx-on .spx-hint{display:flex}
.spx-tools button{min-height:36px;min-width:36px;padding:0 12px;border:1px solid var(--line);background:var(--bg);color:var(--ink);font:500 11px/16px var(--mono);letter-spacing:.6px;text-transform:uppercase;cursor:pointer}
.spx-tools button:hover{border-color:var(--outline)}
.spx-tools button[aria-pressed=true]{background:var(--prim);color:var(--onprim);border-color:var(--prim)}
.spx-hint{display:none;position:absolute;right:16px;top:14px;pointer-events:none}
.spx-info{padding:28px 32px 32px;display:flex;flex-direction:column;gap:12px}
.spx-info h3{font:600 26px/30px var(--disp);letter-spacing:-.4px;margin:0;text-wrap:balance}
.spx-text{margin:0;max-width:62ch;color:var(--ink2)}
.spx-audio{display:flex;flex-direction:column;gap:8px}.spx-audio[hidden]{display:none}.spx-audio audio{width:100%;max-width:560px}
.spx-turn{display:flex;align-items:center;gap:12px;max-width:560px}.spx-turn-play{flex:none;width:40px;height:40px;border:1px solid var(--accent);border-radius:50%;background:none;color:var(--accent);font-size:14px;cursor:pointer}.spx-turn-play:hover{background:var(--accent);color:var(--bg,#fff)}
.spx-turn-bar{flex:1;accent-color:var(--accent);min-width:0}.spx-turn-time{flex:none;font-size:12px;color:var(--ink2)}.spx-turn-state{font-size:11px;color:var(--ink2);min-height:1em}
.spx-legend{display:flex;flex-wrap:wrap;gap:8px 18px;list-style:none;padding:0;margin:4px 0 0;font:400 12px/16px var(--mono);letter-spacing:.6px;text-transform:uppercase;color:var(--ink2)}
.gl{display:inline-block;width:10px;height:10px;margin-right:7px;vertical-align:-1px;box-sizing:border-box}
.gl{border-radius:50%}.gl.strings{background:#D85A30}.gl.woodwinds{background:#1D9E75}.gl.brass{background:#BA7517}.gl.percussion{background:#7F77DD}.gl.voice{background:#D4537E}.gl.harp{background:#A8652E}.gl.speaker{background:#5E5E5E;border-radius:0}.gl.seat{background:#8C857B;border-radius:0}
.spx-note,.spx-src{margin:0;font-size:13px;line-height:20px;color:var(--ink2)}
.spx-src a{color:inherit;text-decoration:underline;text-underline-offset:2px}
.spx-ambix{margin:0;font-size:12px;line-height:18px;letter-spacing:.4px;color:var(--ink2)}.spx-ambix[hidden]{display:none}.spx-ambix a{color:var(--ink);text-decoration:underline;text-underline-offset:2px}
.spx-photo{margin:4px 0 0;max-width:560px}.spx-photo[hidden]{display:none}.spx-photo img{display:block;width:100%;height:auto;filter:grayscale(1);transition:filter .3s}.spx-photo:hover img{filter:none}.spx-photo figcaption{margin-top:6px;font-size:11px;color:var(--ink2)}
.spx-tbl summary{cursor:pointer;font:600 13px/18px var(--body);letter-spacing:1.6px;text-transform:uppercase;padding:6px 0}
.spx-tbl table{width:100%;max-width:560px;border-collapse:collapse;font-size:14px;line-height:20px;margin-top:8px}
.spx-tbl th,.spx-tbl td{text-align:left;padding:6px 12px 6px 0;border-bottom:1px solid var(--line)}
.spx-tbl th{font:400 12px/16px var(--mono);letter-spacing:.6px;text-transform:uppercase;color:var(--ink2)}
.spx-list{display:flex;flex-direction:column;width:100%;margin-top:14px;border-top:1px solid var(--line)}
.spx-list button{all:unset;box-sizing:border-box;cursor:pointer;display:flex;flex-direction:column;gap:2px;padding:12px 0 12px 22px;border-bottom:1px solid var(--line);position:relative}
.spx-list button b{font:600 16px/21px var(--disp)}
.spx-list button::before{content:"";position:absolute;left:0;top:18px;width:9px;height:9px;border:1px solid var(--outline)}
.spx-list button[aria-pressed=true]::before{background:var(--accent);border-color:var(--accent)}
.spx-list button[data-audio]::before{top:17px;width:0;height:0;border:none;border-left:11px solid var(--outline);border-top:7px solid transparent;border-bottom:7px solid transparent;background:none}
.spx-list button[data-audio][aria-pressed=true]::before,.spx-list button[data-audio]:hover::before{border-left-color:var(--accent);background:none}
.spx-list button[data-audio][data-playing]::before{top:18px;width:4px;height:13px;border:none;border-left:4px solid var(--accent);border-right:4px solid var(--accent);background:none}
.spx-list button[aria-pressed=true] b,.spx-list button:hover b{color:var(--red)}
.spx-list button:focus-visible{outline:2px solid var(--prim);outline-offset:2px}
.spx .facts2{display:grid;grid-template-columns:auto 1fr;gap:6px 14px;margin:14px 0 0;font-size:14px;line-height:20px;width:100%}
.spx .facts2 dd{margin:0}
.spx .k{font:400 12px/16px var(--mono);letter-spacing:.6px;text-transform:uppercase;color:var(--ink2)}
@media(max-width:760px){.spx .facts2{grid-template-columns:1fr;gap:2px}.spx .facts2 dd{margin-bottom:8px}.spx-canvas{height:420px;min-height:0}.spx-info{padding:20px}.spx-tools{left:10px;bottom:10px}.spx-hint{right:10px;top:10px}}
"""

def spatial_html():
    room = SPATIAL["room"]
    ready = [p for p in SPATIAL["presets"] if p.get("ready")]
    first = ready[0]
    buttons = "".join(f'<button type="button" data-id="{E(p["id"])}"{' data-audio' if p.get("audio") else ''} aria-pressed="{"true" if p is first else "false"}">'
                      f'<b>{E(p["title"])}</b><span class="k">{E(p.get("sub", ""))}</span></button>' for p in ready)
    sn_extra = f'''<p class="what">The Black Box Theatre at TU Dublin with the sixteen-loudspeaker system installed for this research, and the Concert Hall of the same building for the spatial recordings. Choose a work to see the room and where each player sits.</p>
 <p class="what spx-hp"><span class="mono">Headphones required for the full experience</span><br>The recordings are binaural: the sound surrounds you only in headphones, and it turns with the room as you drag it.</p>
 <div class="spx-list" role="group" aria-label="Works">{buttons}</div>
 <dl class="facts2"><dt class="k">System</dt><dd>16.1: sixteen Genelec 8020D and a 7040A subwoofer</dd>
 <dt class="k">Layout</dt><dd>Speaker 1 front centre, odd numbers on the left, even on the right, 16 at the rear</dd>
 <dt class="k">With</dt><dd>Prof. Gráinne Mulvey; technical support Eamon Fox</dd></dl>'''
    rows = "".join(f'<tr><td>{E(i["name"])}</td><td>{E(i["family"])}</td><td></td></tr>' for i in first["instruments"])
    data = json.dumps(SPATIAL, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    inner = f'''<div class="spx-stage">
  <canvas class="spx-canvas" tabindex="0" role="img" aria-label="Interactive 3D model of the room used by the selected work: the Black Box Theatre with sixteen loudspeakers around the audience, or the Concert Hall with the players around the microphones. Arrow keys turn the room, plus and minus zoom."></canvas>
  <img class="spx-fb" src="img/legend-plan.jpg" alt="Stage plan of I Am Legend: orchestra and sixteen loudspeakers around the audience" loading="lazy">
  <span class="mono spx-hint">Drag to turn</span>
  <div class="spx-tools"><button type="button" data-view="3d">3D</button><button type="button" data-view="top">Top</button><button type="button" data-view="side">Side</button><button type="button" data-view="inside" aria-label="Inside: look around from the listening point">Inside</button><button type="button" data-seating aria-pressed="false">Seating</button><button type="button" data-names aria-pressed="false">Names</button><button type="button" data-zoom="in" aria-label="Zoom in">+</button><button type="button" data-zoom="out" aria-label="Zoom out">−</button></div>
 </div>
 <div class="spx-info" aria-live="polite">
  <span class="mono">Now in the room</span>
  <h3 class="spx-title">{E(first["title"])}</h3>
  <p class="mono spx-sub">{E(first.get("sub", ""))} · {E(first.get("year", ""))}</p>
  <p class="spx-text">{E(first.get("text", ""))}</p>
  <div class="spx-audio" hidden></div>
  <ul class="spx-legend" aria-label="Legend"><li><span class="gl speaker" aria-hidden="true"></span>Loudspeakers</li><li><span class="gl strings" aria-hidden="true"></span>Strings</li><li><span class="gl woodwinds" aria-hidden="true"></span>Woodwinds</li><li><span class="gl brass" aria-hidden="true"></span>Brass</li><li><span class="gl percussion" aria-hidden="true"></span>Percussion</li><li><span class="gl voice" aria-hidden="true"></span>Voice</li><li><span class="gl harp" aria-hidden="true"></span>Harp</li><li><span class="gl seat" aria-hidden="true"></span>Seating</li></ul>
  <details class="spx-tbl"><summary>Players and loudspeakers</summary><table><thead><tr><th scope="col">Instrument</th><th scope="col">Family</th><th scope="col">Nearest speaker</th></tr></thead><tbody class="spx-rows">{rows}</tbody></table></details>
  <p class="spx-note">{E(room.get("note", ""))}</p>
  <p class="mono spx-src">{E(first.get("source", ""))}</p>
 </div>
 <script type="application/json" id="spx-data">{data}</script>
 <script src="assets/vendor/three.r128.min.js" defer></script>
 <script src="assets/vendor/OrbitControls.r128.js" defer></script>
 <script src="assets/spatial-rotate.js?v={SPX_VER}" defer></script>
 <script src="assets/spatial.js?v={SPX_VER}" defer></script>'''
    return sn_extra, inner

# ---------------------------------------------------------------- the playable room on Home
# The Home picture of the room turns into the real 3D room when "Play the room" is pressed. Nothing heavy
# (three.js, the room data, the audio) loads before that press. The full room stays at research.html#spatial.
HOME_ROOM_SHORT = {"mahler-1": "Mahler 1", "mozart-don-giovanni": "Don Giovanni", "beethoven-7": "Beethoven 7"}
HOME_ROOM_CSS = """
.hero .plate{position:relative}
.room-play{position:absolute;left:16px;bottom:16px;z-index:2;display:inline-flex;align-items:center;gap:10px;min-height:44px;padding:0 18px;border:1px solid var(--prim);background:var(--prim);color:var(--onprim);font:600 13px/18px var(--body);letter-spacing:.8px;text-transform:uppercase;cursor:pointer;transition:background .12s}
.room-play:hover{background:var(--accent);border-color:var(--accent)}.room-play[hidden]{display:none}.room-play:disabled{cursor:progress;opacity:.85}
.room-play small{font:400 11px/16px var(--mono);letter-spacing:.6px;text-transform:none;opacity:.85}
.hero [data-spx] .spx-stage{height:100%;border:0}
.hero [data-spx] .spx-canvas{height:100%;min-height:0}
.hero [data-spx] .spx-tools{left:12px;bottom:12px}.hero [data-spx] .spx-hint{right:12px;top:10px}
.room-ui{display:flex;flex-direction:column;gap:10px}.room-ui[hidden]{display:none}
.room-ui .spx-list{flex-direction:row;flex-wrap:wrap;gap:6px;margin:0;border:0}
.room-ui .spx-list button{padding:7px 12px 7px 28px;border:1px solid var(--line);background:var(--bg)}
.room-ui .spx-list button::before{left:11px;top:12px}.room-ui .spx-list button[data-audio]::before{top:11px}.room-ui .spx-list button[data-audio][data-playing]::before{top:12px;height:11px}
.room-ui .spx-list button b{font:600 14px/18px var(--disp)}
.room-ui .spx-list button[aria-pressed=true]{border-color:var(--accent)}
.room-ui .spx-audio>.mono{display:none}
.room-ui .spx-ambix,.room-ui .spx-photo{display:none!important}
.room-ui .spx-warn{margin:0;font-size:11px;color:var(--ink2)}
.room-ui .row1{border:0;padding:0;gap:16px;flex-wrap:wrap}
@media(max-width:760px){.hero [data-spx] .plate{height:320px}.hero [data-spx] .spx-hint{display:none!important}
.room-ui .spx-list{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;-webkit-overflow-scrolling:touch;margin:0 -20px;padding:0 20px;scroll-padding:0 20px}
.room-ui .spx-list::-webkit-scrollbar{display:none}.room-ui .spx-list button{flex:none;white-space:nowrap}
.room-ui .row1>.mono{display:none}}
"""
ROOM_TPL = """<template id="room-tpl"><div class="spx-stage">
  <canvas class="spx-canvas" tabindex="0" role="img" aria-label="Interactive 3D model of the room used by the selected work. Drag, or use the arrow keys, to turn it: in headphones the sound turns with it."></canvas>
  <span class="mono spx-hint">Drag to turn</span>
  <div class="spx-tools"><button type="button" data-view="3d">3D</button><button type="button" data-view="top">Top</button><button type="button" data-view="inside" aria-label="Inside: look around from the listening point">Inside</button></div>
 </div></template>"""
def home_room_html():
    ready = [p for p in SPATIAL["presets"] if p.get("ready")]
    first = ready[0]
    buttons = "".join(f'<button type="button" data-id="{E(p["id"])}"{" data-audio" if p.get("audio") else ""} aria-pressed="{"true" if p is first else "false"}" aria-label="{E(p["title"])}"><b>{E(p.get("short") or HOME_ROOM_SHORT.get(p["id"]) or p["title"])}</b></button>' for p in ready)
    ui = f"""<div class="room-ui" hidden>
    <div class="spx-list" role="group" aria-label="Choose a work to hear in the room">{buttons}</div>
    <div class="spx-audio" hidden></div>
    <div class="row1"><span class="mono">Headphones on · drag the room, the sound turns with it</span><a class="more" href="research.html#spatial">Full room &amp; notes <svg class="ar" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17L17 7M9 7h8v8"/></svg></a></div>
   </div>"""
    return ROOM_TPL, ui

def build_research():
    pf = []
    for no, title, url, items in PORTFOLIO:
        lis = []
        for n, t, h in items:
            name = f'<a href="{h}">{E(t)}</a>' if h else E(t)
            lis.append(f'<li><span class="mono">{n}</span><span>{name}</span></li>')
        pf.append(f'<div><span class="mono">{no}</span><h3>{E(title)}</h3><ul>{"".join(lis)}</ul>'
                  f'<a class="more go" href="{url}" target="_blank" rel="noopener">In the e-portfolio {AR}</a></div>')
    thesis = f"""<div class="thx"><h3>Sculpting sound through space and tempo</h3>
  <p>This practice-based PhD explores immersive spatial audio as a compositional strategy. Through original compositions, technical experimentation and applied studies in theatre and film, the thesis proposes a hybrid model that links traditional orchestration with contemporary spatial-audio practice.</p>
  <div class="acts"><a class="btn p" href="{THESIS}" target="_blank" rel="noopener">Read the thesis {AR}</a><a class="btn" href="{EPORT}" target="_blank" rel="noopener">Doctoral e-portfolio</a></div>
  <dl class="facts">
  <dt class="mono">Institution</dt><dd>Technological University Dublin</dd>
  <dt class="mono">Project</dt><dd><i>3D Orchestration: Immersive Analogue Composition Applied to Theatre and Visual Media</i></dd>
  <dt class="mono">Funding</dt><dd>Irish Research Council, Government of Ireland Postgraduate Scholarship, 2021 scheme (2021–2025)</dd>
  <dt class="mono">Viva</dt><dd>Passed, November 2025</dd>
  <dt class="mono">Conferred</dt><dd>30 October 2026</dd>
 </dl></div>"""
    spx_extra, spx_inner = spatial_html()
    body = f"""<main id="research">
<section><div class="c"><div class="cell mast">
 <div class="l"><div class="row1"><span class="mono">Archive / doctoral research</span><span class="plus" aria-hidden="true">+</span></div>
  <h1>Research</h1>
  <p>Practice-based research on immersive spatial audio as a compositional strategy: composing for space, building the tools to do it, and testing them in the concert hall, the theatre and on screen.</p></div>
 <div class="r"><div><span class="mono">Doctorate</span><b>PhD in music composition, TU Dublin</b></div>
  <div class="stats"><div><span class="mono">Funding</span><span>Irish Research Council</span></div><div><span class="mono">Conferred</span><span>October 2026</span></div></div></div>
</div></div></section>
{_stk(1, "Doctoral thesis", "The thesis", thesis, sid="thesis")}
{_stk(2, "Spatial study", "The 16.1 room", spx_inner, spx_extra, "spatial").replace('class="stk"', 'class="stk spx"', 1)}
{_stk(3, "Portfolio of works", "The doctoral portfolio", '<div class="pfg">' + "".join(pf) + '</div>', f'<a class="more" href="{EPORT}" target="_blank" rel="noopener">Full e-portfolio {AR}</a>', "portfolio")}
{_stk(4, "Research studies", "Studies", _studies_html(), '<p style="margin:10px 0 0;color:var(--ink2);font-size:14px;line-height:21px;max-width:34ch">Short notebooks from the doctorate: a question, a method, and the work that came out of it.</p>', "studies")}
{_stk(5, "Publications &amp; conferences", "Papers &amp; dissemination", '<div class="cat">' + _rows([PODROW] + PUBS) + '</div>', f'<a class="more" href="podcast.html">ScientificHi-Fi podcast {AR}</a>', "publications")}
{_stk(6, "Tools &amp; infrastructure", "Software and systems", '<div class="cat">' + _rows(TOOLS) + '</div>', f'<a class="more" href="lab.html">Go to the Open Lab {AR}</a>', "software")}
{_stk(7, "Teaching &amp; supervision", "Teaching", '<div class="cat">' + _rows([(y, t, d, "") for y, t, d in TEACH]) + '</div>', sid="teaching")}
</main>
"""
    page("research.html", "research", "Research — Ian Cecil Scott",
         "Research of composer Ian Cecil Scott: doctoral thesis on immersive spatial audio, portfolio of works, publications, open-source tools and teaching.",
         RESEARCH_CSS + SPATIAL_CSS, body)



# ---------------------------------------------------------------- research by lines (PREVIEW, not linked in the menu)
# research-preview.html shows the research organised by lines; each study with enough material gets its own page
# (STUDY_PAGES, written as study-<slug>.html). Text marked with todo("...") is a placeholder to replace with the thesis.
PREVIEW = {"research-preview.html"}  # kept out of the sitemap and of search engines while in preview

def todo(t):
    return f'<p class="todo"><span class="mono">To add from the thesis</span>{E(t)}</p>'

LINES = [
    dict(id="spatial", name="Spatial & immersive composition",
         q="How can the position and the movement of sound in a room become part of the composition?",
         studies=[("The 16.1 room: what it showed", "research.html#room-results", "2023–26"), ("Hybrid recording", "hybrid-recording.html", "2023–24"),
                  ("3D Orchestration in virtual reality", "lab.html#3d-orchestration", "2023–26"), ("Scoring in 3D: I Am Legend", "i-am-legend-scoring-in-3d.html", "2023–25"),
                  ("Theatre in 3D: A Portrait of the Artist as a Young Man", "a-portrait-of-the-artist-as-a-young-man.html#research", "2023")],
         works=[("A Portrait of the Artist as a Young Man", "a-portrait-of-the-artist-as-a-young-man.html"), ("I Am Legend", "i-am-legend-scoring-in-3d.html"), ("Interference", "interference.html")]),
    dict(id="instruments", name="Instruments & extended techniques",
         q="What new sounds can familiar instruments make, and how can a player learn them?",
         studies=[("The bowed guitar", "studio-n1.html#research", "2022–25"), ("Multiphonics", "interference.html#research", "2023"), ("Playing a sound backwards", "reverso.html#research", "2024")],
         works=[("Studio N.1", "studio-n1.html"), ("Interference", "interference.html"), ("Reverso", "reverso.html")]),
    dict(id="score", name="The score as interface",
         q="How can a score show where the sound is, teach an unfamiliar sound, or move with the music?",
         studies=[("The interactive score", "interference.html#research", "2023"), ("The immersive score layout", "interference.html#research", "2023–25"),
                  ("Zapping and the video score", "zapping.html#research", "2022–23")],
         works=[("Interference", "interference.html"), ("Zapping", "zapping.html"), ("I Am Legend", "i-am-legend-scoring-in-3d.html")]),
    dict(id="systems", name="Systems & stochastic composition",
         q="Can natural processes and mathematical systems generate musical structure?",
         studies=[("Waves as a stochastic generator", "all-day-i-hear-the-noise-of-waters.html#research", "2021"),
                  ("A storm as a generator: masses of sound in fourths", "grey-light.html#research", "2022–23"),
                  ("Pitch-class sets: vector integrity and redundancy", "lab.html#pcs-matrix", "2023–26"),
                  ("Beat frequencies and acoustic interference", "lab.html#beat-frequency", "2025")],
         works=[("All Day I Hear the Noise of Waters", "all-day-i-hear-the-noise-of-waters.html"), ("Grey Light", "grey-light.html"), ("Interference", "interference.html")]),
]

STUDY_PAGES = [
    dict(slug="waves", line="systems", title="Waves as a stochastic generator", years="2021–22", chapter="3.4.3",
         q="Can the motion of the sea become musical structure?",
         work=("All Day I Hear the Noise of Waters", "all-day-i-hear-the-noise-of-waters.html", "img/ad-hero.jpg",
               "Soprano and piano, 2021 · Elizabeth Hilliard, soprano; David Bremner, piano · TU Dublin, April 2021"),
         secs=[
            ("The idea", "Sea and score",
             '<p>A setting of James Joyce’s poem from <i>Chamber Music</i> (1907). In the piano, the sea never stops: endless, random waves, first calm, then ferocious, then calm again.</p>'
             '<p>Instead of imitating the sea by ear, recordings of real waves were translated into musical structure. Natural motion becomes a stochastic generator: it decides the shape, the density and the return of the patterns.</p>'
             + todo("Why the sea, and why a stochastic process rather than a fixed pattern: the research question in the thesis words.")),
            ("From the sea to the score", "The recordings",
             '<div class="sv">' + '<div class="vid" data-title="Waves as a stochastic generator" data-video="https://drive.google.com/file/d/1JclSZgE9WTm0IxyvlFecKO2OlWfoFgZV/preview"><img src="img/ad-p04.jpg" alt="" loading="lazy">'
             '<button class="pl" type="button" aria-label="Play the study video"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l10.5-6.5z"/></svg></button>'
             '<div class="bar"><span class="mono">Video · the study</span><a class="mono" href="https://drive.google.com/file/d/1JclSZgE9WTm0IxyvlFecKO2OlWfoFgZV/view" target="_blank" rel="noopener">Open in Google Drive ↗</a></div></div></div>'
             + todo("How the wave recordings were made and read: what was measured (timing, height, direction) and how each value became pitch, rhythm or register.")),
            ("Writing a wave", "On the page",
             '<p>The piano patterns spread from a centre like a drop falling in a pond, and come back as a wave. Part of the writing is graphic: the shape of the notes on the page follows the shape of the water.</p>'
             '<div class="figs">'
             '<figure><a href="img/ad-p03.jpg" target="_blank"><img src="img/ad-p03.jpg" alt="Score page: the pattern cells of the piano and the voice" loading="lazy"></a><figcaption class="mono">Pattern cells</figcaption></figure>'
             '<figure><a href="img/ad-p04.jpg" target="_blank"><img src="img/ad-p04.jpg" alt="Score page: how the waves are written" loading="lazy"></a><figcaption class="mono">How a wave is written</figcaption></figure>'
             '<figure><a href="img/ad-p09.jpg" target="_blank"><img src="img/ad-p09.jpg" alt="Score page: arpeggio waves in the piano" loading="lazy"></a><figcaption class="mono">Waves in the piano</figcaption></figure></div>'),
            ("The eye and the hand", "References",
             '<p>The shape of music on the page is not only a way of writing it down: it can carry the movement itself.</p>'
             + todo("The reference to Yo Tomita’s research on the movement of Bach’s handwritten scores, with the exact citation and the quotation used in the thesis.")
             + '<ul class="refs"><li>Joyce, J. (1907). <i>Chamber Music</i>. London: Elkin Mathews.</li><li>Scott, I. C. (2026). <i>Sculpting sound through space and tempo</i>. PhD thesis, Technological University Dublin, section 3.4.3.</li></ul>'),
         ]),
]

PREVIEW_CSS = """
.todo{margin:0;padding:14px 16px;border:1px dashed var(--accent);background:color-mix(in srgb,var(--accent) 6%,transparent);font-size:14px;line-height:21px;color:var(--ink2);display:flex;flex-direction:column;gap:4px;max-width:62ch}
.todo .mono{color:var(--red)}
#study .sc,#research .nb{min-height:0}
#study .sc{min-height:0}
.pvn{padding:12px 32px;border-bottom:1px solid var(--line);background:var(--prim);color:var(--onprim);font:500 12px/16px var(--mono);letter-spacing:.6px;text-transform:uppercase}
.lines{display:grid;grid-template-columns:1fr 1fr}
.ln{padding:28px 32px 32px;display:flex;flex-direction:column;gap:14px;border-bottom:1px solid var(--line);scroll-margin-top:64px}
.ln:nth-child(odd){border-right:1px solid var(--line)}
.ln h3{font:700 30px/34px var(--disp);letter-spacing:-.7px;margin:0;text-wrap:balance}
.ln>p{margin:0;font-size:16px;line-height:24px;color:var(--ink2);max-width:52ch}
.ln ul{list-style:none;margin:0;padding:0;border-top:1px solid var(--prim)}
.ln li{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:12px;align-items:baseline;padding:10px 0;border-bottom:1px solid var(--line);font-size:15px;line-height:21px}
.ln li a{font-weight:600;text-decoration:underline;text-underline-offset:3px}.ln li a:hover{color:var(--red)}
.ln li .soon{color:var(--ink2)}
.ln .wk{display:flex;flex-wrap:wrap;gap:8px 16px;font-size:14px}
.ln .wk a{text-decoration:underline;text-underline-offset:3px}
.nb .rw{display:grid;grid-template-columns:7em minmax(0,1fr) 10em;gap:24px;align-items:baseline;padding:16px 32px;border-bottom:1px solid var(--line)}
.nb h3{font:600 18px/24px var(--disp);margin:0}.nb a h3{text-decoration:underline;text-underline-offset:3px}
.nb .mono+.mono{justify-self:end;color:var(--ink2)}
.sp{padding:32px;display:flex;flex-direction:column;gap:20px}
.sp p{margin:0;font-size:17px;line-height:27px;max-width:62ch}
.sv .vid{aspect-ratio:16/9;border:1px solid var(--line)}
.figs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.figs figure{margin:0;display:flex;flex-direction:column;gap:8px}
.figs img{width:100%;aspect-ratio:3/4;object-fit:contain;background:#fff;border:1px solid var(--line);filter:grayscale(1);transition:filter .24s}
.figs a:hover img{filter:none}
.refs{margin:0;padding:0 0 0 1.2em;font-size:14px;line-height:22px;color:var(--ink2);display:flex;flex-direction:column;gap:6px;max-width:66ch}
.wcard{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);border-top:1px solid var(--line)}
.wcard .im{min-height:260px;background:var(--low);overflow:hidden}.wcard .im img{width:100%;height:100%;object-fit:cover;filter:grayscale(1)}
.wcard .tx{padding:28px 32px;display:flex;flex-direction:column;gap:12px;justify-content:center}
.wcard h3{font:700 30px/34px var(--disp);letter-spacing:-.6px;margin:0}
.spn{display:flex;justify-content:space-between;gap:16px;padding:24px 32px;border-top:1px solid var(--line)}
@media(max-width:1000px){.lines{grid-template-columns:1fr}.ln:nth-child(odd){border-right:0}}
@media(max-width:760px){.ln,.sp,.wcard .tx,.spn{padding:24px 20px}.pvn{padding:12px 20px}.figs{grid-template-columns:1fr 1fr}.nb .rw{grid-template-columns:1fr;gap:4px;padding:14px 20px}.nb .mono+.mono{justify-self:start}.wcard{grid-template-columns:1fr}.wcard .im{min-height:200px}}
"""

PV_NOTE = '<div class="pvn">Preview — a proposal for the new Research section, not yet in the menu</div>'
ROBOTS = '<meta name="robots" content="noindex">\n'


def build_study_pages():
    for s in STUDY_PAGES:
        L = next(l for l in LINES if l["id"] == s["line"])
        secs = "".join(_stk(k, E(lab), E(t), f'<div class="sp">{html}</div>') for k, (lab, t, html) in enumerate(s["secs"], 1))
        wt, wh, wimg, wmeta = s["work"]
        body = f"""<main id="study">
<section><div class="c"><div class="cell">{PV_NOTE}<div class="mast">
 <div class="l"><div class="row1"><span class="mono"><a href="research-preview.html">Research</a> / <a href="research-preview.html#{L['id']}">{E(L['name'])}</a></span><span class="plus" aria-hidden="true">+</span></div>
  <h1>{E(s['title'])}</h1>
  <p>{E(s['q'])}</p></div>
 <div class="r"><div><span class="mono">Heard in</span><b><a href="{wh}">{E(wt)}</a></b></div>
  <div class="stats"><div><span class="mono">Years</span><span>{E(s['years'])}</span></div><div><span class="mono">Thesis</span><span>Section {E(s['chapter'])}</span></div></div></div>
</div></div></div></section>
{secs}
<section><div class="c"><div class="cell"><div class="wcard"><div class="im"><img src="{wimg}" alt="" loading="lazy"></div>
 <div class="tx"><span class="mono">Where it went</span><h3>{E(wt)}</h3><p style="margin:0;color:var(--ink2)">{E(wmeta)}</p>
 <div><a class="btn p" href="{wh}">Score and performance {AR}</a></div></div></div>
 <div class="spn"><a class="more" href="research-preview.html#{L['id']}">← {E(L['name'])}</a><a class="more" href="research-preview.html">All research {AR}</a></div></div></div></section>
</main>
"""
        fname = f"study-{s['slug']}.html"
        PREVIEW.add(fname)
        page(fname, "research", f"{s['title']} — Research — Ian Cecil Scott", s["q"], RESEARCH_CSS + PREVIEW_CSS, body, ROBOTS)


def build_research_preview():
    cards = []
    for n, L in enumerate(LINES, 1):
        lis = "".join(f'<li>{f"<a href={chr(34)}{h}{chr(34)}>{E(t)}</a>" if h else f"<span class={chr(34)}soon{chr(34)}>{E(t)}</span>"}<span class="mono">{E(y) if y else ("page" if h else "")}</span></li>' for t, h, y in L["studies"])
        wk = " ".join(f'<a href="{h}">{E(t)}</a>' for t, h in L["works"])
        cards.append(f'<article class="ln" id="line-{L["id"]}"><span class="mono">Line {n:02d}</span><h3>{E(L["name"])}</h3><p>{E(L["q"])}</p>'
                     f'<ul aria-label="Studies">{lis}</ul><div class="wk"><span class="mono">Works</span>{wk}</div></article>')
    log = [(y, t, h, L["name"]) for L in LINES for t, h, y in L["studies"] if y]
    log.sort(key=lambda r: r[0][-4:] if r[0][-4:].isdigit() else r[0][:4], reverse=True)
    nb = "".join(f'<div class="rw"><span class="mono">{E(y)}</span>{f"<a href={chr(34)}{h}{chr(34)}><h3>{E(t)}</h3></a>" if h else f"<h3>{E(t)}</h3>"}<span class="mono">{E(ln)}</span></div>' for y, t, h, ln in log)
    thesis = f"""<div class="thx"><h3>Sculpting sound through space and tempo</h3>
  <p>This practice-based PhD explores immersive spatial audio as a compositional strategy. Through original compositions, technical experimentation and applied studies in theatre and film, the thesis proposes a hybrid model that links traditional orchestration with contemporary spatial-audio practice.</p>
  <div class="acts"><a class="btn p" href="{THESIS}" target="_blank" rel="noopener">Read the thesis {AR}</a><a class="btn" href="{EPORT}" target="_blank" rel="noopener">Doctoral e-portfolio</a></div>
  <dl class="facts"><dt class="mono">Institution</dt><dd>Technological University Dublin</dd><dt class="mono">Funding</dt><dd>Irish Research Council, 2021–2025</dd><dt class="mono">Conferred</dt><dd>30 October 2026</dd></dl></div>"""
    spx_extra, spx_inner = spatial_html()
    body = f"""<main id="research">
<section><div class="c"><div class="cell"><div class="mast">
 <div class="l"><div class="row1"><span class="mono">Research</span><span class="plus" aria-hidden="true">+</span></div>
  <h1>Research</h1>
  <p>Space as a compositional material. Four lines of practice-based research: composing for space, finding new sounds in familiar instruments, rethinking the score, and letting natural and mathematical systems shape the music.</p></div>
 <div class="r"><div><span class="mono">On this page</span><nav class="jmp" aria-label="On this page"><a href="#thesis">Thesis</a><a href="#publications">Publications</a><a href="#line-spatial">Four research lines</a><a href="#spatial">The 16.1 room &amp; results</a><a href="#notebook">Notebook</a><a href="#teaching">Teaching</a><a href="#software">Software</a></nav></div>
  <div class="stats"><div><span class="mono">Doctorate</span><span>PhD, TU Dublin</span></div><div><span class="mono">Since</span><span>2021</span></div></div></div>
</div></div></div></section>
{_stk(1, "Doctoral thesis", "The thesis", thesis, sid="thesis")}
{_stk(2, "Publications &amp; conferences", "Papers &amp; dissemination", '<div class="cat">' + _rows(PUBS) + '</div>', sid="publications")}
<section class="rs"><div class="c"><div class="cell"><div class="lines">{"".join(cards)}</div></div></div></section>
{_stk(3, "Spatial study", "The 16.1 room", spx_inner, spx_extra, "spatial").replace('class="stk"', 'class="stk spx"', 1)}
{room_results_html(4)}
{_stk(5, "Notebook", "Latest in the research", '<div class="nb">' + nb + '</div>', sid="notebook")}
{_stk(6, "Teaching &amp; supervision", "Teaching", TEACH_HTML, sid="teaching")}
{_stk(7, "Tools", "Software", '<div class="thx"><p>The instruments built during the research are open source and run in the browser: the pitch-class set matrix, the beat frequency calculator, 3D Orchestration and more.</p><div class="acts"><a class="btn p" href="lab.html">Go to the Open Lab {AR}</a></div></div>', sid="software")}
</main>
"""
    page("research.html", "research", "Research — Ian Cecil Scott",
         "Research of composer Ian Cecil Scott, organised by lines: spatial and immersive composition, instruments and extended techniques, the score as interface, systems and stochastic composition. PhD, TU Dublin.",
         RESEARCH_CSS + SPATIAL_CSS + PREVIEW_CSS + RSR_CSS + ROOM_CSS, body)

# ---------------------------------------------------------------- media (videos from the current iancecilscott.com/music page, credits from the CV)
def _yt(i): return ("yt", i)
def _dr(i): return ("drive", i)
def _vm(i): return ("vimeo", i)

# every unique video on the current music page, in page order; title only where known
VIDEOS = [
    (("mp4", "https://www.tcd.ie/Neuroscience/assets/images/TCIN-Long-Film.mp4"), "TCIN, Trinity College Institute of Neuroscience"),
    (("mp4", "https://www.ecoframes.net/wp-content/uploads/EcoFrames-SHOWREEL-1080p-with-25fps.mp4"), "EcoFrames, showreel"),
    (("mp4", "https://www.ecoframes.net/wp-content/uploads/solo-affitti-vacanze-ecoframes-commercial-sky.mp4"), "Solo Affitti Vacanze: commercial for Sky"),
    (("mp4", "https://www.ecoframes.net/wp-content/uploads/Sky-Arte-Firenze-Opera-del-Duomo-trailer.mp4"), "Sky Arte, Opera del Duomo, Florence: documentary trailer"),
    (("gone", "img/v-riflesso.jpg"), "Il Riflesso dell’Abisso, short film, dir. Matteo Giulio Pagliai (2015)"),
    (("gone", "img/v-lovers.jpg"), "Gli amanti / The Lovers, short film after Harold Pinter, dir. Matteo Giulio Pagliai (2015)"),
    (_yt("QfMr5dNZAvA"), "Paolo Rossi: Un campione è un sognatore che non si arrende mai"),
    (_dr("1vMxusXOHNhuE-L7wfJMRwbqq5Ns0O1C2"), ""), (_yt("Po4TaxEnlkg"), "Star Wars Costume Play, Jazwares"),
    (_dr("1_MCIEJ0Rk8kF5l_ygZHIizpBEhA_qxS_"), ""), (_yt("5YpJAzEmdKU"), "Marvel Costume Play, Jazwares"),
    (_dr("1V9OQ6RI7K4akvrAp797ZNdHE-wvP5JGr"), "Interference, Concorde Ensemble"),
    (_vm("289249741"), ""), (_vm("302313523"), ""), (_yt("zcGD4uFsvL8"), "Strawberry Overdrive, Magoo Sounds Good"),
    (_dr("1TPYFb1Ywg2XS6lHI7GjnOSXgUa2NU1K9"), ""), (_yt("0myBKJqsgTY"), ""), (_yt("CDSY4dI9oio"), "RIT, Rock in Tuscany, episode 8"),
] + [(_yt(i), "") for i in "ik8A0OqeYhA eH7hJVQVg-M Cl_hrNVhBPQ".split()] + [
    (_yt("LxGMjI4AJTg"), "One Trick Pony, Goliath"),
] + [(_yt(i), "") for i in "_kazN7IYaWQ E10KOBkImhI oaGDk-k4ztQ".split()] + [
    (_yt("KTF_NmDGPL8"), "Ciccio Pasticcio, Goliath"), (_yt("d10omwxVuEg"), ""),
    (_yt("fFbQpU_xXao"), "Crystal Jam Prehistory, Panini"), (_vm("564335077"), ""),
] + [(_yt(i), "") for i in ("y8PVODQXJ_g 2DJIHmjC7Kg wZepPLjk9Tg xeTtqLykRg8 U60axF48aNU qIQT6hPhehs QrzF50TsdWY "
                            "j3OpXlYmpoI Bp3JxWptNpM c7rPwW41kYc D9UKkMK4DoE QciR7d9PDZI").split()] + [
    (_dr("1ZzKHmb2ltPmdkbSVQDy6xNdATqX3LpJX"), ""),
] + [(_yt(i), "") for i in ("tgrm9Pg4pko _-fymtbsSyI ljPaejWdobA u72KXPpSf0U yb71uZnABJ4 PNkQEcJF0i0 1rMPLIcCi8k "
                            "nSQDaW0xkz4 vp8tXsgQFyQ DPhQ_dghZ58 7iGOc6Vaw0E IxCks_D7KGk Nd1DruyjT2Q OcqElRKjIvo n87IQwyenlg "
                            "CfLYdlm43o4 czxI__nFGpY pJw4v7sJZ7k").split()] + [
    (("fb", "379612662866818"), ""),
] + [(_yt(i), "") for i in ("wHQRDf4MbRM 8fVXp2YHEeQ VKI_2qMLk7w dhyGBxE4lHI vhZBg0qYMKE "
                            "t-lC4RS2gW4 6EaYwfEnwaA GZsCw9aO0kU OXs6FU_n9t4 miWrdUDL1Go t9057aA9lWM N4uwFLhUj4k fBgrtIM8218").split()] + [
    (("fb", "476167909687127"), ""),
] + [(_yt(i), "") for i in ("LuoqLuVSTKA 3eu11aofvMc").split()] + [
    (_vm("122116715"), ""),
] + [(_yt(i), "") for i in ("pctImMbXnL8 QinL4hQhgDs VzFemF42h3k CR4e7_7qbi8 gSGsh9EX3dc peiYUJ79bPk nWaiknHgaPA "
                            "kH9T8km45jY zOmkLnE4eZI QPjejCCLCqI WliMAvSsvMI").split()]


def vurl(src):
    k, i = src
    return {"yt": f"https://www.youtube.com/watch?v={i}", "drive": f"https://drive.google.com/file/d/{i}/view",
            "vimeo": f"https://vimeo.com/{i}", "mp4": i, "fb": f"https://www.facebook.com/watch/?v={i}"}[k]


def vembed(src):
    """Player URL for the in-page wall player ("" for plain video files, played with <video>)."""
    k, i = src
    return {"yt": f"https://www.youtube-nocookie.com/embed/{i}?autoplay=1&rel=0", "drive": f"https://drive.google.com/file/d/{i}/preview",
            "vimeo": f"https://player.vimeo.com/video/{i}?autoplay=1", "mp4": "",
            "fb": f"https://www.facebook.com/plugins/video.php?href=https%3A%2F%2Fwww.facebook.com%2Fwatch%2F%3Fv%3D{i}&show_text=false"}[k]


def vthumb(src):
    k, i = src
    return {"yt": f"https://i.ytimg.com/vi/{i}/hqdefault.jpg", "drive": f"https://drive.google.com/thumbnail?id={i}&sz=w640",
            "vimeo": f"https://vumbnail.com/{i}.jpg", "mp4": "", "fb": ""}[k]


SELECTED = [  # (video, title, client, kind, year)
    (_yt("QfMr5dNZAvA"), "Paolo Rossi: A Champion Is a Dreamer Who Never Gives Up", "Film in Tuscany for Sky", "Feature documentary", "2019"),
    (("mp4", "https://www.tcd.ie/Neuroscience/assets/images/TCIN-Long-Film.mp4"), "TCIN, Trinity College Dublin", "Trinity College Institute of Neuroscience", "Campaign film", "2021"),
    (_yt("Po4TaxEnlkg"), "Star Wars Costume Play", "Jazwares", "TV spot", "USA / UK"),
    (_yt("5YpJAzEmdKU"), "Marvel Costume Play", "Jazwares", "TV spot", "USA"),
    (_yt("CDSY4dI9oio"), "RIT, Rock in Tuscany", "Ecoframes Film & TV", "TV format, theme", "2015"),
    (_yt("zcGD4uFsvL8"), "Magoo Sounds Good", "Strawberry Overdrive", "Music video", "2017"),
    (_yt("fFbQpU_xXao"), "Crystal Jam, Prehistory", "Panini", "TV spot", "ITA / ENG"),
    (_yt("LxGMjI4AJTg"), "One Trick Pony", "Goliath", "TV spot", "ENG"),
    (_yt("KTF_NmDGPL8"), "Ciccio Pasticcio", "Goliath", "TV spot", "ITA"),
]

V = {"Paolo Rossi": _yt("QfMr5dNZAvA"), "TCIN": ("mp4", "https://www.tcd.ie/Neuroscience/assets/images/TCIN-Long-Film.mp4"),
     "Star Wars Costume Play": _yt("Po4TaxEnlkg"), "Marvel Costume Play": _yt("5YpJAzEmdKU"), "One Trick Pony": _yt("LxGMjI4AJTg"),
     "Ciccio Pasticcio": _yt("KTF_NmDGPL8"), "Crystal Jam (Pre-history series)": _yt("fFbQpU_xXao"),
     "RIT – Rock in Tuscany": _yt("CDSY4dI9oio"), "Strawberry Overdrive": _yt("zcGD4uFsvL8")}

FILMS = [
    ("Paolo Rossi: A Champion Is a Dreamer Who Never Gives Up", "Feature documentary · Film in Tuscany · dir. Gianluca Fellini, Michela Scolari", "2019"),
    ("Spring", "Re-score of an animated short · Score Relief 2021", "2021"),
    ("Mare di Grano", "Feature film · Fair Play Productions · theme song “Fantasia” · dir. Fabrizio Guarducci", "2018"),
    ("Nascita di un Museo", "Documentary for Sky Arte · Ecoframes Film & TV · dir. Andrea Poli", "2016"),
    ("One Less Breath", "Short film · Ecoframes Film & TV · dir. Andrea Poli", "2016"),
    ("Il Riflesso dell’Abisso", "Short film · Ecoframes Film & TV · dir. Matteo Giulio Pagliai", "2015"),
    ("Dr. Filippini", "Docufilm · Ecoframes Film & TV · dir. Matteo Giulio Pagliai", "2015"),
    ("The Lovers", "Short film · Ecoframes Film & TV · dir. Matteo Giulio Pagliai", "2015"),
    ("I Boschi del Calcione", "Short documentary · Centro Il Garage · dir. Mirco Sassoli", "2015"),
    ("The Yard", "Animated short · Scuola Internazionale Comics · dir. Domenico Migliorisi", "2014"),
    ("Perché non ridi", "Animated short · Scuola Internazionale Comics · dir. Giacomo Esposito Vivino", "2012"),
]
CAMPAIGNS = [
    ("TCIN", "Trinity College Institute of Neuroscience · author, composer, director", "2021"),
    ("Neuroscience Ireland", "Official campaign video · author, composer, director", "2021"),
    ("FoundCog", "Trinity College Dublin, Cusack Lab · author, composer, director", "2021"),
    ("Ferretti Singapore", "Ferretti Group · Pagliai Film Group", "2019"),
    ("Ferretti Yachts", "Ferretti Group · Pagliai Film Group", "2019"),
    ("Riva Yachts", "Riva · Pagliai Film Group", "2018"),
    ("Riva", "Official brand campaign · Pagliai Film Group", "2018"),
    ("Vetreria Etrusca", "The Branding Crew", "2017"),
    ("La nostra vacanza", "Solo Affitti Vacanze · Ecoframes", "2017"),
    ("Villa Monsoglio", "Ecoframes Film & TV", "2016"),
    ("Veneto Banca", "Ecoframes Film & TV", "2015"),
    ("Senzatomica", "Campaign partner of ICAN, Nobel Peace Prize 2017", "2015"),
]
SPOTS_RAW = """Monsterball|Diramix|ITA ENG
Influencer|Nice|ITA ENG
Frizzy|Panini|ITA
Star Wars Costume Play|Jazwares|ENG
Marvel Costume Play|Jazwares|USA
My Pal|VTech|ENG
Kidywatch|VTech|ENG
Ciccio Pasticcio|Goliath|ITA
Ninco logo jingle|Ninco|ESP
Educa logo jingle|Educa|ESP
Borras|Borras|ESP
Dumpster Diver|Goliath|ENG
One Trick Pony|Goliath|ENG
Sequence|Goliath|ENG ITA
Crystal Jam (History series)|Panini|ENG ITA
Dominator Savana|Panini|ITA
Bolidi Ruggenti|Panini|ITA
Borras logo jingle|Borras|ESP
Dogs|Panini|ITA
Crystal Jam (Pre-history series)|Panini|ENG ITA
Crystal Jam (Unicorn series)|Panini|ENG ITA
Whoopee Duck|Fuel for Fun|ENG
Johnny Oops|Bizak|ENG
Fashion Hair|Panini|ITA
Clip Phone|Idea Lab|ITA
Funky Snails|Joker|ENG
Puffy Slime|Idea Lab|ENG
I-Lulu’s|All in Fun|ENG
Dominator|Sbabam|ENG
You Rock|Boti|ENG
Glowies|Eolo Toys|ITA ENG
Zzzopa|PMI|ENG ITA ESP
My Princess|Diramix|ENG ITA
Night and Day|Panini|ENG
Pony Vesticuccioli 2|Diramix|ITA
Fido Pupù|Goliath|ITA ENG
Bon Bons Doll|Cicaboom|ENG
My Passport Friends|Rainbow|ENG
YouYou Little Dolphin|Sbabam|ENG
Dress Your Puppy 2|Diramix|ENG ITA
Flash Spinner|Panini|ITA
Cucciolosi|Idea Lab|ITA
Pushy Pushy|Cicaboom|ENG ITA ESP
Vesticuccioli 2|Diramix|ITA
Ferox|Panini|ITA
My Shushu|Panini|ITA
Youyou Sirenettas|Sbabam|ESP
Magic Friends Fairies|Sbabam|ITA
Doggie Doo|Goliath|ITA ENG
Supermarket Slime|Cicaboom|ITA
Chomping Charlie|Goliath|ENG
Gobble Monster|Goliath|ENG
Youyou Unicorn|Diramix|ITA ENG
Woopy|Panini|ITA
L’Isolastore|IsolaStore|ITA
Extreme Treasure 2|Sbabam|ITA ENG
Youyou Sirenette|Diramix|ITA ESP
Happy Puppies|Diramix|ENG ITA
You Little Kitties|Sbabam|ENG ITA
Tropical Squeezy|Sbabam|ITA
Pazzocchi|Diramix|ITA
Youyou Magic Friends|Sbabam|ITA ENG
Slime Sandy|Sbabam|ITA ENG ESP
Letrazoo|Cicaboom|FR
Squishy Super Fluffy, rebranding|Diramix|ITA ENG ESP
Squishy Universe|Diramix|ITA ENG ESP
Freezy Snow|Cicaboom|ITA ENG
Woobies|Cicaboom|ITA
Squishy Super Fluffy|Diramix|ITA ENG ESP
Cush Cush Cushions|Dimian|ENG
Elastic Color|Nice|ITA ENG
Youyou Little Birds|Sbabam|ITA ENG
Youyou Fairy|Sbabam|ITA ENG
Letrabots|Cicaboom|FR
Pasta|Cicaboom|FR
Mad Dog|Goliath|ENG
Dragon Snaks|Goliath|ENG
Mondo Cameretta|Mondo Cameretta|ITA
Best Furry Friends|HeadStart|ENG
Sweeties|Splash|ENG
Lil’ Cutesies Petites|JC Toys|ENG FR
Freezy|Sbabam|ENG ITA
Santhè Sant’Anna|Santhè Sant’Anna|ITA
Bon Bons|Cicaboom|ITA
Pasta Furba Cambia Color|Sbabam|ITA ESP
Slimy Crunchy|Joker|ENG
Yo Pop|Goliath|ENG
Kokoro|Sbabam|ITA ENG ESP
Hairdooz|HeadStart|ENG
Popstar Portachiavi|Cicaboom|ITA ENG
Pasta Furba Kamaleon|Cicaboom|ITA ENG ESP
Fabollosi|Sbabam|ITA ENG ESP
Pasta Furba Kamaleon Fluo e Metal|Sbabam|ITA ENG ESP
Bubble Ball|Cicaboom|ITA ENG ESP
Squishy Fluffy Slime|Diramix|ITA
Squishy Glitter Bomb|Diramix|ITA ENG ESP
Minimon|Sbabam|ITA ESP
Pasta Furba Superstar|Sbabam|ITA ENG ESP
Pasta Furba|Sbabam|ITA ENG ESP
Spinny|Cicaboom|ITA
Pasta Magica Superstar|Diramix|ITA ENG ESP
Brutti|Sbabam|ITA
Puffy Balls|Sbabam|ITA ENG
Flying Pizza|Intex|ENG
Mini Bolle|Giav Toys|ITA
Spray Art|Goliath|ENG
Kelly Tintarella|Giav Toys|ITA
Pasta Magica|Diramix|ITA ESP
Studio Pets|Sbabam|ITA
Squishy Colorbomb|Sbabam|ITA
Pasta Furba Crunchy|Sbabam|ITA ENG
Puppy Docky|Cicaboom|ITA
Leddy|Leddy|ITA ENG
Silky Pop|Sbabam|ITA
Softy Friends|Sbabam|ITA
Bat Pat|Sbabam|ITA ENG
Trap Tartin|Asmodée|FR
Chop’ Lapin|Asmodée|FR
Suricat Cache|Asmodée|FR
Heart2Heart|Hauck|ENG"""
SPOTS = [tuple(l.split("|")) for l in SPOTS_RAW.splitlines()]
FORMATS = [
    ("RIT – Rock in Tuscany", "Theme and sound design · TeleRegione Toscana · Ecoframes Film & TV", "2015"),
    ("WTR – What the Rap", "Theme and original music · RTV38 · Casalpiano Studios", "2016"),
    ("Mamma Micsology", "Theme and original music · Bomba Production & Helios Film", "2019"),
]
GAMES = [
    ("3D Environment", "VR orchestration environment · with Jamie Clarke, Seán Dunne, Bryan Duggan", "2024"),
    ("Feathered Homes", "Music and sound design for an AI-based videogame · prod. Daniel Kondabarov", "2024"),
    ("Ziggy", "Music and sound design for a browser game", "2021"),
]
RECORDS = [
    ("Strawberry Overdrive", "Album and video “Magoo Sounds Good” · assistant producer · Casalpiano Studios", "2017"),
    ("Drega, Da Perfetto Nessuno", "EP · producer · Casalpiano Studios", "2017"),
    ("L’Albero del Veleno, Tale of a Dark Fate", "Album · assistant producer · Black Widow Records", "2017"),
    ("Steampunk", "Composer and producer · Flipper Music International", "2014"),
]
PODCAST = [
    ("La canzone che crashava i computer?", "ScientificHi-Fi · author, mix", "2026"),
    ("Speciale viaggio in EFSA", "Mix and post-production", "2026"),
    ("Libri primordiali di buchi neri quantistici", "Scientifibook · co-host, mix", "2026"),
    ("Che suono fanno i batteri?", "ScientificHi-Fi · author, mix", "2026"),
    ("Batteri antichi e scoiattoli infetti", "Editing, sound design", "2025"),
    ("Estorcere cateteri quantistici", "Editing, sound design", "2025"),
    ("Numeri e braccia rubati all’agricoltura", "Editing, sound design", "2025"),
    ("Buchi neri di pacchetti di dati", "Editing, sound design", "2025"),
    ("Il turismo spaziale delle nanoplastiche", "Editing, sound design", "2025"),
    ("La costante dei batteri resistenti", "Editing, sound design", "2025"),
    ("Memorie asimmetriche di bambini stressati", "Editing, sound design", "2025"),
    ("Pedoni legalmente in orario", "Editing, sound design", "2025"),
    ("Il lato nascosto delle sostanze psicoattive: Un ritmo innato di circa un giorno", "Special · music, sound design", "2026"),
    ("Guida Galattica alle RFC del Primo di Aprile", "Special · music, sound design", "2026"),
    ("Il lato nascosto delle sostanze psicoattive: Una minuscola fonte di schiavitù globale", "Special · music, sound design", "2025"),
    ("Puntata speciale su Bitcoin e Cryptovalute", "Special · music, sound design", "2025"),
    ("La crittografia, le number stations, le spie", "Special · music, sound design", "2025"),
    ("Lamentarsi scientificamente di caldo e freddo", "Special · music, sound design", "2025"),
    ("Andrea Bersani novels", "Audiobook series · music, sound design", "2025"),
    ("Il lato nascosto delle sostanze psicoattive: I sentieri visionari di peyote e ayahuasca", "Special · music, sound design", "2025"),
    ("Superare le capacità umane", "Special · music, sound design", "2025"),
    ("L’insostenibile depressione dell’antimateria", "Editing, sound design", "2024"),
    ("Dateci un secondo, bambini", "Editing, sound design", "2024"),
    ("Dosare le risate", "Editing, sound design", "2023"),
    ("Depressione spaziale e canzoni scientifiche", "Editing, sound design", "2023"),
    ("Il fantascientifico oroscopo 2023", "Special · music, sound design", "2023"),
    ("I Segreti delle Colonne Sonore!", "FantaScientifiCast · guest", "2021"),
]

CATS = [("film", "Film & documentary", FILMS), ("campaign", "Campaigns", CAMPAIGNS),
        ("spot", "TV spots", [(t, f"{b} · Diaframma ADV", l.replace(" ", " / ")) for t, b, l in SPOTS]),
        ("format", "TV formats", FORMATS), ("game", "Games", GAMES), ("record", "Records & music videos", RECORDS),
        ("podcast", "Podcast & audiobooks", PODCAST)]

MEDIA_CSS = RESEARCH_CSS + """
.mast .r .mp{aspect-ratio:16/10;overflow:hidden;border:1px solid var(--line)}
.mast .r .mp img{width:100%;height:100%;object-fit:cover;display:block;filter:grayscale(1);transition:filter .3s}
.mast .r .mp:hover img{filter:none}
.reel{border-top:1px solid var(--line)}
.reelv{aspect-ratio:16/9;border:0;cursor:pointer}
.reelv .rt{position:absolute;left:32px;top:28px;display:flex;flex-direction:column;gap:10px;color:#fff;pointer-events:none}
.reelv .rt .mono{color:#ddd}
.reelv .rt b{font:700 clamp(40px,6vw,88px)/.95 var(--disp);letter-spacing:-.04em}
.reelv .pl{width:84px;height:84px;top:50%}
.reelv .pl svg{width:30px;height:30px}
.reelv:hover .pl{background:var(--accent);border-color:var(--accent);color:var(--onaccent)}
@media(max-width:760px){.reelv .rt{left:16px;top:14px}.reelv .pl{width:56px;height:56px}}
.sel{display:flex;flex-direction:column;background:var(--lowest)}
.selrow{display:flex;border-bottom:1px solid var(--line)}
.selrow:last-child{border-bottom:0}
.selrow>a{flex:1 1 0;min-width:0;border-bottom:0!important;transition:flex-grow .55s cubic-bezier(.2,0,0,1)}
.selrow>a+a{border-left:1px solid var(--line)!important}
@media(hover:hover) and (min-width:1001px){.selrow .tile{aspect-ratio:auto;height:300px}.selrow:hover>a{flex-grow:.7}.selrow>a:hover{flex-grow:2.3}.selrow>a:hover .tile img{filter:none}.selrow>a:hover .pl{background:var(--accent);color:var(--onaccent)}}
.els{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));background:var(--lowest)}
.els a{display:grid;grid-template-columns:minmax(0,1fr) auto;grid-template-rows:auto auto auto;column-gap:12px;row-gap:4px;padding:20px 24px;border-bottom:1px solid var(--line)}
.els a:not(:nth-child(3n+1)){border-left:1px solid var(--line)}
.els a .mono{grid-column:1}.els a b{grid-column:1;font:600 17px/23px var(--disp)}.els a .d{grid-column:1;font-size:13px;color:var(--ink2)}
.els a .ar{grid-column:2;grid-row:1 / span 3;align-self:center}
.els a:hover b{color:var(--red)}
@media(max-width:1000px){.els{grid-template-columns:1fr 1fr}.els a:not(:nth-child(3n+1)){border-left:0}.els a:nth-child(even){border-left:1px solid var(--line)}}
@media(max-width:760px){.els{grid-template-columns:1fr}.els a:nth-child(even){border-left:0}}
.sel-old{display:none}
.sel a{display:flex;flex-direction:column;gap:12px;padding:24px;border-bottom:1px solid var(--line)}

.tile{position:relative;aspect-ratio:16/9;background:var(--ink);overflow:hidden;color:var(--bg)}
.tile img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:grayscale(1);transition:filter .24s,transform .9s cubic-bezier(.2,0,0,1)}
.tile .fb{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:space-between;padding:14px 16px}
.tile .fb b{font:700 26px/28px var(--disp);letter-spacing:-.6px;max-width:14ch}
.tile .fb span{font:400 11px/14px var(--mono);letter-spacing:.6px;text-transform:uppercase;opacity:.7}
.tile .pl{position:absolute;right:12px;top:12px;width:34px;height:34px;display:grid;place-items:center;background:var(--bg);color:var(--ink);z-index:1}
.tile .pl svg{width:12px;height:12px;fill:currentColor}
.sel a:hover img,.wall a:hover img{filter:none;transform:scale(1.045)}
.sel a:hover .pl{background:var(--accent);color:var(--onaccent)}
.sel h3{font:600 18px/24px var(--disp);margin:0}
.sel p{margin:0;color:var(--ink2);font-size:13px;line-height:19px}
.sel .m{display:flex;justify-content:space-between;gap:12px}
.wall{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));background:var(--lowest)}
.wall a{position:relative;aspect-ratio:16/9;background:var(--lowest);overflow:hidden;border-bottom:1px solid var(--line)}
.wall a:not(:nth-of-type(6n)){border-right:1px solid var(--line)}
.wall .n{position:absolute;left:8px;bottom:6px;font:400 11px/14px var(--mono);color:var(--ink2)}
.wall a::before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(135deg,transparent 0 6px,var(--line) 6px 7px);opacity:.5}
.wall img,.wall video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:grayscale(1);transition:filter .24s,transform .9s cubic-bezier(.2,0,0,1)}
.wall a:hover video{filter:none;transform:scale(1.045)}
.wall video{pointer-events:none}
.wall a{transition:transform .38s cubic-bezier(.2,0,0,1)}
.wall .pw{position:absolute;left:50%;top:44%;width:26px;height:26px;margin:-13px 0 0 -13px;display:grid;place-items:center;background:var(--accent);color:var(--onaccent);opacity:0;transition:opacity .2s;z-index:2}
.wall .pw svg{width:10px;height:10px;fill:currentColor}
.wall a.na{cursor:default}
.wall a.na .pw{background:transparent;color:#fff;border:1px solid rgba(255,255,255,.85)}
.wall a.na .pw::after{content:"";position:absolute;left:50%;top:-5px;width:1.5px;height:36px;margin-left:-.75px;background:currentColor;transform:rotate(45deg)}
.wall a.na img{filter:grayscale(1) brightness(.62)}
.wall a.na:hover .pw,.wall a.na:focus-visible .pw{opacity:1}
.wall .vp{grid-column:1/-1;position:relative;background:var(--ink);color:var(--bg);padding:24px 32px 28px;border-bottom:1px solid var(--line);animation:vpin .35s cubic-bezier(.2,0,0,1)}
.wall .vp{z-index:51}.hd{z-index:52}
@keyframes vpin{from{opacity:0;transform:translateY(-8px)}to{opacity:1;transform:none}}
.wall .vp .fr{position:relative;max-width:1040px;margin:0 auto;aspect-ratio:16/9;background:#000}
.wall .vp iframe,.wall .vp video{position:absolute;inset:0;width:100%;height:100%;border:0}
.wall .vp .bar{max-width:1040px;margin:14px auto 0;display:flex;gap:16px;align-items:baseline;justify-content:space-between;font-size:14px;line-height:20px}
.wall .vp .bar a{all:unset;cursor:pointer;color:inherit;font:400 12px/16px var(--mono);letter-spacing:.6px;text-transform:uppercase;white-space:nowrap;text-decoration:underline;text-underline-offset:3px}
.wall .vp .bar a::before{content:none}
.wall .vp .bar a:hover{color:var(--accent);transform:none}
.wall .vp .bar a:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.wall .vp .x{position:absolute;right:12px;top:10px;width:36px;height:36px;border:1px solid currentColor;background:transparent;color:inherit;font-size:20px;line-height:1;cursor:pointer}
.wall .vp .x:hover{background:var(--accent);border-color:var(--accent);color:var(--onaccent)}
.wall a.on{outline:2px solid var(--accent);outline-offset:-2px}
@media(max-width:760px){.wall .vp{padding:52px 0 16px}.wall .vp .bar{padding:0 16px;flex-direction:column;gap:6px}}
.wall a.na:hover img{transform:none;filter:grayscale(1) brightness(.62)}
@media(hover:hover) and (min-width:761px){.wall a:hover{transform:scale(2);z-index:6;outline:1px solid var(--prim);outline-offset:0}.wall a:hover .pw{opacity:1}.wall a:hover .n{opacity:0}.wall a:hover .tt{transform:none;font-size:7px;line-height:10px;padding:4px 6px}}
.wall a:focus-visible{outline:2px solid var(--accent);outline-offset:-2px;z-index:1}
.wall .tt{position:absolute;inset:auto 0 0 0;padding:6px 8px;background:var(--ink);color:var(--bg);font-size:12px;line-height:16px;transform:translateY(100%);transition:transform .16s}
.wall a:hover .tt,.wall a:focus-visible .tt{transform:none}
.flt{display:flex;flex-wrap:wrap;gap:8px;padding:20px 32px;border-bottom:1px solid var(--line)}
.flt button{font:500 12px/16px var(--body);letter-spacing:.4px;text-transform:uppercase;padding:8px 12px;border:1px solid var(--line);background:none;color:var(--ink);cursor:pointer}
.flt button[aria-pressed=true]{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.flt button sup{font:400 11px var(--mono);margin-left:4px;vertical-align:baseline;opacity:.7}
.crd{columns:2;column-gap:0}
.crd .rw{break-inside:avoid;display:grid;grid-template-columns:3.4em minmax(0,1fr) auto;gap:16px;align-items:baseline;padding:10px 32px;border-bottom:1px solid var(--line)}
.crd .rw:nth-child(odd){}
.crd b{font:600 15px/20px var(--disp)}
.crd p{margin:2px 0 0;color:var(--ink2);font-size:13px;line-height:18px}
.crd .y{font:400 12px/16px var(--mono);color:var(--ink2);white-space:nowrap}
.crd .v{color:var(--red);font:500 12px/16px var(--mono);text-decoration:underline;text-underline-offset:3px}
.crd .rw[hidden]{display:none}
.cnt{font:700 64px/64px var(--disp);letter-spacing:-2px}
@media(max-width:1000px){.selrow{flex-wrap:wrap}.selrow>a{flex:1 1 50%}.selrow>a+a{border-left:0!important}.selrow>a:nth-child(2){border-left:1px solid var(--line)!important}.selrow>a:nth-child(3){border-top:1px solid var(--line)}.wall{grid-template-columns:repeat(5,minmax(0,1fr))}.wall a:not(:nth-of-type(6n)){border-right:0}.wall a:not(:nth-of-type(5n)){border-right:1px solid var(--line)}.crd{columns:1}}
@media(max-width:760px){.selrow>a{flex:1 1 100%}.selrow>a:nth-child(2){border-left:0!important;border-top:1px solid var(--line)}.sel a{padding:20px}.wall{grid-template-columns:repeat(3,minmax(0,1fr))}.wall a:not(:nth-of-type(5n)){border-right:0}.wall a:not(:nth-of-type(3n)){border-right:1px solid var(--line)}.flt{padding:16px 20px}.crd .rw{padding:10px 20px;grid-template-columns:2.6em minmax(0,1fr)}.crd .y{grid-column:2}}
"""

MEDIA_JS = """<script>
(function(){var w=document.querySelector('.wall');if(!w)return;function o(){var R=w.getBoundingClientRect();w.querySelectorAll('a').forEach(function(a){var r=a.getBoundingClientRect(),x=(r.left-R.left)/Math.max(1,R.width-r.width),y=(r.top-R.top)/Math.max(1,R.height-r.height);a.style.transformOrigin=Math.round(Math.min(1,Math.max(0,x))*100)+'% '+Math.round(Math.min(1,Math.max(0,y))*100)+'%'})}o();addEventListener('resize',o)})();
document.querySelectorAll('img[data-fb]').forEach(function(i){function k(){i.remove()}if(i.complete&&!i.naturalWidth)k();else i.addEventListener('error',k)});
(function(){var bs=document.querySelectorAll('.flt button'),rs=document.querySelectorAll('.crd .rw');
bs.forEach(function(b){b.addEventListener('click',function(){bs.forEach(function(x){x.setAttribute('aria-pressed',x===b)});
var c=b.dataset.c;rs.forEach(function(r){r.hidden=c!=='all'&&r.dataset.c!==c})})})})();
</script>"""
PLAY = '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2 1l9 5-9 5z"/></svg>'


CREDIT_LINKS = {  # credit title: (label, url) — links found on the old iancecilscott.com/music page
    "One Less Breath": ("Watch", "https://www.ecoframes.net/one-less-breath-short-film-sub-ita/"),
    "Ziggy": ("Play", "https://play.unity.com/en/games/a34da194-6a66-4141-9994-7971db457c0e/ziggy"),
    "Drega, Da Perfetto Nessuno": ("Listen", "https://open.spotify.com/intl-it/album/0aGdIEgfHC9WGjlqj3IPc8"),
    "L’Albero del Veleno, Tale of a Dark Fate": ("Listen", "https://alberodelveleno.bandcamp.com/album/tale-of-a-dark-fate"),
}
ELSEWHERE = [
    ("Spotify", "SteamPunk", "Album, 2014 · fantasy rock for Flipper Music · composer and producer", "https://open.spotify.com/album/28tZ2JYkzDF9w5XLHcvX7w"),
    ("Spotify", "Drega, Da perfetto nessuno", "EP, 2017 · producer", "https://open.spotify.com/intl-it/album/0aGdIEgfHC9WGjlqj3IPc8"),
    ("Spotify", "Francesca Orlando, La rondine", "from Il mio passo, 2012 · production assistant and arranger", "https://open.spotify.com/intl-it/track/7CkgeXaqXbDh3E0VbNrh1k"),
    ("Bandcamp", "L’Albero del Veleno, Tale of a Dark Fate", "Album, 2017 · assistant producer", "https://alberodelveleno.bandcamp.com/album/tale-of-a-dark-fate"),
    ("Unity Play", "Ziggy", "Browser game · music and sound design", "https://play.unity.com/en/games/a34da194-6a66-4141-9994-7971db457c0e/ziggy"),
    ("itch.io", "Game on itch.io", "Music and sound design", "https://itch.io/embed-upload/10541332?color=333333333"),
    ("Ecoframes", "One Less Breath", "Short film, 2016 · original music", "https://www.ecoframes.net/one-less-breath-short-film-sub-ita/"),
    ("IMDb", "Film credit", "IMDb", "https://www.imdb.com/title/tt5652992/"),
    ("IMDb", "Film credit", "IMDb", "https://www.imdb.com/title/tt5648070/"),
    ("Scientificast", "Scientificast specials", "Podcast · music, sound design and editing", "https://www.scientificast.it/speciali-scientificast/"),
]


def build_media():
    sel = []
    for src, t, c, k, y in SELECTED:
        th = vthumb(src)
        img = f'<img data-fb src="{th}" alt="" loading="lazy">' if th else ""
        sel.append(f'<a href="{vurl(src)}" target="_blank" rel="noopener"><div class="tile">'
                   f'<div class="fb"><span>{E(k)}</span><b>{E(c)}</b></div>{img}<span class="pl">{PLAY}</span></div>'
                   f'<div class="m"><h3>{E(t)}</h3><span class="mono">{E(y)}</span></div><p>{E(c)} · {E(k)}</p></a>')
    wall = []
    for n, (src, t) in enumerate(VIDEOS, 1):
        if src[0] == "gone":  # film no longer online: poster, crossed-out play, not a link
            wall.append(f'<a class="na" role="img" aria-label="Video {n:03d}: {E(t)}, no longer available online">'
                        f'<span class="n">{n:03d}</span><img src="{src[1]}" alt="" loading="lazy"><span class="pw">{PLAY}</span><span class="tt">{E(t)} · no longer available</span></a>')
            continue
        th = vthumb(src)
        img = f'<img data-fb src="{th}" alt="" loading="lazy">' if th else ""
        if src[0] == "mp4":  # no thumbnail service for plain video files: show a frame of the video itself
            img = f'<video src="{src[1]}#t=8" muted playsinline preload="metadata" aria-hidden="true" tabindex="-1"></video>'
        label = t or {"yt": "YouTube", "drive": "Google Drive", "vimeo": "Vimeo", "mp4": "Video", "fb": "Facebook"}[src[0]]
        wall.append(f'<a href="{vurl(src)}" target="_blank" rel="noopener" data-embed="{E(vembed(src))}" data-kind="{src[0]}" data-title="{E(label)}" aria-label="Video {n:03d}: {E(label)}">'
                    f'<span class="n">{n:03d}</span>{img}<span class="pw">{PLAY}</span><span class="tt">{E(label)}</span></a>')
    total = sum(len(x[2]) for x in CATS)
    btns = [f'<button type="button" data-c="all" aria-pressed="true">All<sup>{total}</sup></button>']
    rows, i = [], 0
    for key, name, items in CATS:
        btns.append(f'<button type="button" data-c="{key}" aria-pressed="false">{E(name)}<sup>{len(items)}</sup></button>')
        for t, m, y in items:
            i += 1
            v = V.get(t) or (V["Paolo Rossi"] if t.startswith("Paolo Rossi") else None)
            vl = f' <a class="v" href="{vurl(v)}" target="_blank" rel="noopener">Watch</a>' if v else ""
            if t in CREDIT_LINKS:
                vl += f' <a class="v" href="{CREDIT_LINKS[t][1]}" target="_blank" rel="noopener">{CREDIT_LINKS[t][0]}</a>'
            rows.append(f'<div class="rw" data-c="{key}"><span class="mono">{i:03d}</span><div><b>{E(t)}</b>{vl}<p>{E(m)}</p></div><span class="y">{E(y)}</span></div>')
    els = "".join(f'<a href="{u}" target="_blank" rel="noopener"><span class="mono">{E(p)}</span><b>{E(t)}</b><span class="d">{E(d)}</span>{AR}</a>' for p, t, d, u in ELSEWHERE)
    body = f"""<main id="media">
<section><div class="c"><div class="cell mast">
 <div class="l"><div class="row1"><span class="mono">Archive / screen &amp; media</span><span class="plus" aria-hidden="true">+</span></div>
  <h1>Screen &amp; media</h1>
  <p>Music for documentaries and short films, brand campaigns, more than a hundred TV spots broadcast across Europe and the United States, television formats, games and podcasts.</p></div>
 <div class="r"><div class="plate mp"><img src="img/studio-mix.jpg" alt="Ian Cecil Scott at the mixing console in the studio, wearing headphones, with the title of an Ecoframes production on the screen" style="object-position:25% 50%"></div><div><span class="mono">Credits</span><span class="cnt">{total}</span></div>
  <div class="stats"><div><span class="mono">Videos</span><span>{sum(1 for v in VIDEOS if v[0][0] != "gone")} online</span></div><div><span class="mono">Years</span><span>2012–2026</span></div></div></div>
</div></div></section>
<section class="reel" id="showreel"><div class="c"><div class="cell">
 <div class="vid reelv" data-title="Showreel" data-video="https://player.vimeo.com/video/925869479?autoplay=1&amp;title=0&amp;byline=0&amp;portrait=0">
  <img data-fb src="https://vumbnail.com/925869479.jpg" alt="">
  <div class="rt"><span class="mono">Showreel · 2024</span><b>Ian C. Scott<br>Showreel</b></div>
  <button class="pl" type="button" aria-label="Play the showreel"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l10.5-6.5z"/></svg></button>
  <div class="bar"><span class="mono">Film, spots, campaigns</span><a class="mono" href="https://vimeo.com/925869479" target="_blank" rel="noopener">Open on Vimeo ↗</a></div>
 </div></div></div></section>
{_sec(".01", "Selected work", "Nine to start with", '<div class="sel">' + "".join('<div class="selrow">' + "".join(sel[k:k + 3]) + '</div>' for k in range(0, len(sel), 3)) + "</div>")}
{_sec(".02", "Every video", "The wall", '<div class="wall">' + "".join(wall) + "</div>")}
{_sec(".03", "Complete credits", f"All {len(rows)}, by category", '<div class="flt" role="group" aria-label="Filter credits">' + "".join(btns) + '</div><div class="crd">' + "".join(rows) + "</div>")}
{_sec(".04", "Elsewhere", "Listen and play", '<div class="els">' + els + '</div>')}
</main>
{MEDIA_JS}
"""
    page("media.html", "media", "Screen & media — Ian Cecil Scott",
         "Music for film, documentary, brand campaigns, TV spots, television formats, games and podcasts by composer Ian Cecil Scott.",
         MEDIA_CSS, body)


# ---------------------------------------------------------------- open lab
FOTO_FULL = "https://fotosintetizzatore.netlify.app/"  # full-screen version, on Netlify
LAB = [
    dict(id="pcs-matrix", name="Pitch Class Set Matrix", year="2026", status="Live",
         what="An interactive matrix for moving between the transpositions of a pitch-class set through their common tones, while the interval vector stays intact.",
         steps=["Enter a set, or pick one by its Forte number.", "Move across the matrix to a transposition that shares notes with the one you are on.", "Listen to each step and read its interval vector."],
         who="Ian Cecil Scott", links=[("Open full screen", "lab/pcs-matrix.html"), ("Article in revision, Journal of Music Theory", "research.html#publications")],
         src="pcs", note="",
         download=("lab/pcs-matrix.html", "One HTML file, runs offline in any browser"), code="https://github.com/iancecilscott1989/pitch-class-set-matrix"),
    dict(id="beat-frequency", name="Beat Frequency Calculator", year="2025", status="Live",
         what="Calculates and plays the beating between two close frequencies, and turns it into tempo, pulse and rhythmic speed for use in a score.",
         steps=["Choose a reference pitch.", "Detune a second voice by a few cents or hertz.", "Read the beat rate as tempo and note value, and hear it."],
         who="Ian Cecil Scott", links=[("Open full screen", "lab/beat-frequency.html"), ("Used in Interference", "interference.html")],
         src="beat", note="",
         download=("lab/beat-frequency.html", "One HTML file, runs offline in any browser"), code="https://github.com/iancecilscott1989/website/blob/main/lab/beat-frequency.html"),
    dict(id="3d-orchestration", name="3D Orchestration", year="2023", status="Download",
         what="Virtual-reality software for placing the instruments of an orchestra in space and moving them in real time, to try layouts that a concert hall cannot offer. Sources react to nearby surfaces and to the audience.",
         steps=["Open it on itch.io and press “Run tool” to try it in the browser, or download it for Windows or Mac.", "Place instruments as sound sources in the room, around the listener.", "Move them, change the room, and listen to how the sound responds."],
         who="Ian Cecil Scott, Jamie Clarke, Seán Dunne, Bryan Duggan · TU Dublin · made with Unity",
         links=[("Try it in your browser", "https://jamie-clarke.itch.io/3d-sound-environment"), ("Paper, Linux Audio Conference 2026", "research.html#publications")],
         src="video", video="EF6ugf2otz8", note="", widget="https://itch.io/embed/2709720",
         download=("https://jamie-clarke.itch.io/3d-sound-environment", "Windows and Mac, free on itch.io"), code="https://github.com/genericvillager/3D-Orchestration-Project"),
    dict(id="perfect-pitcher", name="Perfect Pitcher", year="", status="In development",
         what="An ambient sound separator: it isolates single sources from a recording of a room.",
         steps=["Record a room.", "Choose the sources to keep.", "Export each one as a separate track."],
         who="Ian Cecil Scott", links=[("Watch the demonstration (video)", "https://drive.google.com/file/d/1rT2yvlIYKTK42OYd6futQPrT8TCXsBo6/view")], src="", note=""),
    dict(id="fotosintetizzatore", name="Il Fotosintetizzatore (The Photosynthesizer)", year="2026", status="Live",
         what="A playful simulator of the gadgets that clip onto leaves and turn a plant’s conductance into music. Made for the Scientificast podcast.",
         steps=["Press Play: the plant starts to “sing”.", "Choose another plant with the arrows, or water it and dry it: the music changes.", "Pick the instruments, the scale and the tempo."],
         who="Ian Cecil Scott for Scientificast, episode 645 · the interface is in Italian", links=[("Open full screen", FOTO_FULL), ("Listen to episode 645", "https://www.spreaker.com/episode/intelligenze-artificiali-extradimensionali--77154591")],
         src="foto", note="",
         oss="Use it here, or full screen online. The original synthesiser behind it is free to download, in Python: two generative handpans, a drunken walk over the minor pentatonic, delay and reverb. It plays in a loop, or saves a WAV file.",
         extra=[("Download the Python synth (.py)", "lab/PhotoSynth.py")]),
]

LAB_CSS = RESEARCH_CSS + """
.lidx{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));background:var(--lowest)}
.lidx a{display:flex;flex-direction:column;gap:10px;padding:20px 24px 24px;min-height:150px}
.lidx a+a{border-left:1px solid var(--line)}
.lidx b{font:600 18px/23px var(--disp);letter-spacing:-.2px}
.lidx a:hover b{color:var(--red)}
.lidx .st{margin-top:auto}
.st{font:400 11px/14px var(--mono);letter-spacing:.6px;text-transform:uppercase;display:inline-flex;align-items:center;gap:6px}
.st::before{content:"";width:7px;height:7px;background:var(--ink)}
.st.live::before{background:var(--accent)}
.st.dev::before{background:none;border:1px solid var(--ink)}
.bench{border-top:1px solid var(--line);scroll-margin-top:64px}
.bench .g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr))}
.bench .stage{grid-column:span 8;border-right:1px solid var(--line);background:var(--lowest);display:flex;flex-direction:column}
.bench .bar{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:14px 24px;border-bottom:1px solid var(--line)}
.bench .screen{position:relative;flex:1;min-height:440px;display:grid;place-items:center}
.bench .screen.ph{background:repeating-linear-gradient(135deg,transparent 0 9px,var(--line) 9px 10px)}
.bench .screen.ph span{background:var(--bg);padding:8px 12px;border:1px solid var(--line)}
.bench .screen canvas{position:absolute;inset:0;width:100%;height:100%}
.bench .side{grid-column:span 4;padding:32px;display:flex;flex-direction:column;gap:20px}
.bench h2{font:700 36px/40px var(--disp);letter-spacing:-1px;margin:0}
.bench .side>p{margin:0;font-size:16px;line-height:24px;color:var(--ink2)}
.bench ol{list-style:none;margin:0;padding:0;border-top:1px solid var(--prim);counter-reset:s}
.bench ol li{counter-increment:s;display:grid;grid-template-columns:2.4em minmax(0,1fr);padding:10px 0;border-bottom:1px solid var(--line);font-size:14px;line-height:20px}
.bench ol li::before{content:counter(s,decimal-leading-zero);font:400 12px/20px var(--mono);color:var(--ink2)}
.bench .who{font-size:13px;line-height:19px;color:var(--ink2)}
.bench .lk{display:flex;flex-direction:column;gap:10px;margin-top:auto}
@media(max-width:1000px){.lidx{grid-template-columns:1fr 1fr}.lidx a+a{border-left:0}.lidx a:nth-child(even){border-left:1px solid var(--line)}.lidx a:nth-child(n+3){border-top:1px solid var(--line)}.bench .stage,.bench .side{grid-column:span 12;border-right:0}.bench .side{border-top:1px solid var(--line)}}
@media(max-width:760px){.lidx{grid-template-columns:1fr}.lidx a:nth-child(even){border-left:0}.lidx a+a{border-top:1px solid var(--line)}.lidx a{min-height:0}.bench .screen{min-height:280px}.bench .side{padding:24px 20px}.bench .bar{padding:12px 20px}.bench h2{font-size:28px;line-height:32px}}
"""


def _st(s):
    cls = {"Live": "live", "In development": "dev"}.get(s, "")
    return f'<span class="st {cls}">{E(s)}</span>'


def _lv(f):
    return f"{f}?v={_h.md5((ROOT / f).read_bytes()).hexdigest()[:8]}"


def build_lab():
    idx = "".join(f'<a href="#{t["id"]}"><span class="mono">{n:02d}</span><b>{E(t["name"])}</b>{_st(t["status"])}</a>'
                  for n, t in enumerate(LAB, 1))
    benches = []
    for n, t in enumerate(LAB, 1):
        if t["src"] == "video":
            v = t["video"]
            screen = (f'<div class="screen vid16"><iframe src="https://www.youtube-nocookie.com/embed/{v}?autoplay=1&amp;mute=1&amp;loop=1&amp;playlist={v}&amp;playsinline=1&amp;rel=0&amp;modestbranding=1" '
                      f'title="{E(t["name"])}, demonstration video (muted)" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen loading="lazy"></iframe>'
                      f'<span class="vtag mono">Demonstration · sound off</span></div>')
        elif t["src"] == "pcs":
            screen = f'<div class="screen app"><iframe src="{_lv("lab/pcs-matrix.html")}" title="Pitch Class Set Matrix, interactive" loading="lazy"></iframe></div>'
        elif t["src"] == "beat":
            screen = f'<div class="screen app mid"><iframe src="{_lv("lab/beat-frequency.html")}" title="Beat Frequency Calculator, interactive" loading="lazy"></iframe></div>'
        elif t["src"] == "foto":
            screen = (f'<div class="screen app tall"><iframe src="{_lv("lab/fotosintetizzatore.html")}" title="Il Fotosintetizzatore (The Photosynthesizer), interactive" loading="lazy" allow="autoplay"></iframe>'
                      f'<a class="fsb mono" href="{FOTO_FULL}"{" target=_blank rel=noopener" if FOTO_FULL.startswith("http") else ""}>Open full screen {AR}</a></div>')
        else:
            screen = f'<div class="screen ph"><span class="mono">{E(t["note"])}</span></div>'
        steps = "".join(f"<li>{E(s)}</li>" for s in t["steps"])
        links = "".join(
            f'<a class="{"btn p" if k == 0 else "more"}" href="{h}"'
            f'{" target=_blank rel=noopener" if h.startswith("http") else ""}>{E(l)} {AR}</a>'
            for k, (l, h) in enumerate(t["links"]))
        yr = f' · {t["year"]}' if t["year"] else ""
        side = (f'<div class="bx"><div><span class="mono">How to use it</span><ol aria-label="How to use it">{steps}</ol></div>'
                f'<div class="bxr"><p class="who">{E(t["who"])}</p><div class="lk">{links}</div></div></div>')
        extra = f'{_st(t["status"])}<p class="what">{E(t["what"])}</p>'
        if t.get("download") or t.get("code") or t.get("extra"):
            dl, dln = t.get("download") or (None, "")
            ext = dl and dl.startswith("http")
            b1 = (f'<a class="btn p" href="{dl}"{" target=_blank rel=noopener" if ext else " download"}>Download {DL}</a>' if dl else "")
            b3 = "".join(f'<a class="btn{"" if dl else " p"}" href="{h}" download>{E(l)} {DL}</a>' for l, h in t.get("extra", []))
            b2 = (f'<a class="btn" href="{t["code"]}" target="_blank" rel="noopener">Code on GitHub {AR}</a>' if t.get("code") else "")
            txt = t.get("oss") or f"{dln}. The code is public: read it, change it, use it."
            screen += (f'<div class="oss"><div><span class="mono">Open source · {E(t.get("lic", "MIT licence"))} · free</span><p>{E(txt)}</p></div>'
                       f'<div class="ob">{b1}{b3}{b2}</div></div>')
        if t.get("widget"):
            screen += (f'<div class="itchw"><span class="mono">On itch.io, by Jamie Clarke</span><iframe src="{t["widget"]}" width="552" height="167" '
                       f'title="3D Sound Environment on itch.io" loading="lazy"></iframe></div>')
        inner = f'<div class="bar"><span class="mono">Instrument {n:02d}{yr}</span>{_st(t["status"])}</div>{screen}{side}'
        benches.append(f'<section class="stk lbn" id="{t["id"]}"><div class="c"><div class="cell sg"><div class="sn"><b>{n:02d}</b>'
                       f'<span class="mono">Instrument</span><h2>{E(t["name"])}</h2>{extra}</div><div class="sc">{inner}</div></div></div></section>')
    body = f"""<main id="lab">
<section><div class="c"><div class="cell mast">
 <div class="l"><div class="row1"><span class="mono">Archive / instruments</span><span class="plus" aria-hidden="true">+</span></div>
  <h1>Open Lab</h1>
  <p>Instruments built during my research, for composers, students and the curious. Most of them run here in the browser, with nothing to install. Every released instrument is open source: download it, or read the code on GitHub.</p></div>
 <div class="r"><div><span class="mono">Bench</span><b>Five instruments</b></div>
  <div class="stats"><div><span class="mono">Runs in</span><span>Browser, VR</span></div><div><span class="mono">Licence</span><span>MIT, open source</span></div></div></div>
</div></div></section>
<section class="rs"><div class="c"><div class="cell"><div class="lidx">{idx}</div></div></div></section>
{"".join(benches)}
</main>
"""
    page("lab.html", "lab", "Open Lab — Ian Cecil Scott",
         "Open Lab of composer Ian Cecil Scott: a pitch-class set matrix, a beat frequency calculator, VR spatial orchestration software, an ambient sound separator and a plant-music simulator.",
         LAB_CSS + LAB_STK_CSS, body)


LAB_STK_CSS = """
.lbn .sn .st{margin-top:6px}
.lbn .sn .what{margin:6px 0 0;font-size:15px;line-height:23px;color:var(--ink2);max-width:36ch}
.lbn .sc{display:flex;flex-direction:column}
.lbn .bar{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:14px 24px;border-bottom:1px solid var(--line)}
.lbn .screen{position:relative;min-height:480px;display:grid;place-items:center;border-bottom:1px solid var(--line)}
.lbn .screen.ph{background:repeating-linear-gradient(135deg,transparent 0 9px,var(--line) 9px 10px)}
.lbn .screen.ph span{background:var(--bg);padding:8px 12px;border:1px solid var(--line)}
.lbn .screen canvas{position:absolute;inset:0;width:100%;height:100%}
.lbn .screen.app{display:block;min-height:0;height:860px;background:#F5F0E8}
.lbn .screen.app iframe{display:block;width:100%;height:100%;border:0}
.lbn .screen.app.tall{height:1060px;background:#fff}
.lbn .screen.app.mid{height:760px;background:var(--bg)}
.lbn .screen.vid16{display:block;min-height:0;aspect-ratio:16/9;background:#000}
.lbn .screen.vid16 iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.lbn .vtag{position:absolute;left:12px;top:12px;background:var(--bg);color:var(--ink);padding:4px 8px;border:1px solid var(--line);pointer-events:none}
.lbn .oss{display:flex;justify-content:space-between;align-items:center;gap:20px 32px;flex-wrap:wrap;padding:20px 24px;border-bottom:1px solid var(--line);background:var(--low)}
.lbn .oss p{margin:4px 0 0;font-size:14px;line-height:20px;color:var(--ink2);max-width:52ch}
.lbn .oss .ob{display:flex;gap:12px;flex-wrap:wrap}
.lbn .itchw{display:flex;flex-direction:column;gap:10px;align-items:flex-start;padding:20px 24px;border-bottom:1px solid var(--line);background:var(--low)}
.lbn .itchw iframe{border:0;max-width:100%;display:block}
.lbn .bx{display:grid;grid-template-columns:3fr 2fr;gap:32px;padding:28px 24px}
.lbn ol{list-style:none;margin:10px 0 0;padding:0;border-top:1px solid var(--prim);counter-reset:s}
.lbn ol li{counter-increment:s;display:grid;grid-template-columns:2.4em minmax(0,1fr);padding:10px 0;border-bottom:1px solid var(--line);font-size:14px;line-height:20px}
.lbn ol li::before{content:counter(s,decimal-leading-zero);font:400 12px/20px var(--mono);color:var(--ink2)}
.lbn .bxr{display:flex;flex-direction:column;justify-content:space-between;gap:20px}
.lbn .who{margin:0;font-size:13px;line-height:19px;color:var(--ink2)}
.lbn .lk{display:flex;flex-direction:column;align-items:flex-start;gap:10px}
@media(max-width:1000px){.lbn .sn .what{width:100%}.lbn .sn .st{display:none}}
.lbn .fsb{display:none}
@media(max-width:860px){.lbn .screen.app.tall{height:600px;position:relative}
 .lbn .screen.app.tall iframe{height:calc(100% - 46px)}
 .lbn .screen.app.tall .fsb{display:flex;align-items:center;justify-content:center;gap:8px;position:absolute;left:0;right:0;bottom:0;padding:14px;background:var(--prim);color:var(--onprim);letter-spacing:.8px}}
@media(max-width:760px){.lbn .screen{min-height:280px}.lbn .screen.app{height:720px}.lbn .screen.app.tall{height:600px}.lbn .screen.app.mid{height:1060px}.lbn .bx{grid-template-columns:1fr;padding:20px}.lbn .bar{padding:12px 20px}}
"""


# ---------------------------------------------------------------- about & contact
# The contact address (EMAIL) is set near the top of this file.
RECORD = [
    ("Education", "PhD in music composition", "Technological University Dublin. Thesis: Sculpting sound through space and tempo. Irish Research Council scholarship, 2021–2025. Conferred October 2026.", "2026"),
    ("Education", "Master’s degree in composition", "Conservatorio Luigi Cherubini, Florence. Contemporary classical composition, 10/10.", "2019"),
    ("Education", "Bachelor’s degree in composition", "Conservatorio Luigi Cherubini, Florence. Classical composition.", "2015"),
    ("Teaching", "Teaching assistant", "Queen’s University Belfast, Experimental Popular Musics. Earlier: co-supervision at Trinity College Dublin and TU Dublin.", "2025–26"),
    ("Membership", "Irish Composers’ Collective", "Member.", "2022–"),
    ("Science communication", "Scientificast", "Member, producer and sound engineer; host of the ScientificHi-Fi segment.", "2024–"),
    ("Leadership", "Associazione Passignano", "Executive director of a non-profit arts organisation in Italy.", "2019–20"),
    ("Leadership", "Casalpiano Studios Association", "Founder and treasurer: production, events and mentoring for emerging artists.", "2016–20"),
]

ABOUT_CSS = RESEARCH_CSS + """
.bio .g,.rec .g,.con .g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr))}
.bio .l{grid-column:span 5;padding:32px;border-right:1px solid var(--line);background:var(--lowest);display:flex;flex-direction:column;gap:16px}
.bio .portrait{flex:1;min-height:460px;display:grid;place-items:center;border:1px solid var(--line);background:repeating-linear-gradient(135deg,transparent 0 9px,var(--line) 9px 10px)}
.bio .portrait span{background:var(--bg);padding:8px 12px;border:1px solid var(--line)}
.bio .portrait:has(img){position:relative;overflow:hidden;background:var(--low)}
.bio .portrait img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 30%;filter:grayscale(1) contrast(1.06);transition:filter .3s cubic-bezier(.2,0,0,1)}
.bio .portrait:hover img{filter:none}
.bio .r{grid-column:span 7;padding:32px;display:flex;flex-direction:column;justify-content:space-between;gap:32px}
.bio h1{font:700 64px/66px var(--disp);letter-spacing:-2px;margin:8px 0 0}
.bio .lead{font-size:19px;line-height:29px;margin:0;max-width:60ch}
.bio .r p{font-size:16px;line-height:25px;color:var(--ink2);margin:0;max-width:62ch}
.bio .txt{display:flex;flex-direction:column;gap:16px}
.areas{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:1px solid var(--line);padding-top:16px}
.areas a{display:flex;flex-direction:column;gap:4px;font:500 12px/16px var(--body);letter-spacing:1.2px;text-transform:uppercase}
.areas a+a{border-left:1px solid var(--line);padding-left:16px}
.areas a:hover{color:var(--red)}
.rec{background:var(--low);border-top:1px solid var(--line)}
.rec .l .idx,.con .l .idx{display:block;margin-bottom:8px}
.rec .l{grid-column:span 4;padding:32px;border-right:1px solid var(--line);background:var(--bg);display:flex;flex-direction:column;justify-content:space-between;gap:24px}
.rec .l h2,.con .l h2{font:600 34px/38px var(--disp);letter-spacing:-.8px;margin:4px 0 0}
.rec .r{grid-column:span 8;background:var(--lowest)}
.rec .rw{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:24px;padding:20px 24px;border-bottom:1px solid var(--line)}
.rec .rw:last-child{border-bottom:0}
.rec .rw .k{color:var(--red)}
.rec h3{font:600 20px/26px var(--disp);margin:4px 0}
.rec p{margin:0;color:var(--ink2);font-size:15px;line-height:23px;max-width:66ch}
.rec .lang{border-top:1px solid var(--line);padding-top:16px;display:flex;flex-direction:column;gap:6px;font-size:14px}
.con{border-top:1px solid var(--line);scroll-margin-top:64px}
.con .l{grid-column:span 5;padding:32px;border-right:1px solid var(--line);display:flex;flex-direction:column;justify-content:space-between;gap:32px}
.con .l p{color:var(--ink2);font-size:15px;line-height:23px;margin:0}
.con dl{margin:0;border-top:1px solid var(--line)}
.con dl div{display:flex;justify-content:space-between;gap:16px;padding:14px 0;border-bottom:1px solid var(--line)}
.con dd{margin:0;font-size:14px;text-align:right}
.con dd a{text-decoration:underline;text-underline-offset:3px}.con dd a:hover{color:var(--red)}
.con form{grid-column:span 7;padding:32px;background:var(--lowest);display:flex;flex-direction:column;gap:20px}
.con .two{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.con label{display:flex;flex-direction:column;gap:6px}
.con input,.con select,.con textarea{font:400 15px/23px var(--body);color:var(--ink);background:var(--bg);border:1px solid var(--line);border-radius:0;padding:10px 14px;width:100%;box-sizing:border-box}
.con input:focus,.con select:focus,.con textarea:focus{outline:0;border-color:var(--prim)}
.con .hint{font-size:13px;line-height:19px;color:var(--ink2);margin:0}
.con .hint:empty{display:none}
.con .hint.err{color:var(--red)}
.con .hint.err a{text-decoration:underline;text-underline-offset:3px}
.con form{position:relative}
.con .acts{display:flex;flex-wrap:wrap;align-items:center;gap:16px}
.con button.btn{cursor:pointer}
@media(max-width:1000px){.bio .l,.bio .r,.rec .l,.rec .r,.con .l,.con form{grid-column:span 12;border-right:0}.bio .r,.rec .r,.con form{border-top:1px solid var(--line)}.bio .portrait{min-height:360px}}
@media(max-width:760px){.bio .l,.bio .r,.rec .l,.con .l,.con form{padding:24px 20px}.bio h1{font-size:36px;line-height:40px}.areas{grid-template-columns:1fr 1fr;row-gap:16px}.areas a:nth-child(3){border-left:0;padding-left:0}.rec .rw{grid-template-columns:1fr;gap:4px;padding:18px 20px}.con .two{grid-template-columns:1fr}}
"""

ABOUT_JS = """<script>
(function(){var f=document.getElementById('mail');if(!f)return;
var st=document.getElementById('mailst'),btn=f.querySelector('button[type=submit]');
function say(h,ok){st.innerHTML=h;st.className='hint '+(ok?'ok':'err')}
f.addEventListener('submit',function(e){e.preventDefault();
var d=new FormData(f);d.append('_subject','Website enquiry: '+d.get('subject')+' - '+(d.get('name')||''));
btn.disabled=true;say('Sending…',true);
fetch(f.dataset.endpoint,{method:'POST',body:d,headers:{'Accept':'application/json'}})
.then(function(r){return r.json()})
.then(function(j){if(j&&(j.success===true||j.success==='true')){f.reset();say('Thank you, your message has been sent.',true)}else{throw new Error('not sent')}})
.catch(function(){say('Sorry, the message could not be sent. Please write to <a href="mailto:'+f.dataset.to+'">'+f.dataset.to+'</a>.',false)})
.then(function(){btn.disabled=false})})})();
</script>"""


def build_about():
    rows = "".join(f'<div class="rw"><div><span class="mono{" k" if k == "Education" else ""}">{E(k)}</span><h3>{E(t)}</h3><p>{E(d)}</p></div><span class="mono">{E(y)}</span></div>'
                   for k, t, d, y in RECORD)
    body = f"""<main id="about">
<section class="bio"><div class="c"><div class="cell g">
 <div class="l"><div class="row1" style="border:0;padding:0"><span class="mono">Profile / Belfast</span><span class="plus" aria-hidden="true">+</span></div>
  <div class="portrait reg"><img src="img/portrait.jpg" alt="Portrait of Ian Cecil Scott" width="1000" height="1250"></div>
  <span class="mono">Ian Cecil Scott, PhD</span></div>
 <div class="r"><div class="txt"><div class="row1"><span class="mono">.01 / Biography</span><span class="plus" aria-hidden="true">+</span></div>
  <h1>About</h1>
  <p class="lead">Ian Cecil Scott is a composer, orchestrator and researcher based in Belfast. His work treats space as a compositional material: immersive and spatial audio, electroacoustic writing and three-dimensional sound environments.</p>
  <p>He trained for ten years at the Conservatorio Luigi Cherubini in Florence, then completed a practice-based PhD at Technological University Dublin, funded by the Irish Research Council, on spatial audio as a compositional strategy. Alongside concert music he has spent more than a decade writing for film, documentary, advertising, television and games.</p>
  <p>He builds open tools for composers in the Open Lab, hosts the ScientificHi-Fi segment of the Italian science podcast Scientificast, and keeps a practice in photography, self-published zines and woodwork.</p></div>
  <nav class="areas" aria-label="Areas of work"><a href="music.html"><span class="mono">01</span>Composition</a><a href="research.html"><span class="mono">02</span>Spatial audio</a><a href="lab.html"><span class="mono">03</span>Open Lab</a><a href="photo.html"><span class="mono">04</span>Photography</a></nav></div>
</div></div></section>
<section class="rec"><div class="c"><div class="cell g">
 <div class="l"><div><span class="idx">.02</span><span class="mono">Academic record</span><h2>Education &amp; appointments</h2></div>
  <div class="lang"><span class="mono">Languages</span><span>Italian, native</span><span>English, C1</span><span>French, basic</span></div>
  <div style="display:flex;flex-direction:column;gap:12px"><span class="mono">Curriculum vitae</span><a class="btn" href="files/Ian-Cecil-Scott-CV-academic.pdf" target="_blank" rel="noopener">Academic CV (PDF)</a><a class="btn" href="files/Ian-Cecil-Scott-CV-media.pdf" target="_blank" rel="noopener">Film &amp; media CV (PDF)</a><a class="btn" href="files/Ian-Cecil-Scott-CV.pdf" target="_blank" rel="noopener">Complete CV, all works (PDF)</a></div></div>
 <div class="r">{rows}</div>
</div></div></section>
<section class="con" id="contact-form"><div class="c"><div class="cell g">
 <div class="l"><div><span class="idx">.03</span><span class="mono">Contact</span><h2>Commissions &amp; enquiries</h2>
  <p style="margin-top:16px">For commissions, score requests, research collaboration, teaching, or photographic prints.</p></div>
  <dl>{f'<div><dt class="mono">Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>' if EMAIL else ''}
   <div><dt class="mono">Based in</dt><dd>Belfast, Northern Ireland</dd></div>
   <div><dt class="mono">ORCID</dt><dd><a href="https://orcid.org/0000-0003-2292-9382" target="_blank" rel="noopener me">0000-0003-2292-9382</a></dd></div>
   <div><dt class="mono">LinkedIn</dt><dd><a href="https://www.linkedin.com/in/ian-cecil-scott-2663424b" target="_blank" rel="noopener">Ian Cecil Scott</a></dd></div>
   <div><dt class="mono">Instagram</dt><dd><a href="https://www.instagram.com/ianc.scott" target="_blank" rel="noopener">@ianc.scott</a></dd></div></dl></div>
 <form id="mail" data-to="{EMAIL}" data-endpoint="https://formsubmit.co/ajax/{EMAIL}" action="https://formsubmit.co/{EMAIL}" method="POST">
  <input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="false">
  <input type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px;opacity:0">
  <div class="two"><label><span class="mono">Name</span><input name="name" autocomplete="name" required></label>
   <label><span class="mono">Email</span><input name="email" type="email" autocomplete="email" required></label></div>
  <label><span class="mono">Subject</span><select name="subject"><option>Commission</option><option>Score request</option><option>Research collaboration</option><option>Teaching</option><option>Open Lab</option><option>Photographic prints</option><option>Other</option></select></label>
  <label><span class="mono">Message</span><textarea name="message" rows="6" required></textarea></label>
  <div class="acts"><button class="btn p" type="submit">Send {AR}</button></div>
  <p class="hint" id="mailst" role="status" aria-live="polite"></p>
 </form>
</div></div></section>
</main>
{ABOUT_JS}
"""
    page("about.html", "about", "About — Ian Cecil Scott",
         "About Ian Cecil Scott, composer, orchestrator and researcher in spatial audio based in Belfast: biography, education and appointments, contact.",
         ABOUT_CSS, body, ld_about())


# ---------------------------------------------------------------- photo
ZINE = "https://heyzine.com/flip-book/95f0a922d6.html"
ZINE_COVER = "https://cdnm.heyzine.com/files/uploaded/95f0a922d6bf1911d6c6c431524e007f61d9fb74.pdf-thumb.jpg"
ZINE_BUY = "https://www.blurb.co.uk/b/12062969-structured-structures"  # Blurb shop
PH = {  # file: (title, series, alt, w, h)
    3: ("Hum", "Structures", "A power pylon against a violet and orange evening sky", 2000, 1125),
    2: ("Between the Lines", "Frames", "An open book held up to the sky, the sea and clouds framed between its pages", 2000, 1333),
    1: ("Granada, evening", "Landscape", "Panorama of the Alhambra at dusk, with snowy mountains behind", 2000, 641),
    4: ("Moonrise", "Landscape", "A half moon above a dark line of fir trees", 2000, 1333),
    5: ("Larches", "Landscape", "A mountain face seen through tall larch trunks", 2000, 1333),
    6: ("Riverbed", "Landscape", "A stony mountain stream running down a wooded valley", 1333, 2000),
    7: ("Alpine hut", "Landscape", "A stone hut in a green alpine meadow under steep slopes", 1579, 2000),
    8: ("Bench", "Landscape", "A wooden bench facing the sea under towering white clouds and a deep blue sky", 2000, 1229),
    9: ("Facade", "Structures", "The ornate marble facade of Florence cathedral seen from below against dark clouds, in black and white", 1333, 2000),
    10: ("Florence, dusk", "Landscape", "Florence at dusk from a hillside, the cathedral dome and the Palazzo Vecchio tower lit against violet hills", 2000, 1160),
    11: ("Spiral", "Structures", "A concrete spiral stair in a dim hall under pools of light, in black and white", 2000, 1333),
    12: ("Cove", "Landscape", "Turquoise sea breaking between two dark rocks onto a pale sandy beach", 2000, 1269),
    13: ("Skylight grid", "Structures", "A grid of glass panes in a high ceiling, in black and white", 2000, 1284),
    14: ("Accordion", "Street", "A street musician in a felt hat playing a battered accordion, eyes half closed", 2000, 1459),
    15: ("Stair void", "Structures", "Looking up through a spiral stair: black curved shapes against a white opening", 2000, 1333),
    16: ("Above the fog", "Landscape", "A fortified tower and farm buildings rising from a sea of fog, hills beyond", 2000, 1333),
    17: ("Cape", "Street", "Close portrait of a smiling man in a black hat and cape in front of striped marble", 2000, 1333),
    18: ("Windows", "Structures", "Looking up a tall hall where tilted window panes hang between dark beams, in black and white", 2000, 1333),
    19: ("Rails", "Landscape", "A railway line running straight between trees in autumn gold", 2000, 1334),
    20: ("Banner", "Street", "A costumed drum-and-banner procession in a narrow stone lane, in black and white", 1973, 2000),
    21: ("Wheel", "Structures", "The London Eye framed against heavy clouds, in black and white", 2000, 1352),
    22: ("Moon road", "Landscape", "A bright moon over a dark sea with a silver path of light on the water", 1333, 2000),
    23: ("Sprint", "Street", "A race in a medieval-costume festival in a stone square, the runners in colour against a grey crowd", 2000, 1333),
    24: ("Reflections", "Structures", "Rows of glass panels on a tower reflecting a neighbouring building, in black and white", 2000, 1291),
    25: ("Gate", "Landscape", "A timber gate above the clouds at dusk, a small bright moon and a pink streak of sky", 2000, 1333),
    26: ("Heart", "Street", "A street balloon artist making a red heart, the only colour in an otherwise grey frame", 2000, 1023),
    27: ("Mirror", "Structures", "Faceted mirror panels reflecting a crowd and escalators, in black and white", 2000, 1409),
    28: ("Slope", "Landscape", "A dark volcanic slope dotted with green tufts, a column of cloud spilling over the ridge", 2000, 1333),
    29: ("Ducts", "Structures", "A facade of white tubes and ducts between horizontal beams, in black and white", 2000, 1369),
    30: ("Long exposure", "Landscape", "A long-exposure beach under a turquoise sky, a headland and white houses in the distance", 2000, 1333),
    31: ("Mirror and chalk", "Frames", "A round mirror reflecting a crowd and a pavement chalk artist in a straw hat", 2000, 1367),
    32: ("First light", "Street", "Hikers in bright rainwear gathered near mountain huts at dawn", 2000, 1125),
    33: ("Piano", "Frames", "Sheet music on an upright piano with window blinds behind, in black and white", 1334, 2000),
    34: ("Mantua", "Landscape", "The skyline of a brick city and its castle across a calm lake", 2000, 1125),
    35: ("Palace", "Structures", "The facade of a classical palace behind black and gold gates under storm clouds", 2000, 1206),
    36: ("Oculus", "Structures", "A round opening of white sky in black concrete beside a patch of lit wall, in black and white", 2000, 1333),
    37: ("Two chimneys", "Landscape", "Children paddling in shallow water in front of two tall striped chimneys, in black and white", 1500, 2000),
    38: ("Taxis", "Street", "Rows of black taxis in front of a lit shopping arcade and a sale banner", 2000, 1334),
    39: ("Low tide", "Landscape", "Divers carrying their kit across a muddy shore toward the water, in black and white", 2000, 1333),
    40: ("Bubble", "Frames", "A soap bubble reflecting a town square against a black background", 2000, 1315),
    41: ("Apse", "Structures", "The striped marble apse of a cathedral seen steeply from below against a pale sky", 2000, 1408),
    42: ("Violet smoke", "Street", "Violet and pink smoke and flags in front of a Gothic church facade, a crowd below", 2000, 1342),
    43: ("Skate", "Street", "A skateboarder in mid-air in a concrete underpass covered in graffiti", 2000, 1333),
    44: ("Flames", "Frames", "Orange flames against black, crossed by a dark metal frame", 2000, 1333),
    45: ("Tricolour smoke", "Landscape", "A wall of red, white and green smoke from fireworks above a hillside", 2000, 1182),
    46: ("Smile", "Street", "Portrait of a smiling woman in a polka-dot headscarf with a painted cheek", 1532, 1307),
    47: ("Pallets", "Structures", "A tower of stacked pallets in silhouette against a pink evening sky, a gull on a lamp post", 2000, 1333),
    48: ("Glass tower", "Structures", "A glass tower rising into white mist, in black and white", 1333, 2000),
    49: ("Toronto", "Frames", "A night skyline with the city's name set in thin white capitals across it", 2000, 710),
}
ORDER = [3, 2, 1, 4, 5, 6, 7] + list(range(8, 50))

PHOTO_CSS = RESEARCH_CSS + """
.pm .g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr))}
.pm .l{grid-column:span 8;padding:32px;border-right:1px solid var(--line);display:flex;flex-direction:column;gap:16px}
.pm h1{font:700 64px/66px var(--disp);letter-spacing:-2px;margin:8px 0 0}
.pm .l p{font-size:17px;line-height:26px;color:var(--ink2);margin:0;max-width:56ch}
/* a small reminder of the latest book, linking down to it */
.bkn{align-self:flex-start;display:inline-flex;align-items:center;gap:16px;margin-top:8px;padding:10px 16px 10px 10px;border:1px solid var(--line);background:var(--lowest);transition:border-color .12s}
.bkn:hover{border-color:var(--prim)}
.bkn .bi{width:52px;height:52px;flex:none;background:#0b0b0b;box-shadow:6px 6px 0 var(--accent);transition:box-shadow .6s cubic-bezier(.2,0,0,1);overflow:hidden}
.bkn:hover .bi{box-shadow:0 0 0 var(--accent)}
.bkn .bi img{width:100%;height:100%;object-fit:cover}
.bkn .bt{display:flex;flex-direction:column;gap:2px}
.bkn b{font:600 18px/22px var(--disp);letter-spacing:-.3px}
.bkn .ar{transition:transform .24s cubic-bezier(.2,0,0,1)}
a.bkn:hover .ar:not(.bkar){transform:translateY(3px)}
.pm .r{grid-column:span 4;padding:32px;display:flex;flex-direction:column;justify-content:space-between;gap:24px}
.pm .r{justify-content:flex-end}
.toc summary{list-style:none;cursor:pointer;display:flex;align-items:center;justify-content:space-between;gap:12px;padding:14px 16px;border:1px solid var(--line);background:var(--lowest)}
.toc summary::-webkit-details-marker{display:none}
.toc summary:hover{border-color:var(--prim)}
.toc summary:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.toc summary .mono+.mono{margin-left:auto;color:var(--ink2)}
.toc summary .ar{transition:transform .24s cubic-bezier(.2,0,0,1)}
.toc[open] summary .ar{transform:rotate(180deg)}
.pm .r ol{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}
.pm .r .toc ol{padding:4px 16px 8px;border:1px solid var(--line);border-top:0}
.pm .r li a{display:flex;justify-content:space-between;padding:9px 0;border-bottom:1px solid var(--line);font-size:14px}
/* the sequence: a big plate number stays put while its photograph passes; the next number pushes it away */
.seq{background:var(--bg)}
.pl{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:24px;padding:56px 48px 56px 32px;border-top:1px solid var(--line);scroll-margin-top:60px}
.pl:first-child{border-top:0}
.pl .num{grid-column:1 / span 4;align-self:start;position:sticky;top:92px;display:flex;flex-direction:column;gap:14px;padding-bottom:24px}
.pl .num b{font:700 clamp(120px,13vw,210px)/.82 var(--disp);letter-spacing:-.06em;font-variant-numeric:tabular-nums;margin-left:-.04em}
.pl .num .t{font:600 26px/32px var(--disp);letter-spacing:-.5px;border-top:1px solid var(--prim);padding-top:14px;max-width:14ch}
.pl .num .mono{display:flex;justify-content:space-between;max-width:280px}
.pl .fig{grid-column:5 / span 8;margin:0}
.pl.tall .fig{grid-column:6 / span 6}
.fig button{all:unset;display:block;cursor:zoom-in;width:100%}
.fig button:focus-visible{outline:2px solid var(--accent);outline-offset:6px}
.fig img{display:block;width:100%;height:auto}
/* the reel: one large photograph at a time, cross-fading through haze; thumbnails above */
.reel{border-top:1px solid var(--line);scroll-margin-top:72px}
.ths{display:flex;gap:12px;padding:18px 24px;overflow-x:auto;scrollbar-width:none;border-bottom:1px solid var(--line);background:var(--bg)}
.ths::-webkit-scrollbar{display:none}
.th{all:unset;box-sizing:border-box;position:relative;flex:none;width:92px;height:62px;cursor:pointer;opacity:.45;filter:grayscale(1);transform:scale(.94);transition:opacity .5s,filter .5s,transform .5s cubic-bezier(.2,0,0,1)}
.th img{width:100%;height:100%;object-fit:cover;display:block}
.th:hover{opacity:.8;filter:none}
.th.on{opacity:1;filter:none;transform:scale(1.1);z-index:1}
.th:focus-visible{outline:2px solid var(--accent);outline-offset:3px}
.th i{position:absolute;left:0;right:0;bottom:-7px;height:2px;background:var(--accent);transform-origin:0 50%;transform:scaleX(0)}
.th.on i{transform:scaleX(1)}
.reel.run .th.on i{transform:scaleX(0);animation:prog var(--dur,7s) linear forwards}
.reel.hold .th.on i{animation-play-state:paused}
@keyframes prog{to{transform:scaleX(1)}}
.stg{position:relative;z-index:51;height:clamp(360px,calc(100vh - 190px),940px);background:#0b0b0b;overflow:hidden;touch-action:pan-y}
/* the photographs sit above the paper grain of the page, so a still photo is clean; the header stays on top */
.hd{z-index:52}
.sl{position:absolute;inset:0;margin:0;opacity:0;filter:blur(10px) brightness(.8);transform:scale(1.035);transition:opacity 2.8s cubic-bezier(.45,0,.2,1),filter 3.2s cubic-bezier(.45,0,.2,1),transform 10s cubic-bezier(.25,.1,.25,1);pointer-events:none;will-change:opacity,filter,transform}
.sl.on{opacity:1;filter:none;transform:scale(1);pointer-events:auto}
.sl button{all:unset;display:block;width:100%;height:100%;cursor:zoom-in}
.sl button:focus-visible{outline:2px solid var(--accent);outline-offset:-6px}
.sl img{width:100%;height:100%;object-fit:contain;display:block}
.vig{position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse at center,transparent 50%,rgba(11,11,11,.5) 100%);opacity:0;transition:opacity 1.8s cubic-bezier(.45,0,.2,1)}
.grn{position:absolute;inset:-60px;pointer-events:none;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='220'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 1.6 -.45'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");opacity:0;transition:opacity 1.8s cubic-bezier(.45,0,.2,1)}
.stg.tr .vig{opacity:1;transition-duration:1s}
.stg.tr .grn{opacity:.22;transition-duration:1s;animation:grn .6s steps(6) infinite}
@keyframes grn{0%{transform:translate(0,0)}25%{transform:translate(-23px,17px)}50%{transform:translate(19px,-29px)}75%{transform:translate(-11px,-13px)}100%{transform:translate(0,0)}}
.cap{position:absolute;left:24px;bottom:20px;display:flex;flex-direction:column;gap:4px;color:#fff;pointer-events:none;text-shadow:0 1px 12px rgba(0,0,0,.6);transition:opacity .8s}
.cap b{font:600 22px/26px var(--disp);letter-spacing:-.3px}
.cap .mono{color:rgba(255,255,255,.75)}
.cap.out{opacity:0}
.pz{all:unset;position:absolute;right:20px;bottom:20px;cursor:pointer;color:#fff;padding:8px 12px;border:1px solid rgba(255,255,255,.35);background:rgba(11,11,11,.35)}
.pz:hover{border-color:#fff}
.pz:focus-visible{outline:2px solid var(--accent)}
.reel .ixn{padding:16px 24px 24px;margin:0}
@media(prefers-reduced-motion:reduce){.sl{transition:opacity .6s;filter:none;transform:none}.stg.tr .grn{animation:none}}
@media(max-width:760px){.ths{gap:10px;padding:14px 20px}.th{width:66px;height:46px}.stg{height:clamp(280px,92vw,620px)}.cap{left:16px;bottom:14px}.cap b{font-size:18px;line-height:22px}.pz{right:12px;bottom:12px}.reel .ixn{padding:14px 20px 20px}}
/* index, held in place while the zine slides over it */
.ix{position:sticky;top:60px;z-index:0;border-top:1px solid var(--line);background:var(--bg)}
.ix .shd{border-bottom:1px solid var(--line)}
.ixg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:24px;padding:32px}
.ixg a{display:flex;flex-direction:column;gap:8px;font-size:13px}
.ixg span.im{aspect-ratio:1;background:var(--low);display:block;padding:10px;overflow:hidden}
.ixg img{width:100%;height:100%;object-fit:contain;display:block}
.ixg a:hover b{color:var(--red)}
.ixg b{font-weight:500}
.ixn{padding:0 32px 32px;color:var(--ink2);font-size:14px;margin:0}
.ixn a{text-decoration:underline;text-underline-offset:3px}
.zine{position:relative;z-index:1;background:var(--prim);color:var(--onprim);min-height:calc(100vh - 60px);display:flex;align-items:center}
.zine .c{width:100%}
.zine .cell{border-color:rgba(127,127,127,.35)}
.zine .g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr))}
.zine .l{grid-column:span 6;display:grid;place-items:center;padding:72px 32px;border-right:1px solid rgba(127,127,127,.35)}
.zcov{all:unset;box-sizing:border-box;position:relative;cursor:pointer;width:min(380px,78%);aspect-ratio:1;background:#0b0b0b;color:#fff;display:flex;flex-direction:column;justify-content:space-between;padding:22px;outline:1px solid rgba(127,127,127,.5);outline-offset:14px;box-shadow:0 0 0 var(--accent);transition:transform .4s cubic-bezier(.2,0,0,1),box-shadow .9s cubic-bezier(.2,0,0,1)}
.zcov img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.zcov:focus-visible{outline:2px solid var(--accent)}
.zcov:hover{transform:rotate(-2deg) translateY(-6px);box-shadow:18px 18px 0 var(--accent)}
/* the book opens inside the page */
.bk{width:min(1200px,100vw - 32px);height:min(860px,100vh - 32px);max-width:none;max-height:none;padding:0;border:0;background:#0b0b0b;color:#fff;display:none;grid-template-rows:auto 1fr}
.bk[open]{display:grid}
.bk::backdrop{background:rgba(11,11,11,.82)}
.bk .tb{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:10px 12px 10px 20px;border-bottom:1px solid rgba(255,255,255,.18)}
.bk .tb .mono{color:#fff;opacity:.8}
.bk .tb div{display:flex;align-items:center;gap:8px}
.bk .tb a{font:500 11px/14px var(--mono);letter-spacing:.6px;text-transform:uppercase;padding:9px 12px;border:1px solid rgba(255,255,255,.3)}
.bk .tb a:hover{border-color:#fff}
.bk .x{all:unset;cursor:pointer;width:38px;height:38px;display:grid;place-items:center;border:1px solid rgba(255,255,255,.3)}
.bk .x:hover{background:var(--accent);border-color:var(--accent);color:var(--onaccent)}
.bk .x:focus-visible{outline:2px solid #fff}
.bk .x svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:1.6}
.bk iframe{width:100%;height:100%;border:0;display:block}
.zcov b{font:700 38px/38px var(--disp);letter-spacing:-1.4px}
.zcov span{font:400 11px/14px var(--mono);letter-spacing:.6px;text-transform:uppercase}
.zine .r{grid-column:span 6;padding:48px 32px;display:flex;flex-direction:column;justify-content:center;gap:32px}
.zine .mono{color:inherit;opacity:.7}
.zine .idx{display:block;margin-bottom:8px}
.zine h2{font:700 56px/58px var(--disp);letter-spacing:-1.8px;margin:4px 0 0}
.zine .r p{font-size:17px;line-height:26px;margin:16px 0 0;max-width:46ch;opacity:.8}
.zine dl{margin:0;border-top:1px solid currentColor;max-width:480px}
.zine dl div{display:flex;justify-content:space-between;padding:12px 0;border-bottom:1px solid rgba(127,127,127,.45);font-size:14px}
.zine dd{margin:0}
.zine .acts{display:flex;flex-wrap:wrap;gap:16px}
.zine .btn{background:transparent;color:var(--onprim);border-color:rgba(127,127,127,.6)}
.zine .btn:hover{background:rgba(127,127,127,.18)}
.zine .btn.p{background:var(--onprim);color:var(--prim);border-color:var(--onprim)}
.zine .btn.p:hover{background:var(--accent);border-color:var(--accent);color:var(--onaccent)}
.lb{position:fixed;inset:0;z-index:60;background:#0b0b0b;color:#fff;display:none;grid-template-rows:auto 1fr auto}
.lb.on{display:grid}
.lb .tb{display:flex;justify-content:space-between;align-items:center;padding:14px 20px;font:400 12px/16px var(--mono);letter-spacing:.6px;text-transform:uppercase}
.lb .tb button,.lb .nv{all:unset;cursor:pointer;width:44px;height:44px;display:grid;place-items:center;border:1px solid rgba(255,255,255,.3)}
.lb .tb button:hover,.lb .nv:hover{border-color:#fff}
.lb .tb button:focus-visible,.lb .nv:focus-visible{outline:2px solid var(--accent)}
.lb .st2{position:relative;display:grid;place-items:center;padding:0 72px;min-height:0}
.lb img{max-width:100%;max-height:calc(100vh - 140px);object-fit:contain}
.lb .nv{position:absolute;top:50%;transform:translateY(-50%)}
.lb .pv{left:16px}.lb .nx{right:16px}
.lb .cp{padding:14px 20px;font:500 15px/20px var(--body)}
.lb svg{width:18px;height:18px;stroke:currentColor;fill:none;stroke-width:1.5}
@media(max-width:1000px){.zine .g{display:flex;flex-direction:column}.zine .r{display:contents}.zine .r>div:first-child{order:-1;padding:40px 32px 0}.zine .l{padding:48px 32px}.zine dl{margin:0 32px}.zine .acts{margin:24px 32px 48px}
 .pm .l,.pm .r,.zine .l,.zine .r{grid-column:span 12;border-right:0}.pm .r{border-top:1px solid var(--line)}.zine .r{border-top:1px solid rgba(127,127,127,.35)}
 .pl{padding:64px 24px;row-gap:24px}.pl .num,.pl .fig,.pl.tall .fig{grid-column:1 / -1}.pl .num{position:static;flex-direction:row;align-items:end;gap:20px;padding:0}.pl .num b{font-size:96px}.pl .num .t{border:0;padding:0}.pl .num .mono{display:none}
 .ix{position:static}.ixg{grid-template-columns:repeat(4,minmax(0,1fr))}.zine{min-height:0}}
@media(max-width:760px){.pm .l,.pm .r,.zine .r{padding:24px 20px}.pm h1{font-size:36px;line-height:40px}.pl{padding:48px 20px}.pl .num b{font-size:72px}.pl .num .t{font-size:20px;line-height:26px}.zine h2{font-size:36px;line-height:40px}.ixg{grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;padding:20px}.ixn{padding:0 20px 24px}.lb .st2{padding:0 8px}.lb .nv{top:auto;bottom:-56px;transform:none}.lb .pv{left:auto;right:72px}.lb .nx{right:20px}}
"""

PHOTO_JS = """<script>
(function(){
var reel=document.getElementById('reel'),sl=[].slice.call(reel.querySelectorAll('.sl')),th=[].slice.call(reel.querySelectorAll('.th')),
 cap=reel.querySelector('.cap'),pz=reel.querySelector('.pz'),stg=reel.querySelector('.stg'),
 RM=matchMedia('(prefers-reduced-motion:reduce)').matches,DUR=7000,cur=0,tm=null,paused=RM,hover=false,vis=true,lbOpen=false;
reel.style.setProperty('--dur',DUR+'ms');
function go(i,user){i=(i+sl.length)%sl.length;if(i===cur&&!user)return;
 sl.forEach(function(f,k){var on=k===i;f.classList.toggle('on',on);if(on)f.removeAttribute('aria-hidden');else f.setAttribute('aria-hidden','true');
  var b=f.querySelector('button');if(on)b.removeAttribute('tabindex');else b.setAttribute('tabindex','-1');
  var im=f.querySelector('img');if(k===(i+1)%sl.length)im.loading='eager'});
 th.forEach(function(b,k){b.classList.toggle('on',k===i);b.setAttribute('aria-current',String(k===i))});
 stg.classList.add('tr');clearTimeout(go.t);go.t=setTimeout(function(){stg.classList.remove('tr')},RM?600:2600);
 cap.classList.add('out');setTimeout(function(){cap.querySelector('b').textContent=sl[i].dataset.t;cap.querySelector('.mono').textContent=sl[i].dataset.s;cap.classList.remove('out')},700);
 var t=th[i];t.parentNode.scrollTo({left:t.offsetLeft-t.parentNode.clientWidth/2+t.offsetWidth/2,behavior:RM?'auto':'smooth'});
 cur=i;restart()}
function running(){return !paused&&!hover&&vis&&!lbOpen&&!document.hidden}
function restart(){clearTimeout(tm);reel.classList.remove('run');reel.classList.toggle('hold',!running());
 if(paused)return;void reel.offsetWidth;reel.classList.add('run');if(running())tm=setTimeout(function(){go(cur+1)},DUR)}
function hold(){clearTimeout(tm);reel.classList.toggle('hold',!running());if(running())restart()}
th.forEach(function(b,k){b.addEventListener('click',function(){go(k,true)})});
document.querySelectorAll('[data-go]').forEach(function(a){if(a.classList.contains('th'))return;a.addEventListener('click',function(){go(+a.dataset.go,true);var d=a.closest('details');if(d)d.open=false})});
pz.addEventListener('click',function(){paused=!paused;pz.textContent=paused?'Play':'Pause';pz.setAttribute('aria-pressed',String(paused));restart()});
if(RM){pz.textContent='Play';pz.setAttribute('aria-pressed','true')}
stg.addEventListener('mouseenter',function(){hover=true;hold()});stg.addEventListener('mouseleave',function(){hover=false;restart()});
document.addEventListener('visibilitychange',restart);
new IntersectionObserver(function(e){vis=e[0].isIntersecting;restart()},{threshold:.25}).observe(stg);
stg.addEventListener('keydown',function(e){if(e.key==='ArrowLeft'){go(cur-1,true);sl[cur].querySelector('button').focus()}if(e.key==='ArrowRight'){go(cur+1,true);sl[cur].querySelector('button').focus()}});
var sx=null;stg.addEventListener('touchstart',function(e){sx=e.touches[0].clientX},{passive:true});
stg.addEventListener('touchend',function(e){if(sx===null)return;var d=e.changedTouches[0].clientX-sx;if(Math.abs(d)>50)go(cur+(d<0?1:-1),true);sx=null});
/* full-screen viewer */
var its=sl.map(function(f){return f.querySelector('button')});
var lb=document.getElementById('lb'),im=lb.querySelector('img'),cp=lb.querySelector('.cp'),no=lb.querySelector('.no'),lc=0,last=null;
function show(i){lc=(i+its.length)%its.length;var b=its[lc];im.src=b.dataset.full;im.alt=b.querySelector('img').alt;
cp.textContent=b.dataset.title;no.textContent=sl[lc].dataset.s}
function open(i){last=document.activeElement;lbOpen=true;hold();lb.classList.add('on');document.body.style.overflow='hidden';show(i);lb.querySelector('.x').focus()}
function close(){lb.classList.remove('on');document.body.style.overflow='';im.removeAttribute('src');lbOpen=false;go(lc,true);if(last)its[lc].focus()}
its.forEach(function(b,i){b.addEventListener('click',function(){open(i)})});
lb.querySelector('.x').addEventListener('click',close);
lb.querySelector('.pv').addEventListener('click',function(){show(lc-1)});
lb.querySelector('.nx').addEventListener('click',function(){show(lc+1)});
lb.querySelector('.st2').addEventListener('click',function(e){if(e.target===this)close()});
document.addEventListener('keydown',function(e){if(!lb.classList.contains('on'))return;if(e.key==='Escape')close();if(e.key==='ArrowLeft')show(lc-1);if(e.key==='ArrowRight')show(lc+1)});
var x0=null;lb.addEventListener('touchstart',function(e){x0=e.touches[0].clientX},{passive:true});
lb.addEventListener('touchend',function(e){if(x0===null)return;var d=e.changedTouches[0].clientX-x0;if(Math.abs(d)>50)show(lc+(d<0?1:-1));x0=null});
restart();
})();
</script>"""


def build_photo():
    num = {f: i for i, f in enumerate(ORDER, 1)}
    thumbs, slides = [], []
    for k, f in enumerate(ORDER):
        t, ser, alt, w, h = PH[f]
        thumbs.append(f'<button type="button" class="th{" on" if k == 0 else ""}" data-go="{k}" aria-label="Show {E(t)}" aria-current="{"true" if k == 0 else "false"}">'
                      f'<img src="img/photo/{f}-s.jpg" alt="" loading="lazy"><i aria-hidden="true"></i></button>')
        slides.append(f'<figure class="sl{" on" if k == 0 else ""}" data-t="{E(t)}" data-s="{E(ser)}"{"" if k == 0 else " aria-hidden=\"true\""}>'
                      f'<button type="button" data-full="img/photo/{f}.jpg" data-title="{E(t)}" data-n="{k + 1:02d}" aria-label="Enlarge {E(t)}"{"" if k == 0 else " tabindex=\"-1\""}>'
                      f'<img src="img/photo/{f}.jpg" width="{w}" height="{h}" alt="{E(alt)}" loading="{"eager" if k == 0 else "lazy"}"></button></figure>')
    toc = "".join(f'<li><a href="#reel" data-go="{num[f] - 1}"><span>{E(PH[f][0])}</span><span class="mono">{num[f]:02d}</span></a></li>' for f in ORDER)
    buy = ZINE_BUY or "#zine"
    body = f"""<main id="photo">
<section class="pm"><div class="c"><div class="cell g">
 <div class="l"><div class="row1"><span class="mono">Archive / photography</span><span class="plus" aria-hidden="true">+</span></div>
  <h1>Photo</h1>
  <p>Landscapes, structures, street scenes and framed details. A sequence, to be read in order, like the pages of a book.</p>
  <a class="bkn" href="#zine"><span class="bi"><img data-fb src="{ZINE_COVER}" alt=""></span><span class="bt"><span class="mono">Latest book</span><b>Structured structures</b></span><svg class="ar" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14M6 13l6 6 6-6"/></svg></a></div>
 <div class="r"><details class="toc"><summary><span class="mono">Contents</span><span class="mono">{len(ORDER):02d} photographs</span><svg class="ar" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></summary><ol>{toc}</ol></details></div>
</div></div></section>
<section class="reel" id="reel" aria-roledescription="carousel" aria-label="Photographs"><div class="c"><div class="cell">
 <h2 class="sr-only">Photographs</h2>
 <div class="ths" role="group" aria-label="Choose a photograph">{"".join(thumbs)}</div>
 <div class="stg">{"".join(slides)}<div class="vig" aria-hidden="true"></div><div class="grn" aria-hidden="true"></div>
  <div class="cap" aria-live="polite"><b>{E(PH[ORDER[0]][0])}</b><span class="mono">{E(PH[ORDER[0]][1])}</span></div>
  <button class="pz mono" type="button" aria-pressed="false">Pause</button></div>
 <p class="ixn">Click a photograph to see it full screen.</p>
</div></div></section>
<section class="zine" id="zine"><div class="c"><div class="cell g">
 <div class="l"><button class="zcov" type="button" data-book aria-haspopup="dialog" aria-label="Read the book Structured structures"><span>Ian Cecil Scott</span><b>Structured structures</b><span>Book</span><img data-fb src="{ZINE_COVER}" alt=""></button></div>
 <div class="r"><div><span class="idx">.02</span><span class="mono">Latest book · self-published</span><h2>Structured structures</h2>
  <p>A self-published photobook. Leaf through it here, then order your printed copy.</p></div>
  <dl><div><dt class="mono">Edition</dt><dd>Self-published</dd></div><div><dt class="mono">Format</dt><dd>Square photobook</dd></div><div><dt class="mono">Read</dt><dd>Online flipbook</dd></div></dl>
  <div class="acts"><a class="btn p" href="{buy}"{' target="_blank" rel="noopener"' if ZINE_BUY else ''}>Buy the book {AR}</a><button class="btn" type="button" data-book aria-haspopup="dialog">Read online</button></div></div>
</div></div></section>
<dialog class="bk" id="book" aria-label="Structured structures, flipbook">
 <div class="tb"><span class="mono">Structured structures — Ian Cecil Scott</span><div><a href="{ZINE}" target="_blank" rel="noopener">Open full screen</a><button class="x" type="button" aria-label="Close the book"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19"/></svg></button></div></div>
 <iframe title="Structured structures, flipbook" allow="fullscreen" allowfullscreen></iframe>
</dialog>
<script>
(function(){{var d=document.getElementById("book"),f=d&&d.querySelector("iframe");if(!d)return;
 document.querySelectorAll("[data-book]").forEach(function(b){{b.addEventListener("click",function(){{if(!f.src)f.src="{ZINE}";if(d.showModal)d.showModal();else location.href="{ZINE}"}})}});
 d.querySelector(".x").addEventListener("click",function(){{d.close()}});
 d.addEventListener("click",function(e){{if(e.target===d)d.close()}});
 document.querySelectorAll("img[data-fb]").forEach(function(i){{function k(){{i.remove()}}if(i.complete&&!i.naturalWidth)k();else i.addEventListener("error",k)}});
}})();
</script>
</main>
<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="Photo viewer">
 <div class="tb"><span class="no"></span><button class="x" type="button" aria-label="Close"><svg viewBox="0 0 24 24"><path d="M5 5l14 14M19 5L5 19"/></svg></button></div>
 <div class="st2"><img alt=""><button class="nv pv" type="button" aria-label="Previous photo"><svg viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg></button><button class="nv nx" type="button" aria-label="Next photo"><svg viewBox="0 0 24 24"><path d="M9 5l7 7-7 7"/></svg></button></div>
 <div class="cp"></div>
</div>
{PHOTO_JS}
"""
    page("photo.html", "photo", "Photo — Ian Cecil Scott",
         "Photography by Ian Cecil Scott: a sequence of landscapes, structures and framed details, and the self-published zine Structured structures.",
         PHOTO_CSS, body)



# ---------------------------------------------------------------- podcast (ScientificHi-Fi on Scientificast)
# The episodes live in podcast.json. A GitHub Action (tools/update_podcast.py) adds new ones from the feed;
# "start" is the second at which the ScientificHi-Fi segment begins (null = play from the top).
POD = json.loads((ROOT / "podcast.json").read_text())
EPS = sorted(POD["episodes"], key=lambda e: e["n"], reverse=True)
MONTHS = "January February March April May June July August September October November December".split()

def _date(d):
    y, m, dd = d.split("-")
    return f"{int(dd)} {MONTHS[int(m) - 1]} {y}"

def _hms(s):
    s = int(s or 0)
    h, m, x = s // 3600, s % 3600 // 60, s % 60
    return f"{h}:{m:02d}:{x:02d}" if h else f"{m}:{x:02d}"

PLAY_IC = '<svg class="ipl" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l10.5-6.5z"/></svg><svg class="ipa" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h3.5v14H7zM13.5 5H17v14h-3.5z"/></svg>'
SKIP_B = '<svg viewBox="0 0 24 24" aria-hidden="true"><path class="s" d="M9 4.5 5.5 8 9 11.5"/><path class="s" d="M5.8 8H13a6 6 0 1 1-6 6"/><text x="13" y="16.6">10</text></svg>'
SKIP_F = '<svg viewBox="0 0 24 24" aria-hidden="true"><path class="s" d="M15 4.5 18.5 8 15 11.5"/><path class="s" d="M18.2 8H11a6 6 0 1 0 6 6"/><text x="11" y="16.6">10</text></svg>'

def _wave(seed, n=140):
    """A stylised half waveform: bars rising from the baseline, the same every time for one episode."""
    import random
    r = random.Random(seed)
    env, out = 0.5, []
    for i in range(n):
        env += (r.random() - 0.5) * 0.35
        env = min(0.95, max(0.3, env))
        h = env * (0.45 + 0.55 * r.random())
        if r.random() < 0.05:
            h *= 0.25  # a breath
        out.append(max(0.08, min(1.0, h)))
    bars = "".join(f'<rect x="{i * 3}" y="{(1 - h) * 32:.1f}" width="2" height="{h * 32:.1f}"/>' for i, h in enumerate(out))
    return f'<svg viewBox="0 0 {n * 3 - 1} 32" preserveAspectRatio="none" aria-hidden="true">{bars}</svg>'

def _player(e):
    st = e.get("start") or 0
    tm = f"Segment at {_hms(st)}" if st else f"0:00 / {_hms(e['dur'])}"
    mk = '<span class="mk" title="ScientificHi-Fi starts here"></span>' if st else ""
    wv = _wave(e["mp3"])
    return (f'<div class="ply" data-src="{E(e["mp3"])}" data-start="{st}" data-dur="{e["dur"]}" data-label="ScientificHi-Fi {e["n"]:02d}" data-title="{E(e["topic"])}">'
            f'<div class="ctl"><button class="sk" type="button" data-skip="-10" aria-label="Back 10 seconds">{SKIP_B}</button>'
            f'<button class="pp" type="button" aria-label="Play" aria-pressed="false">{PLAY_IC}</button>'
            f'<button class="sk" type="button" data-skip="10" aria-label="Forward 10 seconds">{SKIP_F}</button></div>'
            f'<div class="trk" role="slider" tabindex="0" aria-label="Position in the episode" aria-valuemin="0" aria-valuemax="{e["dur"]}" aria-valuenow="{st}">'
            f'<span class="wv">{wv}</span><span class="fill"><span class="wv">{wv}</span></span>{mk}</div>'
            f'<span class="tm mono">{tm}</span></div>')

def _meta(e):
    bits = [_date(e["date"]), f'Scientificast {e["ep"]}', f'<i lang="it">{E(e["ep_title"])}</i>']
    if e.get("with"):
        bits.append(f'with {E(e["with"])}')
    return " · ".join(bits)

def _refs(e):
    if not e.get("refs"):
        return ""
    li = "".join(f'<li><a href="{E(u)}" target="_blank" rel="noopener">{E(t)}</a></li>' for t, u in e["refs"])
    return f'<details class="refs"><summary><span class="mono">References</span><span class="mono">{len(e["refs"])}</span><span class="ic" aria-hidden="true"></span></summary><ol>{li}</ol></details>'

SCL = '<span class="scl" role="img" aria-label="Scientificast"></span>'

POD_CSS = """
.shd{display:flex;align-items:flex-end;justify-content:space-between;gap:24px;padding:32px;border-bottom:1px solid var(--line)}
.shd .t{display:flex;align-items:baseline;gap:24px}.shd .t>div{display:flex;flex-direction:column;gap:4px}
@media(max-width:760px){.shd{padding:24px 20px}}
.scl{display:inline-block;flex:none;width:46px;height:42px;background:url(https://www.scientificast.it/blog/wp-content/uploads/2018/09/Logo-sito1.png) right center/auto 42px no-repeat}
.scl.s{width:24px;height:22px;background-size:auto 22px}
.ph1{display:grid;grid-template-columns:repeat(12,minmax(0,1fr))}
.ph1 .l{grid-column:span 8;padding:32px;border-right:1px solid var(--line);display:flex;flex-direction:column;gap:16px}
.ph1 h1{display:flex;align-items:center;gap:18px;font:700 64px/66px var(--disp);letter-spacing:-2px;margin:8px 0 0}
.ph1 .l p{font-size:17px;line-height:26px;color:var(--ink2);margin:0;max-width:60ch}
.ph1 .lk{display:flex;flex-wrap:wrap;gap:8px 24px;margin-top:8px}
.ph1 .r{grid-column:span 4;padding:32px;display:flex;flex-direction:column;justify-content:flex-end}
.ph1 dl{margin:0;border-top:1px solid var(--prim)}
.ph1 dl div{display:flex;justify-content:space-between;gap:16px;padding:11px 0;border-bottom:1px solid var(--line);font-size:14px}
.ph1 dd{margin:0;text-align:right}
.lat{border-top:1px solid var(--line);display:grid;grid-template-columns:repeat(12,minmax(0,1fr))}
.lat .n{grid-column:span 4;padding:32px;display:flex;flex-direction:column;gap:10px}
.lat .n b{font:700 clamp(120px,13vw,210px)/.82 var(--disp);letter-spacing:-.06em;color:var(--accent);font-variant-numeric:tabular-nums;margin-left:-.04em}
.lat .tx{grid-column:span 8;padding:32px;border-left:1px solid var(--line);background:var(--lowest);display:flex;flex-direction:column;gap:20px}
.lat h2{font:700 44px/48px var(--disp);letter-spacing:-1.2px;margin:0;text-wrap:balance;max-width:20ch}
.lat .mt,.eps .mt{font-size:14px;line-height:21px;color:var(--ink2);margin:0}
.lat p.sm{font-size:17px;line-height:26px;margin:0;max-width:62ch}
.lat .acts{display:flex;flex-wrap:wrap;gap:16px;align-items:center}
.eps{border-top:1px solid var(--line)}
.ep{display:grid;grid-template-columns:7em minmax(0,1fr) minmax(0,26em);gap:24px;padding:28px 32px;border-top:1px solid var(--line);scroll-margin-top:60px}
.ep:first-of-type{border-top:0}
.ep .no{font:700 44px/44px var(--disp);letter-spacing:-1.2px;color:var(--accent);font-variant-numeric:tabular-nums}
.ep h3{font:600 24px/30px var(--disp);letter-spacing:-.4px;margin:0 0 6px}
.ep .sm{font-size:14px;line-height:21px;color:var(--ink2);margin:8px 0 0;max-width:62ch}
.ep .side{display:flex;flex-direction:column;gap:14px}
.refs{border-top:1px solid var(--line)}
.refs summary{list-style:none;cursor:pointer;display:grid;grid-template-columns:1fr auto 28px;align-items:center;gap:12px;padding:10px 0}
.refs summary::-webkit-details-marker{display:none}
.refs summary:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.refs .ic{width:28px;height:28px;border:1px solid currentColor;position:relative}
.refs .ic::before,.refs .ic::after{content:"";position:absolute;left:50%;top:50%;width:10px;height:1.5px;margin:-.75px 0 0 -5px;background:currentColor;transition:transform .3s cubic-bezier(.2,0,0,1)}
.refs .ic::after{transform:rotate(90deg)}
.refs[open] .ic::after{transform:rotate(0)}
.refs ol{margin:0;padding:0 0 12px 1.4em;font-size:13px;line-height:19px;display:grid;gap:6px}
.refs a{text-decoration:underline;text-decoration-color:var(--line);text-underline-offset:3px}
.refs a:hover{color:var(--red);text-decoration-color:currentColor}
.bsf{border-top:1px solid var(--line);display:grid;grid-template-columns:repeat(12,minmax(0,1fr))}
.bsf .l{grid-column:span 4;padding:32px}
.bsf .r{grid-column:span 8;padding:32px;border-left:1px solid var(--line);display:flex;flex-direction:column;gap:12px}
.bsf h2{font:700 34px/38px var(--disp);letter-spacing:-.8px;margin:0}
@media(max-width:1000px){.ph1 .l,.ph1 .r,.lat .n,.lat .tx{grid-column:span 12;border:0}.ph1 .r,.lat .tx{border-top:1px solid var(--line)}.lat .n{flex-direction:row;align-items:end;gap:20px}.lat .n b{font-size:96px}
 .ep{grid-template-columns:5em minmax(0,1fr)}.ep .side{grid-column:1 / -1}}
@media(max-width:760px){.ph1 .l,.ph1 .r,.lat .n,.lat .tx,.ep{padding:24px 20px}.ph1 h1{font-size:40px;line-height:44px}.lat h2{font-size:30px;line-height:34px}.ep{grid-template-columns:1fr;gap:10px}.ep .no{font-size:32px;line-height:32px}}
"""

def build_podcast():
    s = POD["show"]
    L = EPS[0]
    fe = POD.get("featured")
    feat = ""
    if fe:
        feat = f"""<section class="c"><div class="cell bsf"><div class="l"><span class="mono">{E(fe.get("label", "Featured"))}</span></div>
 <div class="r"><span class="mono">{E(fe.get("outlet", ""))} · {E(fe.get("date", ""))}</span><h2>{E(fe["title"])}</h2><p class="mt">{E(fe.get("summary", ""))}</p>
 <a class="more" href="{E(fe["url"])}" target="_blank" rel="noopener">{E(fe.get("cta", "Read"))} {AR}</a></div></div></section>"""
    rows = "".join(f"""<article class="ep" id="ep-{e['n']:02d}">
 <span class="no">{e['n']:02d}</span>
 <div><h3>{E(e['topic'])}</h3><p class="mt">{_meta(e)}</p><p class="sm">{E(e['summary'])}</p></div>
 <div class="side">{_player(e)}{_refs(e)}<a class="more" href="{E(e['link'])}" target="_blank" rel="noopener">Episode page {AR}</a></div>
</article>""" for e in EPS)
    body = f"""<main id="podcast">
<section><div class="c"><div class="cell ph1">
 <div class="l"><div class="row1"><span class="mono">Podcast / science of sound</span><span class="plus" aria-hidden="true">+</span></div>
  <h1>ScientificHi-Fi {SCL}</h1>
  <p>A monthly segment on sound inside Scientificast, the Italian science podcast. Each episode follows one sound, from a research paper or a forgotten piece of history, to what it tells us about listening. Every episode comes with its references.</p>
  <div class="lk"><a class="more" href="{E(s['site'])}" target="_blank" rel="noopener">Scientificast {AR}</a><a class="more" href="{E(s['spreaker'])}" target="_blank" rel="noopener">Spreaker {AR}</a><a class="more" href="{E(s['apple'])}" target="_blank" rel="noopener">Apple Podcasts {AR}</a></div></div>
 <div class="r"><dl><div><dt class="mono">Show</dt><dd>Scientificast</dd></div><div><dt class="mono">Language</dt><dd>Italian</dd></div><div><dt class="mono">Since</dt><dd>May 2026</dd></div><div><dt class="mono">Rhythm</dt><dd>Monthly</dd></div><div><dt class="mono">Episodes</dt><dd>{len(EPS)}</dd></div></dl></div>
</div></div></section>
{feat}
<section><div class="c"><div class="cell lat">
 <div class="n"><span class="mono">Latest episode</span><b>{L['n']:02d}</b></div>
 <div class="tx"><h2>{E(L['topic'])}</h2><p class="mt">{_meta(L)}</p><p class="sm">{E(L['summary'])}</p>{_player(L)}{_refs(L)}
  <div class="acts"><a class="more" href="{E(L['link'])}" target="_blank" rel="noopener">Episode page {AR}</a></div></div>
</div></div></section>
<section class="eps"><div class="c"><div class="cell"><div class="shd"><div class="t"><span class="idx">.02</span><div><span class="mono">Archive</span><h2 class="h2">All episodes</h2></div></div><span class="mono">In Italian</span></div>
 {rows}</div></div></section>
</main>
"""
    page("podcast.html", "podcast", "ScientificHi-Fi, podcast — Ian Cecil Scott",
         "ScientificHi-Fi, Ian Cecil Scott's monthly segment on sound in the Italian science podcast Scientificast: every episode with its references.",
         POD_CSS, body)

# Recent, on Home: the two latest podcast episodes (automatic) plus these milestones, newest first.
# Add a line here for news (date as YYYY-MM or YYYY): e.g. the RTÉ Brainstorm article when it is out.
NEWS = [
    ("2026-10", "PhD in Music Composition conferred, TU Dublin: <i>Sculpting sound through space and tempo</i>", "research.html#thesis"),
    ("2026-06", "Paper at the Linux Audio Conference 2026, Maynooth: an open-source VR environment for spatial music", "research.html#publications"),
    ("2025-12", "Teaching assistant at Queen’s University Belfast, Experimental Popular Musics", "research.html#teaching"),
    ("2025", "Article in <i>eLife</i>: how spontaneous attention shapes melody in polyphonic listening", "research.html#publications"),
]
_MON = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()

def _when(d):
    return f"{_MON[int(d[5:7]) - 1]} {d[:4]}" if len(d) >= 7 else d[:4]

def recent_html():
    items = [(e["date"][:7], f"ScientificHi-Fi {e['n']:02d}: {E(e['topic'])}", f"podcast.html#ep-{e['n']:02d}") for e in EPS[:2]]
    items += NEWS
    items = sorted(items, key=lambda x: x[0], reverse=True)[:6]
    rows = "".join(f'<li><a href="{h}"><span class="mono">{_when(d)}</span><span class="tx">{t}</span><span class="ib">{AR}</span></a></li>' for d, t, h in items)
    return f"""<section class="recent" aria-labelledby="recent-h"><div class="c"><div class="cell g">
 <div class="hd"><span class="mono">Activity</span><h2 class="h2" id="recent-h">Recent</h2></div>
 <ul>{rows}</ul>
</div></div></section>"""

LATEST_CSS = """
.recent{border-bottom:1px solid var(--line)}
.recent .g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr))}
.recent .hd{grid-column:span 3;padding:28px 32px;border-right:1px solid var(--line);display:flex;flex-direction:column;gap:4px}
.recent ul{grid-column:span 9;list-style:none;margin:0;padding:0}
.recent li+li{border-top:1px solid var(--line)}
.recent a{display:grid;grid-template-columns:88px minmax(0,1fr) auto;align-items:center;gap:20px;padding:14px 32px;transition:color .12s}
.recent a:hover{color:var(--red)}
.recent .tx{font-size:15px;line-height:22px}
.recent .ib{display:inline-flex;color:var(--ink2)}
@media(max-width:1000px){.recent .hd,.recent ul{grid-column:span 12;border-right:0}.recent .hd{border-bottom:1px solid var(--line)}}
@media(max-width:760px){.recent .hd{padding:24px 20px}.recent a{grid-template-columns:72px minmax(0,1fr);gap:12px;padding:12px 20px;align-items:start}.recent .ib{display:none}}
.latest{border-bottom:1px solid var(--line)}
.latest .g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr))}
.latest .p{grid-column:span 8;padding:28px 32px;display:flex;flex-direction:column;gap:14px;border-right:1px solid var(--line)}
.latest .hd2{display:flex;align-items:center;justify-content:space-between;gap:16px}
.latest .hd2 span{display:inline-flex;align-items:center;gap:10px}
.latest h2{font:600 28px/34px var(--disp);letter-spacing:-.6px;margin:0;text-wrap:balance}
.latest h2 a:hover{color:var(--red)}
.latest .mt{font-size:14px;line-height:21px;color:var(--ink2);margin:0}
.latest .b{grid-column:span 4;padding:28px 32px;display:flex;align-items:center;gap:20px;background:var(--lowest)}
.latest .b .bi{width:96px;height:96px;flex:none;background:#0b0b0b;box-shadow:8px 8px 0 var(--accent);transition:box-shadow .6s cubic-bezier(.2,0,0,1);overflow:hidden}
.latest .b:hover .bi{box-shadow:0 0 0 var(--accent)}
.latest .b .bi img{width:100%;height:100%;object-fit:cover}
.latest .b b{display:block;font:600 22px/26px var(--disp);letter-spacing:-.4px;margin:4px 0 8px}
@media(max-width:1000px){.latest .p,.latest .b{grid-column:span 12;border-right:0}.latest .b{border-top:1px solid var(--line)}}
@media(max-width:760px){.latest .p,.latest .b{padding:24px 20px}.latest h2{font-size:22px;line-height:28px}}
"""

def latest_html():
    L = EPS[0]
    return f"""<style>{LATEST_CSS}</style>
<section class="latest" aria-label="Latest"><div class="c"><div class="cell g">
 <div class="p"><div class="hd2"><span class="mono">{SCL.replace('class="scl"', 'class="scl s"')}Latest · ScientificHi-Fi {L['n']:02d}</span><a class="more" href="podcast.html">All episodes {AR}</a></div>
  <h2><a href="podcast.html#ep-{L['n']:02d}">{E(L['topic'])}</a></h2><p class="mt">{_meta(L)}</p>{_player(L)}</div>
 <a class="b" href="photo.html#zine"><span class="bi"><img data-fb src="{ZINE_COVER}" alt=""></span><span><span class="mono">Latest book</span><b>Structured structures</b><span class="more">Read online {AR}</span></span></a>
</div></div></section>
{recent_html()}
<script>document.querySelectorAll('.latest img[data-fb]').forEach(function(i){{function k(){{i.remove()}}if(i.complete&&!i.naturalWidth)k();else i.addEventListener('error',k)}});</script>
"""

PODROW = ("2026–", "ScientificHi-Fi, podcast segment on Scientificast",
          f"Monthly segment on sound in the Italian science podcast Scientificast, with references for every episode. {len(EPS)} episodes so far.", "Podcast")

# ---------------------------------------------------------------- structured data, page by page
def ld_work(w):
    url = SITE + w["slug"] + ".html"
    node = {"@type": "MusicComposition", "@id": url + "#work", "name": w["title"], "url": url,
            "composer": ME_REF, "description": w["p1"], "genre": "Contemporary classical music", "keywords": w.get("instr", "")}
    if year_of(w["year"]): node["dateCreated"] = year_of(w["year"])
    if w.get("hero"): node["image"] = SITE + w["hero"]
    if w.get("premiere"):
        node["firstPerformance"] = {"@type": "Event", "name": f'{w["title"]}, first performance', "description": w["premiere"]}
    ctx = w.get("context", "")
    if "TU Dublin" in ctx: node["sourceOrganization"] = org("tud")
    if "Passignano" in ctx: node["funder"] = org("passignano")
    return ld(node)

def ld_music():
    return ld({"@type": "ItemList", "name": "Selected works by Ian Cecil Scott",
               "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": w["title"], "url": SITE + w["slug"] + ".html"}
                                   for i, w in enumerate(WORKS)]})

def ld_research():
    return ld({"@type": "Thesis", "name": "Sculpting sound through space and tempo",
               "alternativeHeadline": "3D Orchestration: Immersive Analogue Composition Applied to Theatre and Media",
               "author": ME_REF, "inSupportOf": "PhD in Music Composition", "sourceOrganization": org("tud"), "funder": org("irc"),
               "url": THESIS, "inLanguage": "en", "about": ["Spatial audio", "Immersive audio", "Orchestration", "3D orchestration"]})

# for the credits on the Media page: which names are TV channels, which are production companies
CHANNELS = {"TeleRegione Toscana", "RTV38"}
PRODUCERS = ("Pagliai Film Group", "Ecoframes Film & TV", "Ecoframes", "The Branding Crew", "Casalpiano Studios",
             "Film in Tuscany", "Fair Play Productions", "Centro Il Garage", "Scuola Internazionale Comics", "Bomba Production & Helios Film")
CLIENTS = {"TCIN": "Trinity College Institute of Neuroscience", "Neuroscience Ireland": "Neuroscience Ireland",
           "FoundCog": "Trinity College Dublin", "Ferretti Singapore": "Ferretti Group", "Ferretti Yachts": "Ferretti Group",
           "Riva Yachts": "Riva", "Riva": "Riva", "Vetreria Etrusca": "Vetreria Etrusca", "La nostra vacanza": "Solo Affitti",
           "Villa Monsoglio": "Villa Monsoglio", "Veneto Banca": "Veneto Banca", "Senzatomica": "Senzatomica"}

def _credit(t, d, y, typ, extra=None):
    parts = [p.strip() for p in d.split("·")]
    node = {"@type": typ, "name": t, "musicBy": ME_REF, "genre": re.sub(r"\s+for\s+.*$", "", parts[0])}
    if year_of(y): node["dateCreated"] = year_of(y)
    dirs = [n.strip() for p in parts if p.startswith("dir. ") for n in p[5:].split(",")]
    if dirs: node["director"] = [{"@type": "Person", "name": n} for n in dirs]
    prods = [p for p in parts if p in PRODUCERS or p.startswith("Ecoframes")]
    if prods: node["productionCompany"] = [org(p) for p in prods]
    chans = [p for p in parts if p in CHANNELS]
    if "for Sky Arte" in parts[0]: chans.append("skyarte")
    if chans: node["publisher"] = [org(c) for c in chans]
    node.update(extra or {})
    return node

def ld_media():
    nodes = []
    for t, d, y in FILMS:
        nodes.append(_credit(t, d, y, "Movie", {"publisher": [org("sky")]} if t.startswith("Paolo Rossi") else None))
    for t, d, y in CAMPAIGNS:
        n = _credit(t, d, y, "CreativeWork", {"genre": "Campaign film"})
        if t in CLIENTS: n["sponsor"] = org(CLIENTS[t])
        if "author, composer, director" in d: n["author"] = ME_REF; n["director"] = ME_REF
        nodes.append(n)
    for t, d, y in FORMATS:
        nodes.append(_credit(t, d, y, "TVSeries", {"genre": "Television format"}))
    for t, d, y in GAMES:
        if "game" in d.lower(): nodes.append(_credit(t, d, y, "VideoGame", {"genre": "Video game"}))
    nodes += [
        {"@type": "MusicAlbum", "name": "SteamPunk", "byArtist": ME_REF, "producer": ME_REF, "numTracks": 20, "datePublished": "2014-02-26",
         "albumProductionType": "https://schema.org/StudioAlbum",
         "albumRelease": {"@type": "MusicRelease", "name": "SteamPunk", "catalogNumber": "DNB 791",
                          "recordLabel": {"@type": "Organization", "name": "Deneb Records", "parentOrganization": org("flipper")}},
         "sameAs": ["https://music.apple.com/us/album/steampunk/838748387", "https://open.spotify.com/album/28tZ2JYkzDF9w5XLHcvX7w", "https://www.youtube.com/watch?v=kH9T8km45jY"]},
        {"@type": "MusicAlbum", "name": "Tale of a Dark Fate", "dateCreated": "2017",
         "byArtist": {"@type": "MusicGroup", "name": "L’Albero del Veleno"}, "contributor": ME_REF,
         "albumRelease": {"@type": "MusicRelease", "name": "Tale of a Dark Fate", "recordLabel": {"@type": "Organization", "name": "Black Widow Records"}}},
        {"@type": "MusicAlbum", "name": "Da Perfetto Nessuno", "dateCreated": "2017", "albumReleaseType": "https://schema.org/EPRelease",
         "byArtist": {"@type": "MusicGroup", "name": "Drega"}, "producer": ME_REF},
        {"@type": "MusicRecording", "name": "Magoo Sounds Good", "dateCreated": "2017",
         "byArtist": {"@type": "MusicGroup", "name": "Strawberry Overdrive"}, "contributor": ME_REF},
    ]
    return ld(*nodes)

def ld_podcast():
    show = POD["show"]
    series_id = SITE + "podcast.html#scientificast"
    series = {"@type": "PodcastSeries", "@id": series_id, "name": show["parent"], "url": show["site"], "inLanguage": "it",
              "sameAs": [u for u in (show.get("spreaker"), show.get("apple")) if u]}
    segment = {"@type": "CreativeWorkSeries", "name": show["name"], "url": SITE + "podcast.html", "author": ME_REF,
               "isPartOf": {"@id": series_id}, "inLanguage": "it", "about": "Sound, music and science"}
    eps = []
    for e in EPS:
        ep = {"@type": "PodcastEpisode", "name": f'Scientificast {e["ep"]}: {e["ep_title"]}', "episodeNumber": str(e["ep"]),
              "datePublished": e["date"], "url": e["link"], "partOfSeries": {"@id": series_id}, "inLanguage": "it",
              "about": e["topic"], "contributor": ME_REF}
        if e.get("mp3"):
            ep["associatedMedia"] = {"@type": "MediaObject", "contentUrl": e["mp3"], "encodingFormat": "audio/mpeg",
                                     **({"duration": f'PT{int(e["dur"])}S'} if str(e.get("dur", "")).isdigit() else {})}
        eps.append(ep)
    return ld(series, segment, *eps)

def ld_lab():
    nodes = []
    for L in LAB:
        url = next((h for t, h in L["links"] if h.startswith("lab/")), None)
        n = {"@type": "SoftwareApplication", "name": L["name"], "applicationCategory": "MultimediaApplication",
             "operatingSystem": "Web browser" if (url or L["src"] == "foto") else "Windows, macOS", "author": ME_REF, "description": L["what"],
             "url": SITE + (url or f'lab.html#{L["id"]}'), "isAccessibleForFree": True}
        if year_of(L.get("year")): n["dateCreated"] = year_of(L["year"])
        if L.get("download"):
            d = L["download"][0]
            n["downloadUrl"] = d if d.startswith("http") else SITE + d
        if L.get("code"): n["sameAs"] = [L["code"]]
        nodes.append(n)
    return ld(*nodes)

def ld_photo():
    return ld({"@type": "Book", "name": "Structured structures", "author": ME_REF, "url": ZINE, "genre": "Photography"},
              {"@type": "CollectionPage", "name": "Photography by Ian Cecil Scott", "url": SITE + "photo.html", "author": ME_REF})

def ld_about():
    return ld(WEBSITE, {"@type": "ProfilePage", "url": SITE + "about.html", "mainEntity": {"@id": ME}}, PERSON)

LD_PAGES = {"music.html": ld_music, "research.html": ld_research, "media.html": ld_media, "podcast.html": ld_podcast,
            "lab.html": ld_lab, "photo.html": ld_photo}

# ---------------------------------------------------------------- 404, sitemap, robots
NOTFOUND_CSS = """
.nf{display:grid;grid-template-columns:repeat(12,minmax(0,1fr))}
.nf .l{grid-column:span 8;padding:64px 32px;border-right:1px solid var(--line);display:flex;flex-direction:column;gap:20px}
.nf .r{grid-column:span 4;padding:64px 32px;display:flex;align-items:flex-end}
.nf h1{font:700 120px/1 var(--disp);letter-spacing:-4px;margin:0}
.nf p{margin:0;max-width:52ch;color:var(--ink2)}
.nf .lk{display:flex;flex-wrap:wrap;gap:12px}
@media(max-width:760px){.nf .l,.nf .r{grid-column:span 12;border-right:0;padding:40px 20px}.nf h1{font-size:72px}}
"""

def build_404():
    links = "".join(f'<a class="btn" href="{h}">{t} {AR}</a>' for k, t, h in NAV if k != "home")
    body = f'''<main id="notfound"><section><div class="c"><div class="cell nf">
 <div class="l"><span class="mono">Error 404 / page not found</span><h1>404</h1>
  <p>This page doesn’t exist, or it has moved. Everything is still reachable from the home page.</p>
  <div><a class="btn p" href="index.html">Back to the home page {AR}</a></div></div>
 <div class="r"><div class="lk">{links}</div></div>
</div></div></section></main>
'''
    page("404.html", "", "Page not found — Ian Cecil Scott", "This page of Ian Cecil Scott’s website does not exist.", NOTFOUND_CSS, body)
    PAGES.remove("404.html")
    for f in PREVIEW:
        if f in PAGES: PAGES.remove(f)
    f = ROOT / "404.html"
    # GitHub Pages serves this page at any wrong address, so its links must start from the site root
    f.write_text(f.read_text().replace("<head>\n", f'<head>\n<base href="{BASE}">\n<meta name="robots" content="noindex">\n', 1))

def build_sitemap():
    import datetime
    today = datetime.date.today().isoformat()
    urls = "".join(f"<url><loc>{SITE}{'' if f == 'index.html' else f}</loc><lastmod>{today}</lastmod></url>\n" for f in sorted(set(PAGES), key=lambda f: (f != "index.html", f)))
    labs = "".join(f"<url><loc>{SITE}lab/{f.name}</loc></url>\n" for f in sorted((ROOT / "lab").glob("*.html")))
    (ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}{labs}</urlset>\n')
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n")

if __name__ == "__main__":
    build_home(); build_music(); build_research_preview(); build_media(); build_lab(); build_about(); build_photo(); build_podcast()
    for i, w in enumerate(WORKS): build_work(i, w)
    for i, w in enumerate(STUDY_WORKS): build_work(i, w, STUDY_WORKS, ("Research", "research.html"), ("Research", "Study &amp; demonstration"), "Study")
    build_404(); build_sitemap()
    print("built:", sorted(p.name for p in ROOT.glob("*.html")))
