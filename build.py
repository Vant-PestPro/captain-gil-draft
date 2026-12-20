#!/usr/bin/env python3
"""Builds the Captain Gil draft pages from shared header/footer partials.
Run from the site folder: python3 build.py   (only writes inside this folder)"""
import json, os, html

SITE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://captaingil.com"
PHONE_DISPLAY = "786-277-5559"
PHONE_TEL = "tel:+17862775559"

ICON = {
 "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
 "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>',
 "anchor": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="5" r="3"/><path d="M12 22V8"/><path d="M5 12H2a10 10 0 0 0 20 0h-3"/></svg>',
 "users": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.9"/><path d="M16 3.1a4 4 0 0 1 0 7.8"/></svg>',
 "boat": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 20c2 1 4 1 6 0s4-1 6 0 4 1 6 0"/><path d="M4 17 3 12h18l-2 5"/><path d="M12 12V4l6 8"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 10c0 7-9 13-9 13S3 17 3 10a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>',
 "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>',
 "trophy": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6 2h12v2h3v3a5 5 0 0 1-4.1 4.9A6 6 0 0 1 13 15.9V19h3v2H8v-2h3v-3.1a6 6 0 0 1-3.9-4A5 5 0 0 1 3 7V4h3V2zm0 4H5v1a3 3 0 0 0 1.2 2.4A6 6 0 0 1 6 8V6zm12 0v2c0 .5-.1 1-.2 1.4A3 3 0 0 0 19 7V6h-1z"/></svg>',
 "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
 "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/></svg>',
}

TRIPS = [
 ("trips/sandbar-trips.html", "Sandbar Trips"),
 ("trips/snorkeling.html", "Snorkeling"),
 ("trips/sunset-trips.html", "Sunset Trips"),
 ("trips/private-trips.html", "Private Trips"),
 ("trips/vessel-relocation.html", "Vessel Relocation &amp; Transportation"),
]

def rel(depth, path):
    return ("../" * depth) + path

def header(depth, current):
    def cur(key): return ' aria-current="page"' if current == key else ""
    trips_cur = ' aria-current="page"' if current.startswith("trips") else ""
    sub = "\n".join(f'        <li><a href="{rel(depth, p)}">{n}</a></li>' for p, n in TRIPS)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="container nav">
    <a class="brand" href="{rel(depth, "index.html")}" aria-label="Captain Gil home">
      <img src="{rel(depth, "assets/img/logo-captain-gil.jpg")}" alt="Captain Gil logo" width="52" height="52">
      <span class="brand-text"><strong>Captain Gil</strong><span>Licensed Master Captain</span></span>
    </a>
    <nav aria-label="Main">
      <ul class="nav-links" id="nav-links">
        <li><a href="{rel(depth, "index.html")}"{cur("home")}>Home</a></li>
        <li class="has-sub"><a href="{rel(depth, "trips/index.html")}"{trips_cur}>Trips &amp; Services</a>
          <ul class="submenu">
{sub}
          </ul>
        </li>
        <li><a href="{rel(depth, "about.html")}"{cur("about")}>About</a></li>
        <li><a href="{rel(depth, "gallery.html")}"{cur("gallery")}>Gallery</a></li>
        <li><a href="{rel(depth, "tournaments.html")}"{cur("tournaments")}>Tournaments</a></li>
        <li><a href="{rel(depth, "faq.html")}"{cur("faq")}>FAQ</a></li>
        <li><a href="{rel(depth, "contact.html")}"{cur("contact")}>Contact</a></li>
      </ul>
    </nav>
    <div class="nav-cta">
      <a class="btn btn-primary btn-sm" href="{PHONE_TEL}">{ICON["phone"]}{PHONE_DISPLAY}</a>
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav-links" aria-label="Open menu">{ICON["menu"]}</button>
    </div>
  </div>
