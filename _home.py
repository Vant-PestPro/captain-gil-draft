
# ---------------------------------------------------------------- HOME
home = f'''<section class="hero">
  <img class="hero-bg" src="assets/img/boat-anchored-hero.jpg" alt="Captain Gil&rsquo;s center console boat anchored in clear turquoise water under a blue sky" width="2000" height="1500" fetchpriority="high">
  <div class="container hero-inner">
    <span class="eyebrow light">Licensed Master Captain &middot; Florida Keys</span>
    <h1>Private boat trips with Captain Albert Gil</h1>
    <p class="sub">Sandbar trips, snorkeling, sunset trips, and private trips on a 26.6-foot Sailfish. Plus vessel relocation and transportation.</p>
    <div class="hero-actions">
      <a class="btn btn-primary" href="{PHONE_TEL}">{ICON["phone"]} Call {PHONE_DISPLAY}</a>
      <a class="btn btn-outline" href="trips/index.html">Explore Trips</a>
    </div>
    <div class="hero-badges">
      <span class="badge">{ICON["users"]} All trips are private</span>
      <span class="badge">{ICON["boat"]} 26.6&prime; Sailfish &middot; twin Yamaha 150s</span>
      <span class="badge">{ICON["anchor"]} Licensed Master Captain</span>
    </div>
  </div>
</section>

<div class="trust">
  <div class="container trust-grid">
    <div class="trust-item">{ICON["anchor"]}<span>Licensed Master Captain<small>Local knowledge of the Keys</small></span></div>
    <div class="trust-item">{ICON["users"]}<span>Private trips only<small>No big crowds, no fixed schedule</small></span></div>
    <div class="trust-item">{ICON["boat"]}<span>26.6-foot Sailfish<small>Powered by twin Yamaha 150s</small></span></div>
    <div class="trust-item">{ICON["trophy"]}<span>Tournament winner<small>FIU, Naked Warrior &amp; KLK wins</small></span></div>
  </div>
</div>

<section class="section">
  <div class="container">
    <div class="section-head center">
      <span class="eyebrow">Trips &amp; Services</span>
      <h2>Pick your perfect day on the water</h2>
      <p class="lead">Whether you want to snorkel, hang out at the sandbar, chase a sunset, or just cruise around with the music up, we&rsquo;ve got you covered.</p>
    </div>
    <div class="cards cards-3">
{trip_cards(0)}
    </div>
    <div style="margin-top:1.4rem">{LEGEND}</div>
  </div>
</section>

<section class="section section-sand">
  <div class="container split">
    <div class="split-media">
      <img src="assets/img/guests-canal.jpg" alt="Friends aboard a boat on a sunny canal in the Keys" loading="lazy" width="1800" height="1350">
      <img class="logo-badge" src="assets/img/logo-captain-gil.jpg" alt="Captain Gil logo" loading="lazy" width="120" height="120">
    </div>
    <div>
      <span class="eyebrow">About Captain Gil</span>
      <h2>Looking for the best way to spend a day in the Keys?</h2>
      <p>Jump aboard and let&rsquo;s make some memories! Our trips are all private and designed just for you, no big crowds, no fixed schedule, just good vibes and a perfect day on the water.</p>
      <p>Leading the way is Captain Gil, a licensed pro with local knowledge and a passion for showing people the best spots in the Keys. He knows where the water&rsquo;s clearest, the fish are friendliest, and the sunsets hit just right.</p>
      <ul class="checklist">
        <li>{ICON["check"]}<span>Licensed Master Captain</span></li>
        <li>{ICON["check"]}<span>Every trip is private and designed just for you</span></li>
        <li>{ICON["check"]}<span>26.6-foot Sailfish, fast, smooth, and super comfortable</span></li>
        <li>{ICON["check"]}<span>First-time visitors and longtime Keys regulars welcome</span></li>
      </ul>
      <a class="btn btn-teal" href="about.html">Meet Captain Gil</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="container split reverse">
    <div class="split-media">
      <img src="assets/img/boat-anchored.jpg" alt="Center console boat with a T-top anchored in shallow turquoise water" loading="lazy" width="1400" height="1050">
    </div>
    <div>
      <span class="eyebrow">The Boat</span>
      <h2>A 26.6-foot Sailfish with twin Yamaha 150s</h2>
      <p>You&rsquo;ll be cruising on our 26.6-foot Sailfish, powered by twin Yamaha 150s (translation: it&rsquo;s fast, smooth, and super comfortable). There&rsquo;s plenty of room to stretch out, splash around, and soak up the sun.</p>
      <div class="specs">
        <div class="spec"><strong>26.6 ft</strong><span>Sailfish</span></div>
        <div class="spec"><strong>Twin 150s</strong><span>Yamaha outboards</span></div>
        <div class="spec"><strong><span class="ph">[ ? ]</span></strong><span>Guest capacity <span class="ph">placeholder</span></span></div>
      </div>
    </div>
  </div>
</section>

<section class="section section-foam">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">How booking works</span>
      <h2>Three easy steps</h2>
    </div>
    <div class="steps">
      <div class="step"><h3>Call or send a request</h3><p>Call {PHONE_DISPLAY} between 09:00 am and 05:00 pm, or send a trip request with your name and email.</p></div>
      <div class="step"><h3>Plan your trip</h3><p>Tell Captain Gil what sounds fun: snorkeling, the sandbar, a sunset, or just cruising with the music up. <span class="ph">[Placeholder: confirm booking steps, deposits, and payment with Captain Gil]</span></p></div>
      <div class="step"><h3>Jump aboard</h3><p>Meet at the departure spot and let&rsquo;s make some memories. <span class="ph">[Placeholder: departure location / marina]</span></p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head center">
      <span class="eyebrow">Photo Gallery</span>
      <h2>Journey into the world of boating</h2>
    </div>
    <div class="gallery">
      <a class="wide" href="gallery.html"><img src="assets/img/sandbar-float.jpg" alt="Guests on a floating mat in clear turquoise water" loading="lazy"></a>
      <a class="tall" href="gallery.html"><img src="assets/img/gallery-mahi.jpg" alt="Angler holding a large mahi-mahi on a boat" loading="lazy"></a>
      <a href="gallery.html"><img src="assets/img/sunset-guests.jpg" alt="Friends on the bow at sunset" loading="lazy"></a>
      <a class="tall" href="gallery.html"><img src="assets/img/gallery-sailfish-release.jpg" alt="Two anglers releasing a sailfish alongside the boat" loading="lazy"></a>
      <a href="gallery.html"><img src="assets/img/gallery-tuna-crew.jpg" alt="Fishing crew holding tuna on deck" loading="lazy"></a>
      <a href="gallery.html"><img src="assets/img/gallery-sportfish-crew.jpg" alt="Crew with a catch beside a sportfishing boat" loading="lazy"></a>
    </div>
    <p class="center" style="margin-top:2rem"><a class="btn btn-outline-dark" href="gallery.html">View the Full Gallery</a></p>
  </div>
</section>

<section class="section section-navy">
  <div class="container split">
    <div>
      <span class="eyebrow light">Fishing Tournaments</span>
      <h2>A winning record on the tournament circuit</h2>
      <p style="color:rgba(255,255,255,.85)">First-place finishes with Team Epic, Team MOT Crew, Team Seriously, and Team Fins Up, including the F.I.U. Fishing Tournaments in 2017 and 2018, the Naked Warrior Tournament in 2020, and the KLK Fishing Tournaments in 2019 and 2021.</p>
      <a class="btn btn-primary" href="tournaments.html">See Tournament Wins</a>
    </div>
    <div class="split-media">
      <img src="assets/img/tournament-naked-warrior-2020.jpg" alt="Team MOT Crew holding a first place check at the Naked Warrior Tournament 2020" loading="lazy">
    </div>
  </div>
</section>

<section class="section section-sand">
  <div class="container">
    <div class="section-head center">
      <span class="eyebrow">FAQ</span>
      <h2>Questions before you book</h2>
    </div>
    <div class="faq">
{faq_html(FAQ_HOME)}
    </div>
    <p class="center" style="margin-top:2rem"><a class="btn btn-outline-dark" href="faq.html">More Questions</a></p>
  </div>
</section>

{cta_band(0)}
'''
page("index.html", title="Captain Gil | Private Boat Trips, Sandbar &amp; Snorkeling | Key Largo | 786-277-5559",
     desc="Private sandbar trips, snorkeling, sunset trips and private boat trips with Captain Albert Gil, Licensed Master Captain in the Florida Keys. Vessel relocation and transportation. Call 786-277-5559.",
     current="home", body=home, preload="assets/img/boat-anchored-hero.jpg", extra_ld=faq_ld([(q, a.replace('<span class="ph">','').replace('</span>','')) for q, a in FAQ_HOME if "Placeholder" not in a]))

