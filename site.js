// HouseClear — shared behaviour
(function () {
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('main-nav');
  var mq = window.matchMedia('(max-width: 1060px)');

  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    // Close menu when a destination link is chosen (not a submenu toggle)
    nav.addEventListener('click', function (e) {
      var a = e.target.closest('a');
      if (!a) return;
      if (mq.matches && a.parentElement.classList.contains('has-drop')) return;
      nav.classList.remove('open');
      toggle.setAttribute('aria-expanded', 'false');
    });
  }

  // Mobile: parent items expand/collapse their submenu instead of navigating
  document.querySelectorAll('.has-drop > a').forEach(function (link) {
    link.setAttribute('aria-expanded', 'false');
    link.addEventListener('click', function (e) {
      if (!mq.matches) return; // desktop keeps hover + click-through to hub page
      e.preventDefault();
      var item = link.parentElement;
      var open = item.classList.toggle('open');
      link.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  });

  // --- Cookie choice ---------------------------------------------------------
  // Google Analytics loads only after "Accept". The choice is kept in this
  // browser for six months, then asked again.
  var banner = document.getElementById('cookie-banner');
  var GA_ID = banner ? banner.getAttribute('data-ga-id') : '';
  var KEY = 'hc-cookie-choice', SIX_MONTHS = 1000 * 60 * 60 * 24 * 182;
  var analyticsOn = false;

  function savedChoice() {
    try {
      var c = JSON.parse(localStorage.getItem(KEY));
      return c && Date.now() - c.at < SIX_MONTHS ? c.choice : null;
    } catch (e) { return null; }
  }
  function saveChoice(choice) {
    try { localStorage.setItem(KEY, JSON.stringify({ choice: choice, at: Date.now() })); } catch (e) {}
  }
  function startAnalytics() {
    if (analyticsOn || !/^G-/.test(GA_ID)) return;
    analyticsOn = true;
    window['ga-disable-' + GA_ID] = false;
    if (window.gtag) return; // already on the page: switched off, then on again
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag('js', new Date());
    window.gtag('config', GA_ID);
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
    document.head.appendChild(s);
  }
  function stopAnalytics() {
    analyticsOn = false;
    window['ga-disable-' + GA_ID] = true;
    // Remove cookies left by an earlier "Accept", or by the site before this banner
    var host = location.hostname.replace(/^www\./, '');
    document.cookie.split(';').forEach(function (c) {
      var name = c.split('=')[0].trim();
      if (name.indexOf('_ga') !== 0) return;
      ['', '; domain=' + host, '; domain=.' + host].forEach(function (d) {
        document.cookie = name + '=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/' + d;
      });
    });
  }
  if (banner) {
    var choice = savedChoice();
    if (choice === 'yes') { startAnalytics(); }
    else { stopAnalytics(); if (!choice) banner.hidden = false; }
    banner.addEventListener('click', function (e) {
      var b = e.target.closest('[data-cookie-choice]');
      if (!b) return;
      var picked = b.getAttribute('data-cookie-choice');
      saveChoice(picked);
      banner.hidden = true;
      if (picked === 'yes') { startAnalytics(); trackThanks(); } else { stopAnalytics(); }
    });
    document.querySelectorAll('[data-cookie-settings]').forEach(function (b) {
      b.addEventListener('click', function () {
        banner.hidden = false;
        banner.querySelector('button').focus();
      });
    });
  }

  // Google map: loads only when asked for, because Google may set cookies
  document.querySelectorAll('[data-show-map]').forEach(function (b) {
    b.addEventListener('click', function () {
      var panel = b.closest('[data-map-src]');
      var f = document.createElement('iframe');
      f.src = panel.getAttribute('data-map-src');
      f.title = 'HouseClear on Google Maps';
      f.referrerPolicy = 'strict-origin-when-cross-origin';
      f.allowFullscreen = true;
      panel.textContent = '';
      panel.appendChild(f);
    });
  });

  // --- Enquiry tracking (GA4), only with consent. No personal details sent. ---
  function track(name, params) {
    if (analyticsOn) window.gtag('event', name, params || {});
  }
  // Quote form submissions land on the thanks page: fire generate_lead there.
  var leadSent = false;
  function trackThanks() {
    if (leadSent || !analyticsOn || location.pathname.indexOf('/quote/thanks') !== 0) return;
    leadSent = true;
    track('generate_lead', { lead_source: 'quote_form' });
  }
  trackThanks();
  // Click-to-contact events (no PII)
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a');
    if (!a) return;
    var href = a.getAttribute('href') || '';
    var loc = a.className || 'inline';
    if (href.indexOf('tel:') === 0)             { track('phone_click',    { link_location: loc }); }
    else if (href.indexOf('wa.me') !== -1)      { track('whatsapp_click', { link_location: loc }); }
    else if (href.indexOf('mailto:') === 0)     { track('email_click',    { link_location: loc }); }
  });

  // Scroll-reveal: fade cards up as they enter the viewport
  if ('IntersectionObserver' in window &&
      !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    var targets = document.querySelectorAll(
      '.trust-card, .svc-card, .step-card, .review-card, .area-chips-even .area-chip');
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px' });
    targets.forEach(function (t) { t.classList.add('reveal'); io.observe(t); });
  }
})();
