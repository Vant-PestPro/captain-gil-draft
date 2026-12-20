# Captain Gil website — first complete draft

Built by Executive on Sunday, December 20, 2026, for Daniel's review.
This is a static draft only. Nothing has been published, deployed, pushed to GitHub, or pointed at DNS, and the live captaingil.com has not been changed.

## How to view it

Open `index.html` in a browser (double-click works), or serve the folder locally:

    cd /Users/vant/Desktop/captain-gil
    python3 -m http.server 8000
    # then open http://localhost:8000/

## Pages

| File | What it covers |
|---|---|
| `index.html` | Home: hero with the boat photo from the live site, trust strip, the five trips and services as cards, About teaser, the boat, a three-step "how booking works", gallery preview, tournament highlight, FAQ preview, call-to-action band |
| `trips/index.html` | Trips & Services overview with all five offerings |
| `trips/sandbar-trips.html` | Sandbar trips (real sandbar photo) |
| `trips/snorkeling.html` | Snorkeling (generated reef atmosphere image, labeled on the page) |
| `trips/sunset-trips.html` | Sunset trips (real sunset photo) |
| `trips/private-trips.html` | Private trips (real photo of guests aboard) |
| `trips/vessel-relocation.html` | Vessel relocation and transportation (generated open-water atmosphere image, labeled on the page) |
| `about.html` | About Captain Gil, the boat, Pacific Fins Resort (Guatemala), tournament summary |
| `gallery.html` | 15 photos from the live site, with filter buttons and a click-to-enlarge viewer, plus the Pacific Fins Resort note |
| `tournaments.html` | The five tournament results exactly as listed on the live site, with their photos |
| `faq.html` | FAQ. Answers use only what the live site says; unanswered questions are placeholders |
| `contact.html` | Contact details (Master Captain Alberto Gil, phone, hours) and a trip-request form |
| `404.html` | Not-found page |
| `sitemap.xml`, `robots.txt` | Search-engine files, ready for when the site is published |
| `favicon.ico`, `assets/img/favicon-32.png`, `assets/img/apple-touch-icon.png`, `assets/img/icon-192.png` | Site icons made from the Captain Gil logo |

