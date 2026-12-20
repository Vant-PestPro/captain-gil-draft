
# ---------------------------------------------------------------- TRIP DETAIL PAGES
def details_box(kind="trip"):
    if kind == "trip":
        rows = [
          ("Price", '<span class="ph">[Placeholder: price]</span>'),
          ("Trip length", '<span class="ph">[Placeholder: length]</span>'),
          ("Guests", 'Private trip &middot; <span class="ph">[Placeholder: max guests]</span>'),
          ("Departs from", '<span class="ph">[Placeholder: marina / meeting spot]</span>'),
          ("What&rsquo;s included", '<span class="ph">[Placeholder: gear, drinks, etc.]</span>'),
          ("Boat", "26.6-foot Sailfish, twin Yamaha 150s"),
          ("Captain", "Captain Gil, Licensed Master Captain"),
        ]
    else:
        rows = [
          ("Price", '<span class="ph">[Placeholder: pricing]</span>'),
          ("Service area", '<span class="ph">[Placeholder: routes / areas served]</span>'),
          ("Vessel types", '<span class="ph">[Placeholder: types and sizes of vessels]</span>'),
          ("Scheduling", '<span class="ph">[Placeholder: lead time / availability]</span>'),
          ("Captain", "Captain Gil, Licensed Master Captain"),
        ]
    dl = "\n".join(f"      <dt>{k}</dt><dd>{v}</dd>" for k, v in rows)
    return f'''<aside class="details" aria-label="Trip details">
    <h3>{"Trip" if kind=="trip" else "Service"} details</h3>
    <dl>
{dl}
    </dl>
    <div class="details-cta">
      <a class="btn btn-primary" href="{PHONE_TEL}">{ICON["phone"]} Call {PHONE_DISPLAY}</a>
      <a class="btn btn-outline-dark" href="../contact.html">Send a Trip Request</a>
      <small class="muted">Hours: 09:00 am – 05:00 pm</small>
    </div>
  </aside>'''

def trip_page(slug, *, title, desc, eyebrow, h1, sub, hero_img, hero_alt, hero_note, intro_html, highlights, gallery_imgs, kind="trip", pos=None):
    path = f"trips/{slug}.html"
    hl = "\n".join(f'        <li>{ICON["check"]}<span>{h}</span></li>' for h in highlights)
    gal = "\n".join(f'      <figure><img src="../assets/img/{g[0]}" alt="{g[1]}" loading="lazy"></figure>' for g in gallery_imgs)
    body = f'''{page_hero(1, "assets/img/" + hero_img, hero_alt, eyebrow, h1, sub, [("Home","index.html"),("Trips &amp; Services","trips/index.html"),(h1,None)], note=hero_note, pos=pos)}

<section class="section">
  <div class="container trip-layout">
    <div>
      <span class="eyebrow">{eyebrow}</span>
      <h2>{h1}</h2>
{intro_html}
      <ul class="checklist">
{hl}
      </ul>
      <div class="gallery" style="grid-template-columns:repeat(2,1fr);grid-auto-rows:240px">
{gal}
      </div>
      <div style="margin-top:1.2rem">{LEGEND}</div>
    </div>
    {details_box(kind)}
  </div>
</section>

<section class="section section-sand">
  <div class="container">
    <div class="section-head"><span class="eyebrow">More to explore</span><h2>Other trips &amp; services</h2></div>
    <div class="cards cards-3">
{trip_cards(1, exclude=path, limit=3)}
    </div>
  </div>
</section>

{cta_band(1)}
'''
    page(path, title=title, desc=desc, current="trips/"+slug, body=body, depth=1)

