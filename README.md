# Safe at Home Parents (safeathomeparents.com)

Draft static site for adult children keeping a parent safe at home. Private repo; nothing is live.

**Status: draft.** Every page has `<meta name="robots" content="noindex">`, robots.txt blocks all crawlers, and a draft banner shows on every page. GitHub Pages is off and the domain's DNS is not pointed here yet.

## Layout

```
index.html                                   Home: the three tools and the guides on the way
tools/medical-alert-cost-calculator.html     Compare up to 3 plans: up front, monthly, first year, whole period
tools/home-safety-checklist.html             CDC Check for Safety items, room by room; ticks saved in the browser only; print
tools/scam-safe-word-plan.html               FTC-based 5-step plan and a printable phone card (filled in by hand)
how-we-test.html                             Test method (tests not started yet)
about.html                                   Author (AUTHOR_NAME placeholder), editorial policy, how we make money
disclosure.html, privacy.html, 404.html
assets/style.css, assets/site.js, assets/analytics.js
scripts/make-gtm-container.cjs               Writes the Tag Manager import file from analytics.js
```

Plain HTML, CSS and vanilla JS, no build step. Copied from the STEM Gift Lab setup.

## Content rules (health and safety)

- No health claims. Say what a device does and what our test found, never that it prevents falls or saves lives.
- Every product fact comes from the company's own page or our own test, with the date read.
- Safety advice follows CDC, NIA and FTC sources, linked where used.
- Affiliate disclosure line at the top of every page and beside buy buttons.
- No made-up reviews, testimonials, ratings, author names or credentials.
- Tools never ask for or send a parent's health conditions or medicines. No ad pixels on tool pages.
- No Medicare or insurance plan marketing.

## Analytics

Each page head pushes `site_name` `safe_at_home_parents`, `page_type`, `content_group`, `page_language` (and `calculator_name` on the calculator) and loads Tag Manager container GTM-KS2CQW62 (GTM account "Whewbiks"), which sends to GA4 G-5B6951WJWD (property "safeathomeparents.com" in the Whewbiks GA account). `?notrack=1` turns tracking off for a browser; automated browsers are never counted.

`assets/analytics.js` is the shared file from Vesting Math / STEM Gift Lab / AI Stack Review, plus one event: `checklist_print` (`calculator_name` = `home_safety` or `scam_plan`). It never sends what a visitor types.

Planned key events: `affiliate_click`, `generate_lead`, `calculator_result`.

Make the GTM import file: `node scripts/make-gtm-container.cjs safeathomeparents.com G-XXXXXXX assets/analytics.js gtm-container.json`, then in Tag Manager use Admin > Import container (Merge) and publish.

## Find what still needs the owner

```
grep -rn "AUTHOR_NAME\|GTM-PENDING\|noindex\|owner-input" --include=*.html .
```
