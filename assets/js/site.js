/* site.js: form prefill from links, WhatsApp quote form, menu and phone bar. */
(function () {
  'use strict';

  var ne = document.documentElement.lang.indexOf('ne') === 0;

  /* ---- Contact form prefill from links --------------------------------- */
  var params = new URLSearchParams(window.location.search);
  ['facility_type', 'area_sqft', 'service_city', 'request_type', 'inspection_type', 'pest_type'].forEach(function (key) {
    var val = params.get(key);
    if (!val) return;
    var el = document.querySelector('[name="' + key + '"]');
    if (el && el.type === 'radio') {
      Array.prototype.forEach.call(document.getElementsByName(key), function (r) { r.checked = r.value === val; });
    } else if (el) el.value = val;
  });

  /* ---- Quote form → WhatsApp -------------------------------------------
     There is no form backend: the form composes a WhatsApp message to the
     business number and opens it. Nothing is sent until the visitor presses
     send in WhatsApp. Without JS the form still opens the chat. */
  var quote = document.getElementById('quote-form');
  if (quote) {
    quote.addEventListener('submit', function (e) {
      e.preventDefault();
      var f = quote.elements;
      var lines = [ne ? 'kavachpest.com बाट लागत अनुरोध' : 'Quote request from kavachpest.com'];
      [['facility_type', 'Facility'], ['service_city', 'City'], ['request_type', 'Request'], ['inspection_type', 'Site inspection'],
       ['pest_type', 'Pest'], ['area_sqft', 'Area / total rooms'], ['name', 'Name'],
       ['location', 'Location / area'], ['notes', 'What we have seen']].forEach(function (pair) {
        var el = f[pair[0]];
        var v = el && el.value.trim();
        if (v) lines.push(pair[1] + ': ' + v);
      });
      if (window.KavachEnquiries) {
        var attribution = window.KavachEnquiries.attribution();
        lines.push('Website entry: ' + attribution.landing);
        lines.push('Source clue: ' + attribution.source + ' / ' + attribution.medium + (attribution.campaign ? ' / ' + attribution.campaign : ''));
        var buckets = { 'Restaurant / F&B': 'restaurant', 'Hotel / Guesthouse': 'hotel', 'Warehouse / Godown': 'warehouse', 'Office / Retail': 'office_retail', 'Residential': 'residential' };
        var cities = { Kathmandu: 'kathmandu', Lalitpur: 'lalitpur', Bhaktapur: 'bhaktapur', Other: 'other' };
        var requests = { 'Recurring programme': 'programme', 'One-off treatment': 'treatment', 'Not sure': 'not_sure' };
        window.KavachEnquiries.track('quote_handoff', {
          facility_bucket: buckets[f.facility_type.value] || 'unknown',
          service_city: cities[f.service_city && f.service_city.value] || 'unknown',
          request_type: requests[f.request_type && f.request_type.value] || 'unknown'
        });
      }
      var url = 'https://wa.me/' + quote.getAttribute('data-wa') +
                '?text=' + encodeURIComponent(lines.join('\n'));
      window.location.href = url;
    });
  }

  /* ---- Menu closes with Escape ------------------------ */
  var menu = document.querySelector('details.menu');
  if (menu) {
    document.addEventListener('keydown', function (e) {
      if (e.key !== 'Escape' || !menu.open) return;
      menu.open = false;
      menu.querySelector('summary').focus();
    });
  }

  /* ---- Desktop submenus: hover works alone, the small arrow is for keys and touch */
  var openers = document.querySelectorAll('.sub-open');
  function closeSubs(except) {
    Array.prototype.forEach.call(openers, function (b) { if (b !== except) b.setAttribute('aria-expanded', 'false'); });
  }
  Array.prototype.forEach.call(openers, function (b) {
    b.addEventListener('click', function () {
      closeSubs(b);
      b.setAttribute('aria-expanded', b.getAttribute('aria-expanded') === 'true' ? 'false' : 'true');
    });
    b.parentNode.addEventListener('focusout', function (e) {
      if (!b.parentNode.contains(e.relatedTarget)) b.setAttribute('aria-expanded', 'false');
    });
    b.parentNode.addEventListener('keydown', function (e) {
      if (e.key !== 'Escape' || b.getAttribute('aria-expanded') !== 'true') return;
      closeSubs();
      b.focus();
    });
  });

  /* ---- Phone bar: hide it while the same actions show --- */
  var bar = document.querySelector('.call-bar');
  var same = document.querySelectorAll('.first .actions, .form');
  if (bar && document.querySelector('.first') && 'IntersectionObserver' in window) {
    var showing = [];
    var barIo = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        showing = showing.filter(function (t) { return t !== e.target; });
        if (e.isIntersecting) showing.push(e.target);
      });
      bar.toggleAttribute('data-off', showing.length > 0);
    });
    Array.prototype.forEach.call(same, function (el) { barIo.observe(el); });
  }
})();
