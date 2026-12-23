#!/usr/bin/env python3
"""Builds the Focusyn website into the folder above this one.

Edit the text in this file, then run:  python3 _build/build.py
Pages written: index.html, support/index.html, privacy/index.html, 404.html, sitemap.xml
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE_URL = "https://focusyn.audio"
SUPPORT_EMAIL = "support@focusyn.audio"
YOUTUBE_URL = "https://www.youtube.com/@FocusynAudio"
FS_YOUTUBE_URL = "https://www.youtube.com/@FocusSoundscapesMusic"
PRIVACY_URL = "/privacy/"

# Paste the App Store link here once the app is live, e.g.
# "https://apps.apple.com/app/focusyn/id1234567890". While empty, buttons say "Coming soon".
APP_STORE_URL = "https://apps.apple.com/app/focusyn/id6751258965"

# App Store Connect campaign links (App Analytics > Acquisition > Campaigns shows downloads per "ct").
APP_PROVIDER_ID = "128074816"
def campaign_url(ct):
    return f"https://apps.apple.com/app/apple-store/id6751258965?pt={APP_PROVIDER_ID}&ct={ct}&mt=8"

# Short links: focusyn.audio/<path> forwards to the App Store tagged with that campaign.
# Add a line here for a new source, then rebuild.
CAMPAIGN_LINKS = {
    "app": "link",        # general link (stories, bios, anywhere)
    "yt": "youtube",
    "ig": "instagram",
}
APP_STORE_ID = "6751258965"

# Public TestFlight link. focusyn.audio/beta forwards here (Instagram's browser breaks the raw link).
TESTFLIGHT_URL = "https://testflight.apple.com/join/Enb6VNNv"

YEAR = 2026

# Cache-busting: changes whenever the CSS/JS change, so browsers fetch the new files.
import hashlib
ASSET_V = hashlib.md5((ROOT / "assets/css/site.css").read_bytes() + (ROOT / "assets/js/site.js").read_bytes()).hexdigest()[:8]


# ---------------------------------------------------------------- icons

ICONS = {
    "apple": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M16.37 12.6c-.02-2.2 1.8-3.26 1.88-3.31-1.02-1.5-2.62-1.7-3.19-1.72-1.36-.14-2.65.8-3.34.8-.69 0-1.75-.78-2.88-.76-1.48.02-2.85.86-3.61 2.19-1.54 2.67-.39 6.62 1.1 8.79.73 1.06 1.6 2.25 2.74 2.2 1.1-.04 1.51-.71 2.84-.71 1.33 0 1.7.71 2.86.69 1.18-.02 1.93-1.08 2.65-2.14.83-1.23 1.18-2.42 1.2-2.48-.03-.01-2.3-.88-2.32-3.5zM14.2 6.1c.6-.73 1.01-1.75.9-2.76-.87.04-1.92.58-2.55 1.3-.56.64-1.05 1.67-.92 2.66.97.08 1.96-.49 2.57-1.2z"/></svg>',
    "play": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.5v13a1 1 0 0 0 1.53.85l10.2-6.5a1 1 0 0 0 0-1.7L9.53 4.65A1 1 0 0 0 8 5.5z"/></svg>',
    "pause": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="6" y="5" width="4.2" height="14" rx="1.2"/><rect x="13.8" y="5" width="4.2" height="14" rx="1.2"/></svg>',
    "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4.5 12.5l4.5 4.5L19.5 6.5"/></svg>',
    "hand": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 11V6.5a1.5 1.5 0 0 0-3 0V11m0-1V4.5a1.5 1.5 0 0 0-3 0V10m0-.5v-3a1.5 1.5 0 0 0-3 0V14m9-3a1.5 1.5 0 0 1 3 0v3a7 7 0 0 1-7 7h-1a7 7 0 0 1-5.6-2.8L3.6 15.5a1.5 1.5 0 0 1 2.3-1.9L9 16"/></svg>',
    "infinity": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 8.5c-2 0-3.5 1.6-3.5 3.5S6 15.5 8 15.5c3.5 0 4.5-7 8-7 2 0 3.5 1.6 3.5 3.5S18 15.5 16 15.5c-3.5 0-4.5-7-8-7z"/></svg>',
    "user-off": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="8" r="3.5"/><path d="M5 20c.8-3.4 3.6-5.5 7-5.5s6.2 2.1 7 5.5"/><path d="M3.5 3.5l17 17"/></svg>',
    "offline": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11m0 0l-4.5-4.5M12 15l4.5-4.5"/><path d="M5 19.5h14"/></svg>',
    "moon": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg>',
    "layers": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3.5l8.5 4.5-8.5 4.5L3.5 8z"/><path d="M3.5 12.5l8.5 4.5 8.5-4.5"/><path d="M3.5 16.5l8.5 4.5 8.5-4.5"/></svg>',
    "cloud": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 15.5a4 4 0 0 1-.4-7.98A5.5 5.5 0 0 1 17.3 8.6 3.5 3.5 0 0 1 17 15.5z"/><path d="M8 18.5l-1 2M12 18.5l-1 2M16 18.5l-1 2"/></svg>',
    "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="13" r="7.5"/><path d="M12 9v4l2.5 2M5 4.5L3 6.5M19 4.5l2 2"/></svg>',
    "wave": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2.5 15.5c3 0 3.5-7 7-7s3 7 5.5 7S18 8.5 21.5 8.5"/></svg>',
    "heart": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 20s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7.2a4.3 4.3 0 0 1 7.5 2.6C19.5 15.4 12 20 12 20z"/></svg>',
    "headphones": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 15v-3a8 8 0 0 1 16 0v3"/><rect x="3.5" y="14" width="4" height="6.5" rx="1.6"/><rect x="16.5" y="14" width="4" height="6.5" rx="1.6"/></svg>',
    "crossfade": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 17c5 0 6-10 18-10"/><path d="M3 7c12 0 13 10 18 10"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5.5" width="18" height="13" rx="2.5"/><path d="M3.5 7l8.5 6 8.5-6"/></svg>',
    "copy": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="8.5" y="8.5" width="11" height="11" rx="2.2"/><path d="M15.5 8.5V6.2a1.7 1.7 0 0 0-1.7-1.7H6.2a1.7 1.7 0 0 0-1.7 1.7v7.6a1.7 1.7 0 0 0 1.7 1.7h2.3"/></svg>',
    "restore": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4.5 12a7.5 7.5 0 1 0 2.2-5.3L4.5 9"/><path d="M4.5 4.5V9H9"/></svg>',
    "trash": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4.5 7h15M9.5 7V4.8h5V7M6.5 7l.9 12.2a1.5 1.5 0 0 0 1.5 1.3h6.2a1.5 1.5 0 0 0 1.5-1.3L17.5 7"/></svg>',
    "bug": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="7.5" y="8" width="9" height="12" rx="4.5"/><path d="M9.5 8a2.5 2.5 0 0 1 5 0M12 11v9M4 13h3.5M16.5 13H20M5 8.5l2.8 1.7M19 8.5l-2.8 1.7M5 19l2.8-2M19 19l-2.8-2"/></svg>',
    "card": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5.5" width="18" height="13" rx="2.5"/><path d="M3 10h18M7 15h4"/></svg>',
    "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3.5l7 2.8v5.4c0 4.4-3 7.7-7 8.8-4-1.1-7-4.4-7-8.8V6.3z"/><path d="M9 12l2.2 2.2L15.5 10"/></svg>',
    "eye-off": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12s3.3-6 9-6 9 6 9 6-3.3 6-9 6-9-6-9-6z"/><circle cx="12" cy="12" r="2.6"/><path d="M4 4l16 16"/></svg>',
    "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="6.5" y="2.5" width="11" height="19" rx="2.8"/><path d="M10.5 5.5h3"/></svg>',
    "bell": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 16.5V11a6 6 0 0 1 12 0v5.5l1.5 1.5h-15z"/><path d="M10 20.5a2 2 0 0 0 4 0"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
}


YT_LOGO = ('<svg viewBox="0 0 28 20" aria-hidden="true"><rect width="28" height="20" rx="5.5" fill="#FF0033"/>'
           '<path d="M11.2 5.8v8.4L18.5 10z" fill="#fff"/></svg>')


def icon(name):
    return ICONS[name]



# ---------------------------------------------------------------- shared parts

def store_button():
    """Outlined italic button. Says 'Coming soon' until APP_STORE_URL is filled in."""
    if APP_STORE_URL:
        return f'<a class="btn" href="{campaign_url('website').replace('&', '&amp;')}" rel="noopener">{icon("apple")}Download on the App Store</a>'
    return f'<span class="btn" role="note">{icon("apple")}Coming soon to the App Store</span>'


def head(title, description, path, extra=""):
    url = SITE_URL + path
    return f"""<!doctype html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="apple-itunes-app" content="app-id={APP_STORE_ID}">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#05060f">
