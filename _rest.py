
# ---------------------------------------------------------------- TOURNAMENTS
T = [
 ("tournament-fiu-2018.jpg", "Team Epic holding awards and checks at the F.I.U. Fishing Tournament 2018", "Team Epic", "F.I.U. Fishing Tournament 2018", ["1st Place"]),
 ("tournament-naked-warrior-2020.jpg", "Team MOT Crew holding a first place check for $1,000 at the Naked Warrior Tournament 2020", "Team MOT Crew", "Naked Warrior Tournament 2020", ["1st Place"]),
 ("tournament-fiu-2017.jpg", "Team Seriously with awards at the F.I.U. Fishing Tournament 2017", "Team Seriously", "F.I.U. Fishing Tournament 2017", ["1st Place"]),
 ("tournament-klk-2019.jpg", "Two anglers holding a mahi-mahi, 1st Annual KLK Fishing Tournament 2019", "Team Fins Up", "1st Annual KLK Fishing Tournament 2019", ["1st Place"]),
 ("tournament-klk-2021.jpg", "Team Fins Up members smiling with a tournament award, 3rd Annual KLK Fishing Tournament 2021", "Team Fins Up", "3rd Annual KLK Fishing Tournament 2021", ["1st Place Heaviest Dolphin", "1st Place Calcutta"]),
]
t_items = "\n".join(f'''    <article class="tourney-item">
      <img src="assets/img/{img}" alt="{alt}" loading="lazy">
      <div class="tourney-body">
        <p class="team">{team}</p>
        <p class="muted" style="margin-bottom:.6rem">{event}</p>
        <div>{"".join(f'<span class="place">{ICON["trophy"]}{p}</span>' for p in places)}</div>
      </div>
    </article>''' for img, alt, team, event, places in T)
tournaments = f'''{page_hero(0, "assets/img/tournament-fiu-2018.jpg", "Team Epic with awards at the F.I.U. Fishing Tournament 2018", "Fishing Tournaments", "Fishing Tournaments", "First-place finishes with Team Epic, Team MOT Crew, Team Seriously, and Team Fins Up.", [("Home","index.html"),("Tournaments",None)], pos="center 35%")}

<section class="section">
  <div class="container">
    <div class="tourney">
{t_items}
    </div>
  </div>
</section>

{cta_band(0)}
'''
page("tournaments.html", title="Fishing Tournament Wins | Captain Gil | FIU, Naked Warrior, KLK",
     desc="Captain Gil's fishing tournament wins: F.I.U. Fishing Tournament 2017 and 2018, Naked Warrior Tournament 2020, and KLK Fishing Tournaments 2019 and 2021.",
     current="tournaments", body=tournaments)

# ---------------------------------------------------------------- FAQ
FAQ_ALL = FAQ_HOME + [
 ("Where do trips leave from?", '<span class="ph">[Placeholder: departure location or marina, and whether pickup is offered.]</span>'),
 ("How many guests can come?", '<span class="ph">[Placeholder: maximum number of guests.]</span>'),
 ("Is snorkel gear provided?", '<span class="ph">[Placeholder: what is included on each trip.]</span>'),
 ("Do you offer vessel relocation?", "Yes. Vessel relocation and transportation are available with Captain Gil, a Licensed Master Captain. Call 786-277-5559 to talk through your move."),
 ("What are your hours?", "09:00 am – 05:00 pm. <span class=\"ph\">[Placeholder: which days of the week.]</span>"),
 ("Do you host trips in Guatemala?", "Captain Gil hosts trips for friends and families at Pacific Fins Resort, Guatemala, with great fishing, adventure, and relaxation. <span class=\"ph\">[Placeholder: dates and how to join.]</span>"),
]
import re as _re
faq = f'''{page_hero(0, "assets/img/boat-anchored.jpg", "Center console boat anchored in shallow turquoise water", "FAQ", "Frequently asked questions", "Answers from Captain Gil&rsquo;s current site. Anything not yet answered is marked as a placeholder.", [("Home","index.html"),("FAQ",None)])}

<section class="section">
  <div class="container">
    <div class="faq">
{faq_html(FAQ_ALL)}
    </div>
    <div style="max-width:860px;margin:1.6rem auto 0">{LEGEND}</div>
  </div>
</section>

{cta_band(0, "Still have a question?", "Call Captain Gil and ask. He&rsquo;ll help you plan the right trip for your group.")}
'''
page("faq.html", title="FAQ | Captain Gil | Private Boat Trips in the Florida Keys | 786-277-5559",
     desc="Answers to common questions about private trips with Captain Gil: the boat, trip types, booking, and vessel relocation. Call 786-277-5559.",
     current="faq", body=faq,
     extra_ld=faq_ld([(_re.sub('<[^>]+>','',q), _re.sub('<[^>]+>','',a)) for q, a in FAQ_ALL if "Placeholder" not in a]))

