// Captain Gil draft site — vanilla JS only.
(function () {
  // Mobile navigation
  var toggle = document.querySelector('.nav-toggle');
  var links = document.getElementById('nav-links');
  if (toggle && links) {
    toggle.addEventListener('click', function () {
      var open = links.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && links.classList.contains('open')) {
        links.classList.remove('open');
        toggle.setAttribute('aria-expanded', 'false');
        toggle.focus();
      }
    });
  }

  // Gallery filters
  var filters = document.querySelectorAll('.filter');
  if (filters.length) {
    filters.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var cat = btn.getAttribute('data-filter');
        filters.forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
        document.querySelectorAll('.gallery [data-cat]').forEach(function (item) {
          item.style.display = (cat === 'all' || item.getAttribute('data-cat') === cat) ? '' : 'none';
        });
      });
    });
  }

  // Lightbox
  var lb = document.getElementById('lightbox');
  if (lb) {
    var lbImg = lb.querySelector('img');
    var closeBtn = lb.querySelector('button');
    var lastFocus = null;
    document.querySelectorAll('[data-lightbox]').forEach(function (a) {
      a.addEventListener('click', function (e) {
        e.preventDefault();
        lastFocus = a;
        lbImg.src = a.getAttribute('href');
        var img = a.querySelector('img');
        lbImg.alt = img ? img.alt : '';
        lb.classList.add('open');
        closeBtn.focus();
      });
    });
    function close() { lb.classList.remove('open'); if (lastFocus) lastFocus.focus(); }
    closeBtn.addEventListener('click', close);
    lb.addEventListener('click', function (e) { if (e.target === lb) close(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && lb.classList.contains('open')) close(); });
  }

  // Build Your Day inquiry builder (contact page)
  var byd = document.getElementById('byd-form');
  if (byd) {
    var summaryEl = document.getElementById('byd-summary-text');
    var textLink = document.getElementById('byd-text');
    var copyBtn = document.getElementById('byd-copy');
    var statusEl = document.getElementById('byd-status');
    var decode = function (html) { var t = document.createElement('textarea'); t.innerHTML = html; return t.value; };
    var buildSummary = function () {
      var trip = byd.querySelector('input[name="trip"]:checked');
      var destination = byd.querySelector('input[name="destination"]:checked');
      var vessel = byd.querySelector('input[name="vessel"]:checked');
      var guests = byd.querySelector('#byd-guests');
      var date = byd.querySelector('#byd-date');
      var name = byd.querySelector('#byd-name').value.trim();
      var notes = byd.querySelector('#byd-notes').value.trim();
      var lines = ['Hi Captain Gil!' + (name ? ' This is ' + name + '.' : '') + " I'd like to plan a day on the water."];
      if (trip) lines.push('Trip: ' + decode(trip.value));
      if (destination) lines.push('Destination: ' + decode(destination.value));
      if (vessel) lines.push('Boat preference: ' + decode(vessel.value));
      if (guests.value) lines.push('Group size: ' + decode(guests.options[guests.selectedIndex].innerHTML));
      if (date.value) {
        var p = date.value.split('-');
        var d = new Date(+p[0], +p[1] - 1, +p[2]);
        lines.push('Preferred date: ' + d.toLocaleDateString('en-US', { weekday: 'short', month: 'long', day: 'numeric', year: 'numeric' }));
      }
      if (notes) lines.push('Notes: ' + notes);
      return lines.join('\n');
    };
    var refresh = function () {
      var text = buildSummary();
      summaryEl.textContent = text;
      textLink.setAttribute('href', 'sms:+17862775559?&body=' + encodeURIComponent(text));
    };
    // Pre-select the trip passed in the URL, e.g. contact.html?trip=sandbar
    var tripMap = { fishing: 'Fishing Charter', guatemala: 'Fishing Charter', sandbar: 'Sandbar Trip', snorkeling: 'Snorkeling', sunset: 'Sunset Trip', private: 'Private Trip', relocation: 'Vessel Relocation & Transportation' };
    var wanted = null;
    try { wanted = new URLSearchParams(window.location.search).get('trip'); } catch (e) { wanted = null; }
    if (wanted) {
      wanted = wanted.toLowerCase().trim();
      var aliases = { 'fishing-charters': 'fishing', 'fishing-charter': 'fishing', 'sandbar-trips': 'sandbar', 'sunset-trips': 'sunset', 'private-trips': 'private', 'vessel-relocation': 'relocation', 'relocation-transportation': 'relocation' };
      wanted = aliases[wanted] || wanted;
      if (tripMap[wanted]) {
        byd.querySelectorAll('input[name="trip"]').forEach(function (r) {
          if (r.value === tripMap[wanted]) r.checked = true;
        });
      }
    }
    if (wanted === 'guatemala') {
      byd.querySelectorAll('input[name="destination"]').forEach(function (r) {
        if (decode(r.value).indexOf('Guatemala') === 0) r.checked = true;
      });
    }
    byd.addEventListener('input', refresh);
    byd.addEventListener('change', refresh);
    byd.addEventListener('submit', function (e) { e.preventDefault(); });
    var showStatus = function (msg) { statusEl.textContent = msg; statusEl.hidden = false; };
    var fallbackCopy = function (text) {
      var ta = document.createElement('textarea');
      ta.value = text; ta.setAttribute('readonly', '');
      ta.style.position = 'fixed'; ta.style.opacity = '0';
      document.body.appendChild(ta); ta.select();
      var ok = false;
      try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
      document.body.removeChild(ta);
      return ok;
    };
    copyBtn.addEventListener('click', function () {
      var text = buildSummary();
      var done = function () { showStatus('Inquiry copied. Paste it into a text or email to Captain Gil, or call 786-277-5559.'); };
      var fail = function () {
        if (fallbackCopy(text)) done();
        else showStatus('Copying is not available in this browser. Select the summary above and copy it, or call 786-277-5559.');
      };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, fail);
      else fail();
    });
    refresh();
  }

  // Footer year
  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