<meta name="color-scheme" content="dark">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Focusyn Audio">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE_URL}/assets/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="/favicon.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/adventor-regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/site.css?v={ASSET_V}">
{extra}<script>document.documentElement.classList.remove('no-js')</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <a class="logo" href="/" aria-label="Focusyn Audio home"><img src="/assets/img/logo.png" alt="" width="22" height="26">Focusyn Audio</a>
</header>
"""


def footer():
    return f"""<footer class="site-footer">
  <div class="wrap">
    <span>&copy; {YEAR} Focusyn Audio</span>
    <nav aria-label="Footer">
      <a href="/support/">Support</a>
      <a href="{PRIVACY_URL}">Privacy</a>
      <a href="/ai-disclosure/">AI disclosure</a>
      <a href="{YOUTUBE_URL}" rel="noopener">YouTube</a>
    </nav>
  </div>
</footer>
<script src="/assets/js/site.js?v={ASSET_V}" defer></script>
</body>
</html>
"""


def contact_block():
    """Support email as plain text with its icon, plus Copy and Open mail buttons."""
    return f"""<div class="contact reveal">
        <p class="contact-email">{icon("mail")}<span>{SUPPORT_EMAIL}</span></p>
        <div class="btn-row">
          <button class="btn btn-sm" type="button" data-copy="{SUPPORT_EMAIL}">{icon("copy")}<span data-copy-label>Copy email address</span></button>
          <a class="btn btn-sm" href="mailto:{SUPPORT_EMAIL}?subject=Focusyn%20support">{icon("mail")}Open mail app</a>
        </div>
      </div>"""


# ---------------------------------------------------------------- home

FEATURES = [
    ("clock", "Sleep &amp; focus timer"),
    ("wave", "Bass EQ for a softer low end"),
    ("crossfade", "Seamless crossfades"),
    ("heart", "Favourites, and excludes"),
    ("headphones", "Lock Screen &amp; AirPods controls"),
    ("offline", "Fully offline, no streaming"),
]

PREVIEWS = [("depths", "Depths", "Focus"), ("skylight", "Skylight", "Focus"), ("remnant", "Remnant", "Sleep")]

WALL = ["sanctuary", "nihon", "starliner", "outpost", "office-2090", "rooftop"]


def home():
    desc = ("300+ human-made ambient soundscapes for focus and sleep. No AI music, "
            "no subscriptions, no accounts. Unlock once, own forever.")
    ld = {"@context": "https://schema.org", "@type": "MobileApplication", "name": "Focusyn",
          "operatingSystem": "iOS 26 or later", "applicationCategory": "HealthApplication",
          "description": desc, "url": SITE_URL}
    feats = "".join(f"<li>{icon(i)}{t}</li>" for i, t in FEATURES)

    return head("Focusyn Audio", desc, "/",
                f'<script type="application/ld+json">{json.dumps(ld)}</script>\n') + f"""
