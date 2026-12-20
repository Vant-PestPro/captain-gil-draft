
# ---------------------------------------------------------------- shared bits
def cta_band(depth, heading="Ready to plan your day on the water?", text="Call Captain Gil to talk about your trip, or send a trip request and he will get back to you."):
    return f'''<section class="cta-band">
  <img class="bg" src="{rel(depth, "assets/img/boat-anchored.jpg")}" alt="" loading="lazy" width="1400" height="1050">
  <div class="container cta-inner">
    <div>
      <span class="eyebrow light">Book your trip</span>
      <h2>{heading}</h2>
      <p>{text}</p>
    </div>
    <div style="display:flex;flex-direction:column;gap:.9rem;align-items:flex-start">
      <a class="phone-big" href="{PHONE_TEL}">{PHONE_DISPLAY}</a>
      <div class="hero-actions">
        <a class="btn btn-primary" href="{PHONE_TEL}">{ICON["phone"]} Call Captain Gil</a>
        <a class="btn btn-outline" href="{rel(depth, "contact.html")}">Send a Trip Request</a>
      </div>
    </div>
  </div>
</section>'''

def page_hero(depth, img, alt, eyebrow, h1, sub, crumbs, note=None, pos=None):
    cr = " / ".join((f'<a href="{rel(depth, h)}">{t}</a>' if h else t) for t, h in crumbs)
    n = f'\n  <span class="photo-note">{note}</span>' if note else ""
    style = f' style="object-position:{pos}"' if pos else ""
    return f'''<section class="page-hero">
  <img class="hero-bg" src="{rel(depth, img)}" alt="{alt}" width="1800" height="1200" fetchpriority="high"{style}>
  <div class="container hero-inner">
    <p class="crumbs">{cr}</p>
    <span class="eyebrow light">{eyebrow}</span>
    <h1>{h1}</h1>
    <p class="sub">{sub}</p>
  </div>{n}
</section>'''

TRIP_CARDS = [
 dict(href="trips/sandbar-trips.html", img="assets/img/sandbar-float.jpg", alt="Guests relaxing on a floating mat in clear turquoise water beside the boat", tag="Private trip",
      title="Sandbar Trips", text="Hang out at the sandbar, splash around, and soak up the sun on a private trip designed just for you."),
 dict(href="trips/snorkeling.html", img="assets/img/gen-snorkeling-reef.jpg", alt="Illustration-style underwater view of a coral reef with tropical fish and sun rays (generated atmosphere image)", tag="Private trip",
      title="Snorkeling", text="Captain Gil knows where the water&rsquo;s clearest and the fish are friendliest. Snorkel on a private trip built around your group."),
 dict(href="trips/sunset-trips.html", img="assets/img/sunset-guests.jpg", alt="Group of friends relaxing on the bow of a boat with the sun setting behind them", tag="Private trip",
      title="Sunset Trips", text="Chase a sunset on the water. Captain Gil knows where the sunsets hit just right."),
 dict(href="trips/private-trips.html", img="assets/img/guests-canal.jpg", alt="Six friends smiling together aboard a boat on a canal lined with palm trees and tiki huts", tag="Just for you",
      title="Private Trips", text="Just cruise around with the music up. No big crowds, no fixed schedule, just good vibes and a perfect day on the water."),
 dict(href="trips/vessel-relocation.html", img="assets/img/gen-open-water-wake.jpg", alt="Open water with a long wake trail at dawn (generated atmosphere image)", tag="Captain services",
      title="Vessel Relocation &amp; Transportation", text="Licensed Master Captain services for vessel relocation and transportation. Call to talk through your move."),
]

def trip_cards(depth, exclude=None, limit=None):
    out = []
    for c in TRIP_CARDS:
        if exclude and c["href"] == exclude: continue
        out.append(f'''    <article class="card">
      <a class="card-media" href="{rel(depth, c["href"])}" tabindex="-1" aria-hidden="true"><img src="{rel(depth, c["img"])}" alt="{c["alt"]}" loading="lazy"><span class="tag">{c["tag"]}</span></a>
      <div class="card-body">
        <h3>{c["title"]}</h3>
        <p>{c["text"]}</p>
        <p class="card-price">Price: <span class="ph">[Placeholder: price]</span></p>
        <a class="more" href="{rel(depth, c["href"])}">See details &rarr;</a>
      </div>
    </article>''')
    if limit: out = out[:limit]
    return "\n".join(out)

LEGEND = '<p class="legend"><span class="ph">Placeholder</span> marks information that is not on the current captaingil.com and still needs to come from Captain Gil.</p>'

def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def faq_html(items):
    return "\n".join(f'''    <details{" open" if i == 0 else ""}>
      <summary>{q}</summary>
      <p>{a}</p>
    </details>''' for i, (q, a) in enumerate(items))

FAQ_HOME = [
 ("Are the trips private?", "Yes. Our trips are all private and designed just for you, no big crowds, no fixed schedule, just good vibes and a perfect day on the water."),
 ("What kinds of trips does Captain Gil offer?", "Sandbar trips, snorkeling, sunset trips, private trips, and vessel relocation and transportation."),
 ("What boat will we be on?", "You&rsquo;ll be cruising on our 26.6-foot Sailfish, powered by twin Yamaha 150s. It&rsquo;s fast, smooth, and super comfortable, with plenty of room to stretch out, splash around, and soak up the sun."),
 ("Who is the captain?", "Captain Gil, a licensed Master Captain with local knowledge and a passion for showing people the best spots in the Keys."),
 ("How do I book a trip?", f"Call Captain Gil at {PHONE_DISPLAY} (hours 09:00 am &ndash; 05:00 pm) or send a trip request through the contact page."),
 ("How much does a trip cost?", '<span class="ph">[Placeholder: pricing. The current site does not list prices. Captain Gil to provide rates, trip lengths, and what is included.]</span>'),
]
