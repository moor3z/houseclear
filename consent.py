"""Cookie choice banner and click-to-load map.

Nothing that sets a non-essential cookie loads until the visitor asks for it:
  - Google Analytics: only after "Accept" (site.js reads data-ga-id)
  - Google map: only after the visitor presses "Show the map"
Reject and Accept share one style on purpose, so neither is favoured.
"""


def cookie_banner(ga_id):
    return f"""<section class="cookie-banner" id="cookie-banner" aria-label="Cookie choice" data-ga-id="{ga_id}" hidden>
  <p><strong>Can we use analytics cookies?</strong> They help us see which pages are useful. The site works the same either way. <a href="/privacy/#cookies">Cookie details</a></p>
  <div class="cookie-actions">
    <button type="button" class="cookie-btn" data-cookie-choice="no">Reject</button>
    <button type="button" class="cookie-btn" data-cookie-choice="yes">Accept</button>
  </div>
</section>"""


def cookie_settings_button():
    """Footer control that reopens the banner, so a choice can be changed."""
    return '<button type="button" class="footer-link-btn" data-cookie-settings>Cookie settings</button>'


def map_panel(embed_url):
    return f"""<div class="map-panel" data-map-src="{embed_url}">
  <div class="map-ask"><p>The map comes from Google, which may set its own cookies.</p>
  <button type="button" class="btn btn-ghost" data-show-map>Show the map</button></div>
</div>"""