Each trip page has a details box (price, trip length, guests, departure point, what's included) so it matches how strong charter sites present a trip. Fields the live site doesn't state are placeholders.

## Build files (optional)

- `assets/css/styles.css` — all styling
- `assets/js/main.js` — mobile menu, gallery filters, photo viewer, draft form message
- `build.py`, `_shared.py`, `_home.py`, `_trips.py`, `_about.py`, `_rest.py` — the generator that writes the shared header and footer into every page. Edit a page's HTML directly, or edit these and run `python3 build.py && cat _*.py >/dev/null` (see note below). If you edit HTML directly, re-running the generator will overwrite those edits.

Note: to regenerate, run `cat build.py _shared.py _home.py _trips.py _about.py _rest.py > /tmp/cg_build.py && python3 /tmp/cg_build.py` from this folder, then re-add the photo viewer markup to gallery.html if it was regenerated. Simplest is to edit the HTML files directly.

## Stack (same approach as the Pest Pro playbook)

Plain HTML, CSS, and vanilla JavaScript. No framework, no backend. Google Fonts (Fraunces + Inter). Per-page title, meta description, canonical, Open Graph and Twitter tags, and LocalBusiness structured data. Mobile-first checks, a sticky call / request bar on phones.

The structured data leaves out address, email, ratings, and days of the week, because the live site does not state them.

## Where the text comes from

All business facts and most sentences come from the live captaingil.com, re-fetched on December 20, 2026 (saved copy: `source/captaingil-live-2026-12-20.html`). That includes the services text, the boat (26.6-foot Sailfish, twin Yamaha 150s), "all private" trips, the Pacific Fins Resort note, the tournament results, contact name, hours, and phone.

- The live title misspells "Relocation" as "Recolation". The draft spells it correctly.
- The live site uses both "Albert" and "Alberto". The draft keeps "Captain Albert Gil" as the brand name and "Master Captain Alberto Gil" in the contact details, as the live site does.
- "Key Largo" comes from the live site's meta description.

## Images

### From the live captaingil.com (real photos and logo)

| Draft file | Live-site original |
|---|---|
| `assets/img/boat-anchored-hero.jpg`, `boat-anchored.jpg`, `og-captain-gil.jpg` | blob-2fdea73.png (boat anchored in turquoise water; also the live site's share image) |
| `assets/img/guests-canal.jpg` | IMG_2646.JPG |
| `assets/img/sunset-guests.jpg` | blob-f05e64e.png |
| `assets/img/sandbar-float.jpg` | 20160703_124046.jpg |
| `assets/img/gallery-sportfish-crew.jpg` | G0031321.JPG |
| `assets/img/gallery-sailfish-release.jpg` | IMG_20251102_125114.jpg |
| `assets/img/gallery-mahi.jpg` | IMG_20251102_125046.jpg |
| `assets/img/gallery-tuna-crew.jpg` | UGRF7610.JPG |
| `assets/img/gallery-tuna-angler.jpg` | IMG_20251102_125202.jpg |
| `assets/img/tournament-fiu-2018.jpg` | 20180602_164639.jpg |
| `assets/img/tournament-naked-warrior-2020.jpg` | 20200727_182148.jpg |
| `assets/img/tournament-fiu-2017.jpg` | IMG-20170604-WA0018.jpg |
| `assets/img/tournament-klk-2019.jpg` | IMG_9034.jpg |
| `assets/img/tournament-klk-2021.jpg` | KLK Tournament 1.jpg |
| `assets/img/open-water-horizon.jpg` | 20200707_164307.jpg |
| `assets/img/logo-captain-gil.jpg` and the icons | Logo.jpg |

Originals are kept in `source/originals/`. Photos were only resized and compressed for the web.

The live site has no portrait of Captain Gil (the About section uses the logo), so the draft uses the logo there too. No portrait was generated.

### Generated atmosphere images (not real photos of Captain Gil, his boat, or his trips)

| File | Used on | Notes |
|---|---|---|
| `assets/img/gen-snorkeling-reef.jpg` | Home and trips overview card, Snorkeling page hero and photo | Underwater reef scene. Labeled "Atmosphere image (generated)" on the Snorkeling page |
| `assets/img/gen-open-water-wake.jpg` | Home and trips overview card, Vessel Relocation page hero and photo | Open water with a wake, no boat. Labeled on the Vessel Relocation page |
| `assets/img/gen-sunset-horizon.jpg` | Sunset Trips page, second photo | Sunset over water, no people or boats |
| `assets/img/gen-sandbar-aerial.jpg` | Not used yet | Spare aerial sandbar image |
| `assets/img/gen-water-texture.jpg` | Not used yet | Spare water texture |

None of the generated images shows a person meant to be Captain Gil or a boat meant to be his boat.

## Placeholders Daniel or Albert still need to fill

Marked on the site with a yellow dashed "Placeholder" label.

1. Prices for each trip and for vessel relocation.
2. Trip lengths, and the departure time for sunset trips.
3. Maximum number of guests / boat capacity.
4. Departure location or marina, and whether pickup is offered.
5. What is included on each trip (for example snorkel gear, drinks, cooler).
6. Which sandbar(s) and snorkel spots are visited, and what guests should bring.
7. Vessel relocation and transportation details: routes or areas served, vessel types, scheduling.
8. Boat amenities (shade, cooler, sound system, restroom).
9. Days of the week for the 09:00 am – 05:00 pm hours.
10. Street address or marina, if Captain Gil wants it shown. The live site shows none.
11. Email address. The live site shows none.
12. Where trip-request form submissions should be delivered. The draft form is not connected and sends nothing; it tells visitors to call.
13. Booking steps, deposits, payment, and cancellation policy.
14. A photo of Captain Gil and a short bio, if he wants them.
15. Pacific Fins Resort (Guatemala) trip dates, packages, and how to join.
16. Customer reviews. None are on the live site, so the draft has no reviews section.
17. Social media links, if any.

## Screenshots

- `screenshots/home-desktop.png` — homepage, desktop 1440 px wide (top of page)
- `screenshots/home-desktop-full.png` — homepage, desktop, full length
- `screenshots/home-phone.png` — homepage, phone 390 px wide
- `screenshots/home-phone-menu.png` — phone menu open