<main id="main">
  <section class="hero">
    <div class="wrap">
      <h1 class="reveal">Immersive audio,<br>human made.</h1>
      <p class="reveal">Over 300 original ambient compositions for deep focus and better sleep, from the producer behind Focusyn Audio &amp; Focus Soundscapes&#39; cyberpunk creations.</p>
      <div class="reveal">{store_button()}</div>
    </div>
  </section>

  <div class="wrap rows">
    <section class="row reveal">
      <div class="media"><img class="shot" src="/assets/img/ui/screen1.webp" alt="The Focusyn player" width="640" height="1315" loading="lazy"></div>
      <div class="copy">
        <h2>Unlock once, own forever</h2>
        <p>Free to try. One purchase unlocks the full library of 300+ soundscapes and 150+ hours of audio. No subscriptions, no accounts, no ads.</p>
      </div>
    </section>

    <section class="row flip reveal">
      <div class="media"><img class="photo" src="/assets/img/studio.webp" alt="Ben's studio: a sampler, a production controller and a MIDI keyboard lit up in the dark" width="1200" height="1100" loading="lazy"></div>
      <div class="copy">
        <h2>No AI music</h2>
        <p>Every soundscape is composed, mixed and mastered by hand, with care taken for a balanced mix you can listen to for hours.</p>
      </div>
    </section>

    <section class="row reveal">
      <div class="media"><img class="shot" src="/assets/img/ui/screen5.webp" alt="The Focusyn libraries" width="640" height="1315" loading="lazy"></div>
      <div class="copy">
        <h2>Focus &amp; Sleep</h2>
        <p>Shape your mix with curated libraries in one tap.</p>
        <ul class="list">{feats}</ul>
      </div>
    </section>

    <section class="listen-block reveal" id="listen">
      <h2><span class="yt-mark">{YT_LOGO}</span>Have a listen</h2>
      <p>Hear a few of the soundscapes for yourself on the Focusyn Audio &amp; Focus Soundscapes YouTube channels.</p>
      <div class="btn-row">
        <a class="btn" href="{YOUTUBE_URL}" rel="noopener">Focusyn Audio</a>
        <a class="btn" href="{FS_YOUTUBE_URL}" rel="noopener">Focus Soundscapes</a>
      </div>
    </section>
  </div>

  <section class="band" id="support">
    <div class="wrap">
      <h1 class="reveal">Support</h1>
      <p class="sub reveal">For help and enquiries</p>
      {contact_block()}
      <p class="email reveal"><a href="/support/">Help &amp; common questions</a></p>
    </div>
  </section>