P = '<p>'
trip_page("sandbar-trips",
  title="Sandbar Trips Key Largo | Captain Gil | Private Boat Trips | 786-277-5559",
  desc="Private sandbar trips in the Florida Keys with Captain Gil, Licensed Master Captain, aboard a 26.6-foot Sailfish. Hang out at the sandbar and soak up the sun. Call 786-277-5559.",
  eyebrow="Sandbar Trips", h1="Sandbar Trips", sub="Hang out at the sandbar on a private trip designed just for you.",
  hero_img="sandbar-float.jpg", hero_alt="Guests relaxing on a floating mat in clear turquoise water beside the boat", hero_note=None,
  intro_html='''      <p>Looking for the best way to spend a day in the Keys? Jump aboard and let&rsquo;s make some memories! Whether you want to snorkel, hang out at the sandbar, chase a sunset, or just cruise around with the music up, we&rsquo;ve got you covered.</p>
      <p>Our trips are all private and designed just for you, no big crowds, no fixed schedule, just good vibes and a perfect day on the water. There&rsquo;s plenty of room to stretch out, splash around, and soak up the sun.</p>
      <p><span class="ph">[Placeholder: which sandbar(s) Captain Gil visits, and anything guests should bring. Not stated on the current site.]</span></p>''',
  highlights=["Private trip, designed just for your group", "Plenty of room to stretch out, splash around, and soak up the sun", "26.6-foot Sailfish, powered by twin Yamaha 150s", "Captain Gil knows where the water&rsquo;s clearest"],
  gallery_imgs=[("sandbar-float.jpg","Guests on a floating mat in clear turquoise water"),("boat-anchored.jpg","Center console boat anchored in shallow turquoise water")])

trip_page("snorkeling",
  title="Snorkeling Trips Key Largo | Captain Gil | Private Boat Trips | 786-277-5559",
  desc="Private snorkeling trips in the Florida Keys with Captain Gil, Licensed Master Captain. He knows where the water's clearest and the fish are friendliest. Call 786-277-5559.",
  eyebrow="Snorkeling", h1="Snorkeling", sub="Captain Gil knows where the water&rsquo;s clearest and the fish are friendliest.",
  hero_img="gen-snorkeling-reef.jpg", hero_alt="Underwater view of a coral reef with tropical fish and sun rays (generated atmosphere image)", hero_note="Atmosphere image (generated)",
  intro_html='''      <p>Looking for the best way to spend a day in the Keys? Jump aboard and let&rsquo;s make some memories! Whether you want to snorkel, hang out at the sandbar, chase a sunset, or just cruise around with the music up, we&rsquo;ve got you covered.</p>
      <p>Leading the way is Captain Gil, a licensed pro with local knowledge and a passion for showing people the best spots in the Keys. He knows where the water&rsquo;s clearest, the fish are friendliest, and the sunsets hit just right.</p>
      <p><span class="ph">[Placeholder: snorkeling spots visited and whether snorkel gear is provided. Not stated on the current site.]</span></p>''',
  highlights=["Private trip, designed just for your group", "Local knowledge of where the water&rsquo;s clearest", "Snorkeling, one of the trips Captain Gil offers", "Great for first-time visitors and Keys regulars alike"],
  gallery_imgs=[("gen-snorkeling-reef.jpg","Underwater coral reef with tropical fish (generated atmosphere image)"),("sandbar-float.jpg","Guests on a floating mat in clear turquoise water")])