# ---------------------------------------------------------------- CONTACT
contact = f'''{page_hero(0, "assets/img/open-water-horizon.jpg", "Open water stretching to a distant shoreline under a blue sky", "Contact", "Contact Us", "Better yet, see us in person! We love our customers, so feel free to drop us a line.", [("Home","index.html"),("Contact",None)], pos="center 55%")}

<section class="section">
  <div class="container contact-grid">
    <div class="info-card">
      <span class="eyebrow light">Get in touch</span>
      <h2>Master Captain Alberto Gil</h2>
      <ul class="info-list">
        <li>{ICON["phone"]}<span><small>Phone</small><a href="{PHONE_TEL}">{PHONE_DISPLAY}</a></span></li>
        <li>{ICON["clock"]}<span><small>Hours</small>09:00 am – 05:00 pm<br><span class="ph">[Placeholder: days of the week]</span></span></li>
        <li>{ICON["pin"]}<span><small>Location</small>Key Largo, Florida<br><span class="ph">[Placeholder: street address / marina, if Captain Gil wants it shown]</span></span></li>
        <li>{ICON["mail"]}<span><small>Email</small><span class="ph">[Placeholder: email address]</span></span></li>
      </ul>
      <div style="margin-top:1.8rem"><a class="btn btn-primary" href="{PHONE_TEL}">{ICON["phone"]} Call Now</a></div>
    </div>
    <div class="form-card">
      <h2 style="font-size:1.8rem">Drop us a line!</h2>
      <p class="muted">Tell Captain Gil what you have in mind and he&rsquo;ll get back to you.</p>
      <form id="inquiry-form" novalidate>
        <div class="field-row">
          <div class="field"><label for="name">Name</label><input id="name" name="name" type="text" autocomplete="name"></div>
          <div class="field"><label for="email">Email*</label><input id="email" name="email" type="email" autocomplete="email" required></div>
        </div>
        <div class="field-row">
          <div class="field"><label for="phone">Phone</label><input id="phone" name="phone" type="tel" autocomplete="tel"></div>
          <div class="field"><label for="trip">Trip</label>
            <select id="trip" name="trip">
              <option value="">Choose a trip</option>
              <option>Sandbar Trip</option>
              <option>Snorkeling</option>
              <option>Sunset Trip</option>
              <option>Private Trip</option>
              <option>Vessel Relocation &amp; Transportation</option>
              <option>Not sure yet</option>
            </select>
          </div>
        </div>
        <div class="field-row">
          <div class="field"><label for="date">Preferred date</label><input id="date" name="date" type="date"></div>
          <div class="field"><label for="guests">Number of guests</label><input id="guests" name="guests" type="number" min="1" inputmode="numeric"></div>
        </div>
        <div class="field"><label for="message">Message</label><textarea id="message" name="message" rows="4"></textarea></div>
        <button class="btn btn-teal" type="submit">Send Request</button>
        <p class="muted" style="font-size:.85rem;margin:.9rem 0 0"><span class="ph">Draft form</span> Not connected yet. <span class="ph">[Placeholder: choose where form requests are delivered, for example a form service or Captain Gil&rsquo;s email.]</span></p>
        <div class="form-status" id="form-status" role="status" tabindex="-1" hidden>Thanks! This draft form isn&rsquo;t connected yet, so nothing was sent. Please call Captain Gil at <a href="{PHONE_TEL}">{PHONE_DISPLAY}</a>.</div>
      </form>
    </div>
  </div>
</section>
'''
page("contact.html", title="Contact Captain Gil | 786-277-5559 | Florida Keys Boat Trips",
     desc="Contact Master Captain Alberto Gil to plan a private sandbar, snorkeling, sunset, or private boat trip, or vessel relocation. Call 786-277-5559, hours 09:00 am - 05:00 pm.",
     current="contact", body=contact)

# ---------------------------------------------------------------- 404
nf = f'''<section class="section center" style="padding-top:6rem;padding-bottom:6rem">
  <div class="container">
    <img src="assets/img/logo-captain-gil.jpg" alt="Captain Gil logo" width="120" height="120" style="border-radius:50%;margin:0 auto 1.5rem">
    <span class="eyebrow">Page not found</span>
    <h1>Looks like we drifted off course</h1>
    <p class="lead">The page you&rsquo;re looking for isn&rsquo;t here.</p>
    <div class="hero-actions" style="justify-content:center">
      <a class="btn btn-teal" href="index.html">Back to Home</a>
      <a class="btn btn-outline-dark" href="trips/index.html">See Trips</a>
    </div>
  </div>
</section>
'''
page("404.html", title="Page Not Found | Captain Gil", desc="Page not found.", current="", body=nf)