</main>
""" + footer()


# ---------------------------------------------------------------- support

SUPPORT_QA = [
    ("Restore your purchase",
     "<p>Open <span class=\"path\">Settings</span> and tap <span class=\"path\">Restore purchases</span>, signed in with the Apple Account you bought with.</p>"),
    ("Download the full library",
     "<p>After unlocking, open <span class=\"path\">Downloads</span>. The library is about 9 GB, delivered by Apple, and resumes if interrupted. Wi-Fi recommended.</p>"),
    ("Free up space",
     "<p>Open <span class=\"path\">Downloads</span> and tap Remove. The free soundscapes stay, your purchase stays unlocked, and you can download again any time.</p>"),
    ("Refunds",
     '<p>Purchases are handled by Apple. Request a refund at <a href="https://reportaproblem.apple.com" rel="noopener">reportaproblem.apple.com</a>.</p>'),
    ("Report a bug",
     f'<p>Email <a href="mailto:{SUPPORT_EMAIL}?subject=Focusyn%20bug%20report">{SUPPORT_EMAIL}</a> with your iPhone model, iOS version and what happened.</p>'),
]


def support():
    desc = "Get help with Focusyn: contact support, restore your purchase, downloads and bug reports."
    qa = "".join(f"<section><h2>{q}</h2>{a}</section>" for q, a in SUPPORT_QA)
    return head("Support | Focusyn Audio", desc, "/support/") + f"""
