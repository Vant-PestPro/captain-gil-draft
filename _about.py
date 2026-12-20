
# ---------------------------------------------------------------- ABOUT
about = f'''{page_hero(0, "assets/img/guests-canal.jpg", "Friends aboard a boat on a sunny canal in the Keys", "About", "About Captain Gil", "A licensed pro with local knowledge and a passion for showing people the best spots in the Keys.", [("Home","index.html"),("About",None)])}

<section class="section">
  <div class="container split">
    <div class="split-media">
      <img src="assets/img/logo-captain-gil.jpg" alt="Captain Gil logo: a captain in a cap and sunglasses inside a rope circle with anchors" loading="lazy" style="max-width:420px;margin-inline:auto;box-shadow:none">
    </div>
    <div>
      <span class="eyebrow">Licensed Master Captain</span>
      <h2>Captain Albert Gil</h2>
      <p class="lead">Leading the way is Captain Gil, a licensed pro with local knowledge and a passion for showing people the best spots in the Keys. He knows where the water&rsquo;s clearest, the fish are friendliest, and the sunsets hit just right.</p>
      <p>Looking for the best way to spend a day in the Keys? Jump aboard and let&rsquo;s make some memories! Whether you want to snorkel, hang out at the sandbar, chase a sunset, or just cruise around with the music up, we&rsquo;ve got you covered.</p>
      <p>Our trips are all private and designed just for you, no big crowds, no fixed schedule, just good vibes and a perfect day on the water.</p>
      <p>Whether you&rsquo;re visiting for the first time or you&rsquo;ve been coming to the Keys for years, we&rsquo;ll make sure this is a day you&rsquo;ll be talking about long after you get back on land.</p>
      <p><span class="ph">[Placeholder: a photo of Captain Gil himself, plus a short bio (years on the water, license details he wants to share). The current site shows the logo here, not a portrait.]</span></p>
    </div>
  </div>
</section>

<section class="section section-sand">
  <div class="container split reverse">
    <div class="split-media"><img src="assets/img/boat-anchored.jpg" alt="Center console boat with T-top anchored in shallow turquoise water" loading="lazy"></div>
    <div>
      <span class="eyebrow">The Boat</span>
      <h2>26.6-foot Sailfish, twin Yamaha 150s</h2>
      <p>You&rsquo;ll be cruising on our 26.6-foot Sailfish, powered by twin Yamaha 150s (translation: it&rsquo;s fast, smooth, and super comfortable). There&rsquo;s plenty of room to stretch out, splash around, and soak up the sun.</p>
      <div class="specs">
        <div class="spec"><strong>26.6 ft</strong><span>Sailfish</span></div>
        <div class="spec"><strong>Twin 150s</strong><span>Yamaha outboards</span></div>
        <div class="spec"><strong><span class="ph">[ ? ]</span></strong><span>Guest capacity <span class="ph">placeholder</span></span></div>
      </div>
      <p style="margin-top:1.2rem"><span class="ph">[Placeholder: boat amenities such as shade, cooler, sound system, restroom. Not stated on the current site.]</span></p>
    </div>
  </div>
</section>

<section class="section">
  <div class="container split">
    <div class="split-media"><img src="assets/img/gallery-sportfish-crew.jpg" alt="Crew with a catch beside a sportfishing boat" loading="lazy"></div>
    <div>
      <span class="eyebrow">Pacific Fins Resort, Guatemala</span>
      <h2>Trips for friends and families</h2>
      <p class="lead">Come join me at Pacific Fins Resort, Guatemala! I host unforgettable trips for friends and families, great fishing, adventure, and relaxation. 🌴🎣☀️</p>
      <p><span class="ph">[Placeholder: dates, packages, and how to join a Pacific Fins Resort trip. Not stated on the current site.]</span></p>
      <a class="btn btn-outline-dark" href="gallery.html">See the Gallery</a>
    </div>
  </div>
</section>

<section class="section section-foam">
  <div class="container split reverse">
    <div class="split-media"><img src="assets/img/tournament-fiu-2018.jpg" alt="Team Epic with awards at the F.I.U. Fishing Tournament 2018" loading="lazy"></div>
    <div>
      <span class="eyebrow">Fishing Tournaments</span>
      <h2>First-place finishes</h2>
      <p>Team Epic won 1st Place at the F.I.U. Fishing Tournament 2018, Team Seriously won 1st Place at the F.I.U. Fishing Tournament 2017, and Team MOT Crew won 1st Place at the Naked Warrior Tournament 2020. Team Fins Up won 1st place at the 1st Annual KLK Fishing Tournament 2019, plus 1st place Heaviest Dolphin and 1st Place Calcutta at the 3rd Annual KLK Fishing Tournament 2021.</p>
      <a class="btn btn-teal" href="tournaments.html">See Tournament Wins</a>
    </div>
  </div>
</section>

{cta_band(0)}
'''
page("about.html", title="About Captain Albert Gil | Licensed Master Captain | Florida Keys | 786-277-5559",
     desc="Meet Captain Albert Gil, Licensed Master Captain in the Florida Keys. Private trips aboard a 26.6-foot Sailfish with twin Yamaha 150s. Call 786-277-5559.",
     current="about", body=about)