trip_page("sunset-trips",
  title="Sunset Boat Trips Key Largo | Captain Gil | Private Boat Trips | 786-277-5559",
  desc="Private sunset trips in the Florida Keys with Captain Gil, Licensed Master Captain. Chase a sunset on the water where the sunsets hit just right. Call 786-277-5559.",
  eyebrow="Sunset Trips", h1="Sunset Trips", sub="Chase a sunset on the water, where the sunsets hit just right.",
  hero_img="sunset-guests.jpg", hero_alt="Group of friends relaxing on the bow of a boat with the sun setting behind them", hero_note=None, pos="center 40%",
  intro_html='''      <p>Looking for the best way to spend a day in the Keys? Jump aboard and let&rsquo;s make some memories! Whether you want to snorkel, hang out at the sandbar, chase a sunset, or just cruise around with the music up, we&rsquo;ve got you covered.</p>
      <p>Our trips are all private and designed just for you, no big crowds, no fixed schedule, just good vibes and a perfect day on the water.</p>
      <p><span class="ph">[Placeholder: sunset trip length and departure time. Not stated on the current site.]</span></p>''',
  highlights=["Private trip, designed just for your group", "Captain Gil knows where the sunsets hit just right", "No big crowds, no fixed schedule", "Great for first-time visitors and Keys regulars alike"],
  gallery_imgs=[("sunset-guests.jpg","Friends relaxing on the bow at sunset"),("gen-sunset-horizon.jpg","Sunset over calm water with mangrove islands (generated atmosphere image)")])

trip_page("private-trips",
  title="Private Boat Trips Key Largo | Captain Gil | Licensed Master Captain | 786-277-5559",
  desc="All of Captain Gil's trips are private and designed just for you. Cruise the Florida Keys with the music up aboard a 26.6-foot Sailfish. Call 786-277-5559.",
  eyebrow="Private Trips", h1="Private Trips", sub="No big crowds, no fixed schedule, just good vibes and a perfect day on the water.",
  hero_img="guests-canal.jpg", hero_alt="Six friends smiling together aboard a boat on a canal lined with palm trees and tiki huts", hero_note=None,
  intro_html='''      <p>Our trips are all private and designed just for you, no big crowds, no fixed schedule, just good vibes and a perfect day on the water.</p>
      <p>Whether you want to snorkel, hang out at the sandbar, chase a sunset, or just cruise around with the music up, we&rsquo;ve got you covered. You&rsquo;ll be cruising on our 26.6-foot Sailfish, powered by twin Yamaha 150s (translation: it&rsquo;s fast, smooth, and super comfortable). There&rsquo;s plenty of room to stretch out, splash around, and soak up the sun.</p>
      <p>Whether you&rsquo;re visiting for the first time or you&rsquo;ve been coming to the Keys for years, we&rsquo;ll make sure this is a day you&rsquo;ll be talking about long after you get back on land.</p>''',
  highlights=["Every trip is private, just for your group", "Mix snorkeling, sandbar, sunset, or cruising your way", "No big crowds, no fixed schedule", "Plenty of room to stretch out, splash around, and soak up the sun"],
  gallery_imgs=[("guests-canal.jpg","Friends aboard a boat on a sunny canal"),("sunset-guests.jpg","Friends relaxing on the bow at sunset")])

trip_page("vessel-relocation",
  title="Vessel Relocation &amp; Transportation | Captain Gil | Licensed Master Captain | 786-277-5559",
  desc="Vessel relocation and transportation with Captain Albert Gil, Licensed Master Captain. Call 786-277-5559 to talk through your move.",
  eyebrow="Captain Services", h1="Vessel Relocation &amp; Transportation", sub="Licensed Master Captain services for moving and transporting vessels.",
  hero_img="gen-open-water-wake.jpg", hero_alt="Open water with a long wake trail at dawn (generated atmosphere image)", hero_note="Atmosphere image (generated)",
  intro_html='''      <p>Captain Albert Gil is a Licensed Master Captain. Along with private trips on the water, vessel relocation and transportation are available.</p>
      <p><span class="ph">[Placeholder: details about vessel relocation and transportation, such as routes, vessel types, and how to arrange it. The current site names this service but gives no further details.]</span></p>''',
  highlights=["Licensed Master Captain", "Vessel relocation", "Vessel transportation", "Call to discuss your move"],
  gallery_imgs=[("open-water-horizon.jpg","Open water stretching to a distant shoreline under a blue sky"),("gen-open-water-wake.jpg","Open water with a wake trail at dawn (generated atmosphere image)")],
  kind="relocation")