</header>'''

def footer(depth):
    trip_links = "\n".join(f'        <li><a href="{rel(depth, p)}">{n}</a></li>' for p, n in TRIPS)
    return f'''<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <div class="footer-brand">
          <img src="{rel(depth, "assets/img/logo-captain-gil.jpg")}" alt="" width="64" height="64">
          <strong>Captain Gil</strong>
        </div>
        <p>Licensed Master Captain. Sandbar trips, snorkeling, sunset trips, private trips, and vessel relocation and transportation in the Florida Keys.</p>
      </div>
      <div>
        <h4>Trips &amp; Services</h4>
        <ul>
{trip_links}
        </ul>
      </div>
      <div>
        <h4>Explore</h4>
        <ul>
          <li><a href="{rel(depth, "about.html")}">About Captain Gil</a></li>
          <li><a href="{rel(depth, "gallery.html")}">Photo Gallery</a></li>
          <li><a href="{rel(depth, "tournaments.html")}">Fishing Tournaments</a></li>
          <li><a href="{rel(depth, "faq.html")}">FAQ</a></li>
          <li><a href="{rel(depth, "contact.html")}">Contact</a></li>
        </ul>
      </div>
      <div>
        <h4>Contact</h4>
        <ul>
          <li>Master Captain Alberto Gil</li>
          <li><a href="{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
          <li>Hours: 09:00 am – 05:00 pm</li>
          <li>Key Largo, Florida</li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>&copy; <span data-year>2026</span> Captain Gil. All rights reserved.</span>
      <span>Draft redesign for review. Not published.</span>
    </div>
  </div>
</footer>
<div class="callbar" aria-label="Quick contact">
  <a class="call" href="{PHONE_TEL}">{ICON["phone"]} Call {PHONE_DISPLAY}</a>
  <a class="book" href="{rel(depth, "contact.html")}">Request a Trip</a>
</div>'''

def local_business():
    data = {
      "@context": "https://schema.org",
      "@type": "LocalBusiness",
      "name": "Captain Gil",
      "alternateName": "Captaingil",
      "description": "Licensed Master Captain offering sandbar trips, snorkeling, sunset trips, private trips, and vessel relocation and transportation in the Florida Keys.",
      "url": BASE + "/",
      "telephone": "+1-786-277-5559",
      "image": BASE + "/assets/img/og-captain-gil.jpg",
      "logo": BASE + "/assets/img/logo-captain-gil.jpg",
      "areaServed": "Key Largo, Florida Keys",
      "openingHoursSpecification": {"@type": "OpeningHoursSpecification", "opens": "09:00", "closes": "17:00"},
      "_comment": "days of the week for the hours, address, email and reviews are placeholders pending confirmation by Captain Gil; see README."
    }
    return json.dumps(data, indent=2)

def page(path, *, title, desc, current, body, depth=0, preload=None, extra_ld=None, og_image="assets/img/og-captain-gil.jpg"):
    canon = BASE + "/" + (path if path != "index.html" else "")
    ld = f'<script type="application/ld+json">\n{local_business()}\n</script>'
    if extra_ld:
        ld += f'\n<script type="application/ld+json">\n{json.dumps(extra_ld, indent=2)}\n</script>'
    pre = f'\n<link rel="preload" as="image" href="{rel(depth, preload)}">' if preload else ""
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{html.escape(desc, quote=True)}">
<link rel="canonical" href="{canon}">
<meta name="robots" content="index, follow">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Captain Gil">
<meta property="og:url" content="{canon}">
<meta property="og:title" content="{html.escape(title, quote=True)}">
<meta property="og:description" content="{html.escape(desc, quote=True)}">
<meta property="og:image" content="{BASE}/{og_image}">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(title, quote=True)}">
<meta name="twitter:description" content="{html.escape(desc, quote=True)}">
<meta name="twitter:image" content="{BASE}/{og_image}">
<meta name="theme-color" content="#08263d">
<link rel="icon" href="{rel(depth, "favicon.ico")}" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="{rel(depth, "assets/img/favicon-32.png")}">
<link rel="apple-touch-icon" href="{rel(depth, "assets/img/apple-touch-icon.png")}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600;9..144,700&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">{pre}
<link rel="stylesheet" href="{rel(depth, "assets/css/styles.css")}">
{ld}
</head>
<body>
{header(depth, current)}
<main id="main">
{body}
</main>
{footer(depth)}
<script src="{rel(depth, "assets/js/main.js")}" defer></script>
</body>
</html>
'''
    out = os.path.join(SITE, path)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(doc)
    print("wrote", path)