# ---------------------------------------------------------------- TRIPS INDEX
trips_index = f'''{page_hero(1, "assets/img/sandbar-float.jpg", "Guests relaxing on a floating mat in turquoise water", "Trips &amp; Services", "Trips &amp; Services", "Our trips are all private and designed just for you, no big crowds, no fixed schedule, just good vibes and a perfect day on the water.", [("Home","index.html"),("Trips &amp; Services",None)])}

<section class="section">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">Choose your trip</span>
      <h2>Sandbar, snorkel, sunset, or cruise</h2>
      <p class="lead">Looking for the best way to spend a day in the Keys? Jump aboard and let&rsquo;s make some memories!</p>
    </div>
    <div class="cards cards-3">
{trip_cards(1)}
    </div>
    <div style="margin-top:1.4rem">{LEGEND}</div>
  </div>
</section>

<section class="section section-sand">
  <div class="container split">
    <div class="split-media"><img src="../assets/img/boat-anchored.jpg" alt="Center console boat anchored in shallow turquoise water" loading="lazy"></div>
    <div>
      <span class="eyebrow">Every trip</span>
      <h2>Your boat, your captain, your day</h2>
      <ul class="checklist">
        <li>{ICON["check"]}<span>All trips are private and designed just for you</span></li>
        <li>{ICON["check"]}<span>No big crowds, no fixed schedule</span></li>
        <li>{ICON["check"]}<span>26.6-foot Sailfish powered by twin Yamaha 150s</span></li>
        <li>{ICON["check"]}<span>Led by Captain Gil, a licensed pro with local knowledge of the Keys</span></li>
      </ul>
      <a class="btn btn-teal" href="{PHONE_TEL}">{ICON["phone"]} Call {PHONE_DISPLAY}</a>
    </div>
  </div>
</section>

{cta_band(1, "Not sure which trip is right for you?", "Call Captain Gil and tell him what your group wants to do. He knows where the water&rsquo;s clearest, the fish are friendliest, and the sunsets hit just right.")}
'''
page("trips/index.html", title="Trips &amp; Services | Captain Gil | Key Largo Private Boat Trips | 786-277-5559",
     desc="Sandbar trips, snorkeling, sunset trips, private trips, and vessel relocation and transportation with Captain Gil, Licensed Master Captain. All trips are private. Call 786-277-5559.",
     current="trips", body=trips_index, depth=1)
