# Captain Gil — Website Redesign Draft (v5)

**Status:** Draft redesign v5 (15 static HTML pages, verified with headless Chrome, images compressed for fast dockside loading). Not yet published to `captaingil.com`.

## What's New in v5 (Dec 22, 2026)
- **All Dec 21 client answers live across all 15 pages:**
  - Pricing: Half-day (4 hrs) **$1,800 + gratuity**, Full-day (8 hrs) **$3,200 + gratuity**, Vessel Relocation quoted separately.
  - Schedule & departure: **7 days a week**, **9:00 AM** standard departure (flexible sunset timing), **Key Largo Kampground, 101551 Overseas Highway, Key Largo, FL** (guests meet at marina, no pickup).
  - Capacity & inclusions: Up to **8 guests**; snorkel gear, bottled water & soda, onboard coolers with ice, Bluetooth sound system, sandwiches & chips on request (bring towels & sunscreen).
  - Named destinations: **Mosquito Bank**, **Rodriguez Key**, **Dry Rocks**, **Christ of the Abyss** (9-ft bronze statue, ~25 ft deep); vessel relocation across **South Florida, the Keys, and the Bahamas** (**North Palm Beach to the Bahamas**, **Florida's West Coast to the Keys**).
  - Policies: **50% deposit** (balance before departure), **7-day** cancellation policy (under 7 days, **25% returned**).
  - Contact & social: `786-277-5559`, `gil.albert@gmail.com`, Instagram `@captainalbertgil`, plus updated `LocalBusiness` & `FAQPage` JSON-LD.
- **Dedicated Top-Level Guatemala Tab & Page (`guatemala.html`):** Added Pacific Fins Resort sport fishing in its own top-level navigation item, footer link, and `sitemap.xml` entry.
- **Dockside Image Optimization:** Compressed all JPGs in `assets/img/` from **10.14 MB** down to **5.25 MB** (**48.2% saved**; largest JPG now **209.6 KB**).
- **2024 44' Contender live & multi-boat fleet preserved:** Both the 26.6' Sailfish and 2024 44' Contender shown as available now with zero "upcoming / arriving soon" wording anywhere.
- **Checklist trimmed:** `ALBERT_CHECKLIST.md` now lists only the 5 genuinely open items left before launch.

---

## How to view it

Open `index.html` in a browser (double-click works), or serve the folder locally:

    cd /Users/vant/Desktop/captain-gil
    python3 -m http.server 8000
    # then open http://localhost:8000/

## Pages

| File | What it covers |
|---|---|
| `index.html` | Home: hero with the boat photo from the live site, trust strip, the six trips and services as cards, About teaser, the boat, a three-step "how booking works", gallery preview, tournament highlight, FAQ preview, call-to-action band |
| `trips/index.html` | Trips & Services overview with all six offerings |
| `trips/fishing-charters.html` | Fishing charters (Albert's real offshore fishing photos), with the Guatemala / Pacific Fins Resort offshore charter section |
| `trips/sandbar-trips.html` | Sandbar trips (real sandbar photo) |
| `trips/snorkeling.html` | Snorkeling (royalty-free stock photo of a snorkeler in clear turquoise water) |
| `trips/sunset-trips.html` | Sunset trips (real sunset photo) |
| `trips/private-trips.html` | Private trips (real photo of guests aboard) |
| `trips/vessel-relocation.html` | Vessel relocation and transportation (royalty-free stock aerial photo of a small motorboat over turquoise water beside a reef) |
| `about.html` | About Captain Gil, the boat, Pacific Fins Resort (Guatemala), tournament summary |
| `gallery.html` | 15 photos from the live site, with filter buttons and a click-to-enlarge viewer, plus the Pacific Fins Resort note |
| `tournaments.html` | The five tournament results exactly as listed on the live site, with their photos |
| `faq.html` | FAQ. Answers use only what the live site says; unanswered questions are placeholders |
| `contact.html` | Contact details (Master Captain Alberto Gil, phone, hours) and the "Build Your Day" inquiry builder |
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
| `assets/img/gen-snorkeling-reef.jpg` | No longer used (replaced December 22, 2026 by `stock-snorkeling-reef.jpg (NOAA Coral Reef public-domain photo, replacing earlier Bahamas Snorkel photo)`) | Kept in the folder only |
| `assets/img/gen-open-water-wake.jpg` | No longer used (replaced December 22, 2026 by `stock-open-water-reef-transit.jpg`) | Kept in the folder only |
| `assets/img/gen-sunset-horizon.jpg` | Sunset Trips page, second photo | Sunset over water, no people or boats |
| `assets/img/gen-sandbar-aerial.jpg` | Not used yet | Spare aerial sandbar image |
| `assets/img/gen-water-texture.jpg` | Not used yet | Spare water texture |

None of the generated images shows a person meant to be Captain Gil or a boat meant to be his boat.

## Placeholders Daniel or Albert still need to fill

As of December 22, 2026 the yellow placeholder boxes are gone from the pages. The open questions are kept in `ALBERT_CHECKLIST.md`, and the pages use neutral wording until Albert answers. The original v1 list is kept below for reference.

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

## Visual upgrade pass and Christmas expansion (December 22, 2026)

The state before this expansion is backed up in `../site-v2-pre-expansion/`; the original draft is in `../site-v1-backup/`. Nothing was pushed to GitHub or published.

- **Albert's photos and video.** High-resolution photos from Albert were added to the home, trips, sandbar, sunset, tournaments, about, and gallery pages, plus a muted looping sandbar video hero on `trips/sandbar-trips.html`. The fleet sections show the 26.6-foot Sailfish and the 2024 44-foot Contender, both available now (the Contender images are preview renderings, labeled as such).
- **About page.** The cropped photo of Captain Albert Gil with Guy Harvey (`assets/img/about-albert-guy-harvey.jpg`) sits in the left side of the top bio section, with the caption "Captain Albert Gil with marine wildlife artist Guy Harvey."
- **Stock photos replacing the generated atmosphere images.** Both are CC0 (public domain dedication) photos originally posted on Unsplash and hosted on Wikimedia Commons. They are not photos of Captain Gil, his boats, or his trips, and they are not labeled as such on the pages.

| File | Used on | Source | License |
|---|---|---|---|
| `assets/img/stock-snorkeling-reef.jpg (NOAA Coral Reef public-domain photo, replacing earlier Bahamas Snorkel photo)` (1920x1080) | Snorkeling page hero and photo; Snorkeling cards on home, trips overview, and trip pages | "Bahamas Snorkel (Unsplash)" by Jakob Owens, https://commons.wikimedia.org/wiki/File:Bahamas_Snorkel_(Unsplash).jpg | CC0 |
| `assets/img/stock-open-water-reef-transit.jpg` (1920x1080) | Vessel Relocation page hero and photo; Vessel Relocation cards on home and trips overview | "On a motorboat near a reef (Unsplash)" by Dawid Zawila, https://commons.wikimedia.org/wiki/File:On_a_motorboat_near_a_reef_(Unsplash).jpg | CC0 |

  Note: the relocation photo is an aerial view of a small motorboat over clear water beside a reef, not a sportfisher under way. Swap in one of Albert's own running shots if he has one.

- **Placeholders removed.** Every yellow placeholder box was replaced with neutral wording such as "Custom private pricing - call for rates", "Flexible private duration", and "Key Largo departure - exact marina slip shared upon booking". No prices, capacities, addresses, or emails were invented. The open questions are listed in `ALBERT_CHECKLIST.md`.
- **Build Your Day.** `contact.html` now has an inquiry builder: trip type, destination, and boat preference (26.6-foot Sailfish, 2024 44-foot Contender, or Captain's Recommendation / Additional Vessel), group size, date, optional name and notes. It builds a trip summary with "Text Captain Gil" (opens a text to 786-277-5559 with the summary filled in), "Call 786-277-5559", and "Copy Inquiry". The "form not connected" draft notice was removed. The homepage and other call-to-action buttons now say "Build Your Day" and link to the contact page.
- **Share image.** `assets/img/og-captain-gil.jpg` (1200x630) was rebuilt from the Sailfish photo with the logo, name, Key Largo, and phone number.
- **Dividers.** Subtle gold compass-rose hairline dividers were added between major sections (18 in total).
- **Small fix.** On `tournaments.html`, the "From the fishing days" photo row ran about 9 px past the right edge on desktop. It now fits.
- **Build scripts.** `build.py` and the `_*`.py files are the original generator and were not updated. Running them would overwrite these edits.

## v4 (December 22, 2026)

Built from Daniel's December 22 review notes.

- **Fishing Charters.** New page `trips/fishing-charters.html` using Albert's real offshore fishing photos. Fishing Charters is in the homepage and Trips & Services grids (six cards, 3x2 on desktop), in every navigation dropdown and footer, in the Build Your Day trip choices (`contact.html?trip=fishing` pre-selects it), in the FAQ, and in the sitemap.
- **2024 44-foot Contender available now.** All wording that described the Contender as not yet available was removed. The Contender is presented as available now; its images are still labeled as preview renderings. No Contender engines, capacity, or prices are stated.
- **Multiple boats site-wide.** The homepage no longer repeats the Sailfish in the hero and just below it. The homepage and About fleet sections show the 26.6-foot Sailfish and the 2024 44-foot Contender side by side. Trip detail boxes, the FAQ, and every footer note that guests can choose either boat, and that additional vessels may be available upon request.
- **Guatemala.** Offshore charter trips at Pacific Fins Resort, Guatemala, are featured on the Fishing Charters page, Trips & Services, and Tournaments, with a callout on the homepage and an updated FAQ answer. Build Your Day has a Destination choice (Key Largo or Guatemala / Pacific Fins Resort; `contact.html?trip=guatemala` pre-selects it).
- **Build Your Day.** Now: 1 trip, 2 destination, 3 boat preference, 4 group and date. The summary, text message, and copy output include destination and boat preference.