# ---------------------------------------------------------------- GALLERY
GAL = [
 ("sandbar-float.jpg", "Guests relaxing on a floating mat in clear turquoise water beside the boat", "trips", "wide"),
 ("boat-anchored.jpg", "Center console boat with T-top anchored in shallow turquoise water", "boat", "wide"),
 ("guests-canal.jpg", "Friends aboard a boat on a sunny canal lined with palm trees and tiki huts", "trips", ""),
 ("sunset-guests.jpg", "Group of friends relaxing on the bow of a boat at sunset", "trips", ""),
 ("gallery-mahi.jpg", "Angler holding a large mahi-mahi on a boat", "fishing", "tall"),
 ("gallery-sailfish-release.jpg", "Two anglers releasing a sailfish alongside the boat", "fishing", "tall"),
 ("gallery-tuna-angler.jpg", "Angler holding a large tuna on a sportfishing boat", "fishing", "tall"),
 ("gallery-sportfish-crew.jpg", "Crew with a catch beside a sportfishing boat", "fishing", ""),
 ("gallery-tuna-crew.jpg", "Fishing crew holding tuna on deck", "fishing", "wide"),
 ("open-water-horizon.jpg", "Open water stretching to a distant shoreline under a blue sky", "boat", ""),
 ("tournament-fiu-2018.jpg", "Team Epic with awards at the F.I.U. Fishing Tournament 2018", "tournaments", "wide"),
 ("tournament-naked-warrior-2020.jpg", "Team MOT Crew holding a first place check at the Naked Warrior Tournament 2020", "tournaments", ""),
 ("tournament-fiu-2017.jpg", "Team Seriously at the F.I.U. Fishing Tournament 2017", "tournaments", "wide"),
 ("tournament-klk-2019.jpg", "Team Fins Up holding a mahi-mahi, 1st Annual KLK Fishing Tournament 2019", "tournaments", ""),
 ("tournament-klk-2021.jpg", "Team Fins Up with a tournament award, 3rd Annual KLK Fishing Tournament 2021", "tournaments", ""),
]
gal_items = "\n".join(f'''      <a href="assets/img/{f}" data-lightbox data-cat="{c}" class="{cls}"><img src="assets/img/{f}" alt="{a}" loading="lazy"></a>''' for f, a, c, cls in GAL)
gallery = f'''{page_hero(0, "assets/img/sunset-guests.jpg", "Group of friends relaxing on the bow of a boat at sunset", "Photo Gallery", "Journey into the world of boating", "Photos from trips, fishing days, and tournament wins.", [("Home","index.html"),("Gallery",None)], pos="center 45%")}

<section class="section">
  <div class="container">
    <div class="filters" role="group" aria-label="Filter gallery">
      <button class="filter" type="button" data-filter="all" aria-pressed="true">All</button>
      <button class="filter" type="button" data-filter="trips" aria-pressed="false">Trips</button>
      <button class="filter" type="button" data-filter="boat" aria-pressed="false">The Boat</button>
      <button class="filter" type="button" data-filter="fishing" aria-pressed="false">Fishing</button>
      <button class="filter" type="button" data-filter="tournaments" aria-pressed="false">Tournaments</button>
    </div>
    <div class="gallery">
{gal_items}
    </div>
    <p class="muted" style="margin-top:1.4rem;font-size:.92rem">All photos on this page are from the current captaingil.com.</p>
  </div>
</section>

<section class="section section-sand">
  <div class="container split">
    <div class="split-media"><img src="assets/img/gallery-sportfish-crew.jpg" alt="Crew with a catch beside a sportfishing boat" loading="lazy"></div>
    <div>
      <span class="eyebrow">Pacific Fins Resort, Guatemala</span>
      <h2>Come join me at Pacific Fins Resort</h2>
      <p class="lead">I host unforgettable trips for friends and families, great fishing, adventure, and relaxation. 🌴🎣☀️</p>
    </div>
  </div>
</section>

{cta_band(0, "Want your day on the water in the next gallery?", "Call Captain Gil to plan a private trip for your group.")}
'''
page("gallery.html", title="Photo Gallery | Captain Gil | Florida Keys Boat Trips | 786-277-5559",
     desc="Photos from Captain Gil's Florida Keys boat trips, fishing days, and tournament wins, plus Pacific Fins Resort, Guatemala. Call 786-277-5559.",
     current="gallery", body=gallery)
gallery_lb = '<div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Photo viewer"><button type="button" aria-label="Close">&times;</button><img src="" alt=""></div>\n'