<main id="main">
  <section class="page-hero">
    <div class="wrap">
      <h1 class="reveal">Support</h1>
      <p class="reveal">For help and enquiries, email us. A real person reads every message.</p>
      {contact_block()}
    </div>
  </section>
  <div class="wrap">
    <article class="text-page">
      {qa}
      <p class="note">Focusyn requires iPhone with iOS 26 or later. <a href="{PRIVACY_URL}">Privacy Policy</a></p>
    </article>
  </div>
</main>
""" + footer()


# ---------------------------------------------------------------- AI disclosure (Ben's wording)

AI_HUMAN = [
    "Synthesis, sampling and creating DSP chains",
    "Mixing, mastering &amp; recording analog, acoustic and digital instruments",
    "Design choice &amp; branding",
    "Audio concepts &amp; executive decisions regarding project direction",
    "Animation &amp; visual composition",
]
AI_TOOLS = [
    "App development and maintenance",
    "Image &amp; asset generation",
    "Procedural script writing for motion graphics pipelines",
    "Video encoding &amp; post processing",
]


def ai_disclosure():
    desc = "How Focusyn Audio uses AI, and what it doesn't: no generative AI in music or audio production."
    li = lambda items: "".join(f"<li>{x}</li>" for x in items)
    return head("AI Disclosure | Focusyn Audio", desc, "/ai-disclosure/") + f"""
<main id="main">
  <section class="page-hero">
    <div class="wrap">
      <h1 class="reveal">AI disclosure</h1>
      <p class="reveal">Focusyn Audio does not use generative AI in any stage of music or audio production, including mixing &amp; mastering. Everything is created directly from human inputs and human oversight.</p>
    </div>
  </section>
  <div class="wrap">
    <article class="text-page">
      <section><h2>What a human is working on at Focusyn</h2><ul>{li(AI_HUMAN)}</ul></section>
      <section><h2>AI tools may be used at Focusyn for the following things</h2><ul>{li(AI_TOOLS)}</ul></section>
    </article>
  </div>
</main>
""" + footer()


# ---------------------------------------------------------------- privacy

PRIVACY_UPDATED = "15 December 2026"
PRIVACY = [
    ("What we collect", "Focusyn has no accounts, no sign-in, no analytics, no advertising and no tracking. We don't collect, store or sell any personal information. The app is designed to collect as little data as possible."),
    ("What stays on your device", "Your settings, favourites, reminder times and downloaded soundscapes are saved on your device locally. Deleting the app removes them."),
    ("Reminders", "If you turn on focus or sleep reminders, iOS will ask for permission to show notifications. Reminders are scheduled on your device."),
    ("Purchases", 'Purchases are handled by Apple through the App Store. Apple processes your payment and its own privacy policy applies (apple.com/legal/privacy). We never see your name, email address or payment details. Apple only tells the app whether a purchase is active, so it can unlock content and restore purchases.'),
    ("Downloads", "Soundscape downloads are hosted and delivered by Apple through the App Store, under Apple's privacy policy. We don't receive any information about your downloads."),
    ("Bug reports", "The app never sends bug reports for you. If you choose to email us, we see your email address and whatever you include, such as your iPhone model, iOS version and a description of the bug. If you email us a bug report, we only use what you send to fix the problem. Your email is not stored."),
    ("Crash reports", "If you've chosen to share analytics with app developers in your iPhone settings, Apple may send us anonymous crash reports. These contain no personal information."),
]


def privacy():
    """Same layout as the old focussoundscapes.com/focusyn-privacy-policy page, in the app font.
    Only one link on the page: back to the home page."""
    desc = "Focusyn's privacy policy. No accounts, no analytics, no advertising and no tracking."
    body = "".join(f"<p><strong>{h}</strong><br>{t}</p>" for h, t in PRIVACY)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Privacy Policy | Focusyn Audio</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE_URL}/privacy/">
<meta name="theme-color" content="#000000">
<link rel="icon" type="image/png" href="/favicon.png">
<link rel="stylesheet" href="/assets/css/site.css?v={ASSET_V}">
</head>
<body class="policy">
<main id="main">
  <img class="policy-icon" src="/assets/img/app-icon.webp" alt="Focusyn app icon" width="147" height="147">
  <p class="policy-title"><strong>Focusyn App: Privacy Policy</strong><br>Last updated: {PRIVACY_UPDATED}</p>
  <div class="policy-body">{body}</div>
  <p class="policy-back"><a class="btn btn-sm" href="/">Return to home</a></p>
</main>
</body>
</html>
"""


def not_found():
    return head("Page not found | Focusyn Audio", "This page doesn't exist.", "/404.html") + f"""
<main id="main">
  <section class="hero">
    <div class="wrap">
      <h1>Lost in the fog.</h1>
      <p>This page doesn't exist.</p>
      <a class="btn" href="/">Back to home</a>
    </div>
  </section>
</main>
""" + footer()


def beta():
    return redirect_page(TESTFLIGHT_URL, "Focusyn beta", "Opening the Focusyn beta in TestFlight…", "Join the Focusyn beta")


def app_link(ct):
    return redirect_page(campaign_url(ct), "Focusyn on the App Store", "Opening Focusyn on the App Store…", "Get Focusyn on the App Store")


def redirect_page(u, name, msg, label):
    ua = u.replace("&", "&amp;")
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<meta http-equiv="refresh" content="0; url={ua}">
<title>{name} | Focusyn Audio</title>
<link rel="icon" href="/favicon.png">
<link rel="canonical" href="{ua}">
<style>
body{{margin:0;min-height:100vh;display:flex;align-items:center;justify-content:center;background:#05060f;color:#dcdcdc;font:16px/1.5 -apple-system,system-ui,sans-serif;text-align:center;padding:24px;box-sizing:border-box}}
a.btn{{display:inline-block;margin-top:16px;padding:12px 22px;border:1px solid #E8914A;border-radius:10px;color:#E8914A;text-decoration:none;font-style:italic}}
</style>
<script>location.replace({json.dumps(u)});</script>
</head>
<body>
<main>
<p>{msg}</p>
<a class="btn" href="{ua}">{label}</a>
<p style="font-size:13px;opacity:.6;margin-top:18px">If nothing happens, tap the button or open this page in Safari.</p>
</main>
</body>
</html>
"""


def relativise(rel, text):
    """Make root links relative so the site works at any address (custom domain or a sub-folder preview)."""
    depth = rel.count("/")
    prefix = "../" * depth if depth else "./"
    for attr in ('href="/', 'src="/', 'data-src="/'):
        text = text.replace(attr, attr[:-1] + prefix)
    return text


def write(rel, text):
    if rel.endswith(".html") and rel != "404.html":
        text = relativise(rel, text)
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    print("wrote", rel)


if __name__ == "__main__":
    write("index.html", home())
    write("support/index.html", support())
    write("privacy/index.html", privacy())
    write("ai-disclosure/index.html", ai_disclosure())
    write("404.html", not_found())
    write("beta/index.html", beta())
    for path, ct in CAMPAIGN_LINKS.items():
        write(f"{path}/index.html", app_link(ct))
    write("sitemap.xml", f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>{SITE_URL}/</loc></url>
  <url><loc>{SITE_URL}/support/</loc></url>
  <url><loc>{SITE_URL}/privacy/</loc></url>
  <url><loc>{SITE_URL}/ai-disclosure/</loc></url>
</urlset>
""")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
    write("CNAME", "focusyn.audio\n")
