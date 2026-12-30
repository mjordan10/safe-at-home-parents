#!/usr/bin/env python3
"""Writes the first draft of safeathomeparents.com into the repo folder given as argv[1]."""
import html, json, os, re, shutil, sys

OUT = sys.argv[1]
GEN = os.path.dirname(os.path.abspath(__file__))
ORIGIN = "https://safeathomeparents.com"
GTM_ID = os.environ.get("GTM_ID", "GTM-PENDING")
TODAY = "2026-12-30"
TODAY_TEXT = "Dec 30, 2026"
SITE = "Safe at Home Parents"

gtm = open(os.path.join(GEN, "gtm_block.txt")).read()
gtm = gtm.replace("GTM-WDGV22PM", GTM_ID).replace("'stem_gift_lab'", "'safe_at_home_parents'")
assert "safe_at_home_parents" in gtm

NAV = [
    ("index.html", "Home"),
    ("tools/medical-alert-cost-calculator.html", "Cost calculator"),
    ("tools/home-safety-checklist.html", "Safety checklist"),
    ("tools/scam-safe-word-plan.html", "Scam plan"),
    ("how-we-test.html", "How we test"),
    ("about.html", "About"),
]


def rel(path, target):
    depth = path.count("/")
    return "../" * depth + target


def page(path, title, desc, page_type, body, content_group=None, extra_head="", calc=None):
    content_group = content_group or page_type
    facts = {"site_name": "safe_at_home_parents", "page_language": "en", "page_type": page_type, "content_group": content_group}
    if calc:
        facts["calculator_name"] = calc
    head_gtm = re.sub(r"dataLayer\.push\(\{'site_name'[^)]*\}\);", "dataLayer.push(" + json.dumps(facts).replace('"', "'") + ");", gtm)
    assert head_gtm != gtm
    url = ORIGIN + "/" + ("" if path == "index.html" else path)
    nav = "\n".join(
        f'          <li><a href="{rel(path, h)}"{" aria-current=\"page\"" if h == path else ""}>{t}</a></li>' for h, t in NAV
    )
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "@id": ORIGIN + "/#org", "name": SITE, "url": ORIGIN + "/"},
        {"@type": "WebSite", "@id": ORIGIN + "/#website", "name": SITE, "url": ORIGIN + "/", "publisher": {"@id": ORIGIN + "/#org"}, "inLanguage": "en"},
        {"@type": "WebPage", "@id": url + "#page", "url": url, "name": title, "description": desc,
         "isPartOf": {"@id": ORIGIN + "/#website"}, "inLanguage": "en", "dateModified": TODAY}]}
    doc = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
{head_gtm}
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)} | {SITE}</title>
  <meta name="description" content="{html.escape(desc)}">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="{SITE}">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(desc)}">
  <meta property="og:url" content="{url}">
  <script type="application/ld+json">{json.dumps(ld)}</script>
  <meta name="theme-color" content="#1f5f8b">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%231f5f8b'/%3E%3Ctext x='16' y='22' font-size='15' text-anchor='middle' fill='white' font-family='Arial' font-weight='bold'%3ESH%3C/text%3E%3C/svg%3E">
  <link rel="stylesheet" href="{rel(path, 'assets/style.css')}">
  <script>document.documentElement.classList.add("js");</script>
  <script src="{rel(path, 'assets/site.js')}" defer></script>{extra_head}
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="wrap header-inner">
      <a class="logo" href="{rel(path, 'index.html')}">Safe at Home <span>Parents</span></a>
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
      <nav id="site-nav" class="site-nav" aria-label="Main">
        <ul>
{nav}
        </ul>
      </nav>
    </div>
  </header>
  <main id="main">
    <div class="wrap">
      <p class="disclosure-line">We earn a commission if you buy through some links on this site, at no extra cost to you. <a href="{rel(path, 'disclosure.html')}">How we make money</a>.</p>
{body}
    </div>
  </main>
  <footer class="site-footer">
    <div class="wrap">
      <p>This site helps families compare products and services. It is not medical, legal or financial advice. In an emergency, call 911.</p>
      <ul>
        <li><a href="{rel(path, 'how-we-test.html')}">How we test</a></li>
        <li><a href="{rel(path, 'about.html')}">About and editorial policy</a></li>
        <li><a href="{rel(path, 'disclosure.html')}">Disclosure</a></li>
        <li><a href="{rel(path, 'privacy.html')}">Privacy</a></li>
      </ul>
      <p>&copy; <span data-year>2026</span> {SITE}. Product names and trademarks belong to their owners.</p>
    </div>
  </footer>
  <script src="{rel(path, 'assets/analytics.js')}" defer></script>
</body>
</html>
"""
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w").write(doc)
    return path


pages = []

# ---------------- Home ----------------
pages.append(page("index.html", "Help your parent stay safe at home",
    "Free tools and plain-English guides for adult children helping a parent stay safe at home: medical alert costs, a room-by-room safety checklist and a family scam plan.",
    "home", f"""      <h1>Help your parent stay safe at home</h1>
      <p class="lede">Free tools and plain-English guides for adult children who want a parent to keep living at home, safely. Start with one of the three tools below.</p>

      <section aria-labelledby="tools-heading">
        <h2 id="tools-heading">Start here</h2>
        <ul class="card-grid">
          <li class="guide-card">
            <span class="age-tag">Tool</span>
            <h3><a href="tools/medical-alert-cost-calculator.html">Medical alert cost calculator</a></h3>
            <p>Compare up to three plans by their real cost: equipment, monthly fees and add-ons, over the months you expect to use them.</p>
          </li>
          <li class="guide-card">
            <span class="age-tag">Printable</span>
            <h3><a href="tools/home-safety-checklist.html">Home safety checklist, room by room</a></h3>
            <p>The fall-risk checks from the CDC's home checklist, set out room by room, to tick off with your parent and print.</p>
          </li>
          <li class="guide-card">
            <span class="age-tag">Printable</span>
            <h3><a href="tools/scam-safe-word-plan.html">Family scam safe-word plan</a></h3>
            <p>A five-minute plan your family can agree on so a fake emergency call can't rush your parent into sending money.</p>
          </li>
        </ul>
      </section>

      <section aria-labelledby="coming-heading">
        <h2 id="coming-heading">Guides on the way</h2>
        <p>These guides are on the way. Each medical alert guide will include our own test results:</p>
        <ul>
          <li>Best medical alert systems, tested</li>
          <li>Medical alerts with no long-term contract</li>
          <li>Fall detection: how well it works</li>
          <li>Stairlift costs, and what to ask before a home visit</li>
          <li>Identity and scam protection for elderly parents</li>
          <li>How to make a bathroom safe for an elderly parent</li>
        </ul>
        <p>Read <a href="how-we-test.html">how we test</a> to see what we measure.</p>
      </section>"""))

# ---------------- Calculator ----------------
plan_fields = [
    ("equip", "Equipment price (one time)", "$"),
    ("setup", "Activation or setup fee (one time)", "$"),
    ("ship", "Shipping (one time)", "$"),
    ("monthly", "Monthly monitoring fee", "$ / month"),
    ("fall", "Fall detection add-on", "$ / month"),
    ("other", "Other monthly add-ons", "$ / month"),
]
examples = [
    {"name": "Plan A (example)", "equip": 0, "setup": 0, "ship": 0, "monthly": 35, "fall": 10, "other": 0},
    {"name": "Plan B (example)", "equip": 150, "setup": 0, "ship": 15, "monthly": 25, "fall": 8, "other": 0},
    {"name": "Plan C", "equip": "", "setup": "", "ship": "", "monthly": "", "fall": "", "other": ""},
]
cols = []
for i, ex in enumerate(examples, 1):
    rows = [f'          <label>Plan name <input type="text" name="name{i}" value="{ex["name"]}" maxlength="40"></label>']
    for key, label, unit in plan_fields:
        rows.append(f'          <label>{label} <span class="unit">{unit}</span> <input type="number" inputmode="decimal" min="0" step="0.01" name="{key}{i}" value="{ex[key]}"></label>')
    cols.append(f'        <fieldset class="plan">\n          <legend>Plan {i}</legend>\n' + "\n".join(rows) + "\n        </fieldset>")
calc_body = f"""      <h1>Medical alert cost calculator</h1>
      <p class="lede">Monthly prices hide the real cost. Enter each plan's prices from the company's own page and see what you'd pay over the months you expect to use it.</p>
      <p class="meta-line">The first two plans hold example numbers, not any company's price. Replace them with real ones. Nothing you type leaves this page.</p>

      <form class="calc" id="calc-form" novalidate>
        <label class="months">How many months do you expect to use it? <input type="number" inputmode="numeric" min="1" max="120" step="1" name="months" value="36"></label>
        <div class="plans">
{chr(10).join(cols)}
        </div>
        <button type="submit">Compare plans</button>
      </form>

      <section data-results aria-live="polite" aria-labelledby="results-h">
        <h2 id="results-h">What each plan costs</h2>
        <div class="table-wrap"><table>
          <thead><tr><th scope="col">Plan</th><th scope="col">Up front</th><th scope="col">Per month</th><th scope="col">First year</th><th scope="col">Whole period</th><th scope="col">Average per month</th></tr></thead>
          <tbody id="results-body"><tr><td colspan="6">Enter prices above.</td></tr></tbody>
        </table></div>
        <p id="results-note" class="meta-line"></p>
      </section>

      <section aria-labelledby="ask-h">
        <h2 id="ask-h">Ask each company before you buy</h2>
        <ul>
          <li>Is there a contract, and what does it cost to cancel early?</li>
          <li>Do I own the device, or do I have to send it back when we cancel?</li>
          <li>Is fall detection included or an extra monthly fee?</li>
          <li>Does the price go up after an introductory period?</li>
          <li>Is there a fee to replace a lost or broken button?</li>
        </ul>
        <p>Some Medicare Advantage plans and long-term care policies cover part of the cost. Ask your parent's plan directly. We don't sell or compare insurance plans.</p>
      </section>
"""
calc_js = """
  <script>
  (function () {
    'use strict';
    function num(f, n) { var v = parseFloat(f.elements[n] && f.elements[n].value); return isFinite(v) && v >= 0 ? v : 0; }
    function has(f, i) { return ['equip','setup','ship','monthly','fall','other'].some(function (k) { return (f.elements[k + i].value || '') !== ''; }); }
    function money(v) { return '$' + v.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 }); }
    function cell(t) { var td = document.createElement('td'); td.textContent = t; return td; }
    function run() {
      var f = document.getElementById('calc-form');
      var months = Math.round(num(f, 'months'));
      var body = document.getElementById('results-body');
      var note = document.getElementById('results-note');
      body.textContent = '';
      if (months < 1 || months > 120) { var tr0 = document.createElement('tr'); var td0 = cell('Enter between 1 and 120 months.'); td0.colSpan = 6; td0.className = 'error'; tr0.appendChild(td0); body.appendChild(tr0); return; }
      var rows = [];
      for (var i = 1; i <= 3; i++) {
        if (!has(f, i)) continue;
        var up = num(f, 'equip' + i) + num(f, 'setup' + i) + num(f, 'ship' + i);
        var mo = num(f, 'monthly' + i) + num(f, 'fall' + i) + num(f, 'other' + i);
        var total = up + mo * months;
        rows.push({ name: (f.elements['name' + i].value || 'Plan ' + i).slice(0, 40), up: up, mo: mo, year: up + mo * Math.min(12, months), total: total, avg: total / months });
      }
      if (!rows.length) { var tr1 = document.createElement('tr'); var td1 = cell('Enter prices above.'); td1.colSpan = 6; tr1.appendChild(td1); body.appendChild(tr1); note.textContent = ''; return; }
      var low = Math.min.apply(null, rows.map(function (r) { return r.total; }));
      rows.forEach(function (r) {
        var tr = document.createElement('tr');
        if (rows.length > 1 && r.total === low) tr.className = 'best';
        [r.name, money(r.up), money(r.mo), money(r.year), money(r.total), money(r.avg)].forEach(function (t) { tr.appendChild(cell(t)); });
        body.appendChild(tr);
      });
      note.textContent = 'Over ' + months + ' months. ' + (rows.length > 1 ? 'The highlighted row costs least over that period. ' : '') + 'Early cancellation fees and price increases are not included.';
    }
    document.addEventListener('DOMContentLoaded', function () {
      var f = document.getElementById('calc-form');
      f.addEventListener('input', run);
      f.addEventListener('submit', function (e) { e.preventDefault(); run(); });
      run();
    });
  })();
  </script>"""
pages.append(page("tools/medical-alert-cost-calculator.html", "Medical alert cost calculator: compare the real cost of plans",
    "Compare up to three medical alert plans by what they really cost: equipment, monthly monitoring, fall detection and add-ons over the months you'll use them.",
    "calculator", calc_body, content_group="tools", extra_head=calc_js, calc="medical_alert_cost"))

# ---------------- Checklist ----------------
CDC = "https://www.cdc.gov/steadi/pdf/steadi-brochure-checkforsafety-508.pdf"
checklist = [
    ("Stairs and steps, inside and outside", [
        ("Nothing left on the stairs", "Keep papers, shoes, books and other things off the stairs."),
        ("No broken or uneven steps", "Fix loose or uneven steps."),
        ("A light and switch at the top and bottom", "Have an electrician add a light and a switch at both ends. Glowing switches help."),
        ("Stairway bulbs working", "Replace any burned-out bulb."),
        ("Carpet on the steps is firmly attached", "Attach it to every step, or take it up and add non-slip rubber treads."),
        ("Handrails on both sides, the whole length", "Fix loose rails, and add one to the side that has none."),
    ]),
    ("Floors", [
        ("A clear path through every room", "Move furniture so your parent doesn't have to walk around it."),
        ("No loose throw rugs", "Take them out, or hold them down with double-sided tape or a non-slip backing."),
        ("Nothing on the floor to trip on", "Pick up papers, shoes and boxes."),
        ("No cords across walkways", "Coil or tape cords to the wall, or have an outlet added."),
    ]),
    ("Kitchen", [
        ("Everyday things within easy reach", "Move them to lower shelves, about waist height."),
        ("A sturdy step stool with a bar to hold", "Never use a chair as a step stool."),
    ]),
    ("Bedroom", [
        ("A lamp within reach of the bed", "Put a lamp close to the bed where it's easy to reach."),
        ("A lit path from bed to bathroom", "Add night lights; some turn on by themselves when it gets dark."),
    ]),
    ("Bathroom", [
        ("Non-slip tub or shower floor", "Add a non-slip rubber mat or self-stick strips."),
        ("Grab bars by the tub and toilet", "Install grab bars inside and next to the tub, and next to the toilet."),
    ]),
]
sections = []
n = 0
for room, items in checklist:
    lis = []
    for check, fix in items:
        n += 1
        lis.append(f'            <li><label><input type="checkbox" name="c{n}"> <strong>{check}.</strong> <span class="fix">If not: {fix}</span></label></li>')
    sections.append(f'        <fieldset class="room">\n          <legend>{room}</legend>\n          <ul class="checks">\n' + "\n".join(lis) + "\n          </ul>\n        </fieldset>")
check_body = f"""      <h1>Home safety checklist, room by room</h1>
      <p class="lede">Walk through your parent's home together and tick each check that's already true. What's left is your to-do list. Print it when you're done.</p>
      <p class="meta-line">The checks come from the CDC's <a href="{CDC}" rel="noopener">Check for Safety</a> home fall prevention checklist, read {TODAY_TEXT}, reworded for families. Your ticks stay in this browser only.</p>

      <form class="checklist" id="checklist">
{chr(10).join(sections)}
      </form>
      <p class="no-print"><button type="button" id="print-list" data-checklist="home_safety">Print this checklist</button> <button type="button" id="clear-list">Clear my ticks</button></p>

      <section aria-labelledby="next-h">
        <h2 id="next-h">After the walk-through</h2>
        <ul>
          <li>Ask your parent's doctor about a falls check. The CDC suggests asking about medicines that cause dizziness, and having eyes checked once a year.</li>
          <li>If your parent lives alone, think about how they'd get help after a fall. Our <a href="medical-alert-cost-calculator.html">medical alert cost calculator</a> compares plans.</li>
        </ul>
      </section>

      <section class="sources" aria-labelledby="sources-h">
        <h2 id="sources-h">Sources</h2>
        <ol><li><a href="{CDC}" rel="noopener">CDC STEADI: Check for Safety, a home fall prevention checklist for older adults</a> (read {TODAY_TEXT})</li></ol>
      </section>
"""
check_js = """
  <script>
  (function () {
    'use strict';
    var KEY = 'sahp_checklist';
    document.addEventListener('DOMContentLoaded', function () {
      var f = document.getElementById('checklist');
      var saved = {};
      try { saved = JSON.parse(localStorage.getItem(KEY) || '{}'); } catch (e) {}
      Array.prototype.forEach.call(f.querySelectorAll('input[type=checkbox]'), function (c) { c.checked = !!saved[c.name]; });
      f.addEventListener('change', function () {
        var o = {};
        Array.prototype.forEach.call(f.querySelectorAll('input[type=checkbox]'), function (c) { if (c.checked) o[c.name] = 1; });
        try { localStorage.setItem(KEY, JSON.stringify(o)); } catch (e) {}
      });
      document.getElementById('print-list').addEventListener('click', function () { window.print(); });
      document.getElementById('clear-list').addEventListener('click', function () {
        Array.prototype.forEach.call(f.querySelectorAll('input[type=checkbox]'), function (c) { c.checked = false; });
        try { localStorage.removeItem(KEY); } catch (e) {}
      });
    });
  })();
  </script>"""
pages.append(page("tools/home-safety-checklist.html", "Home safety checklist for elderly parents, room by room",
    "A printable, room-by-room home safety checklist for elderly parents, based on the CDC's fall prevention checklist: stairs, floors, kitchen, bedroom and bathroom.",
    "checklist", check_body, content_group="tools", extra_head=check_js))

# ---------------- Scam plan ----------------
FTC = "https://consumer.ftc.gov/articles/scammers-use-fake-emergencies-steal-your-money"
FTC_AI = "https://consumer.ftc.gov/consumer-alerts/2023/03/scammers-use-ai-enhance-their-family-emergency-schemes"
scam_body = f"""      <h1>Family scam safe-word plan</h1>
      <p class="lede">Scammers call pretending to be a grandchild or child in trouble, sometimes with a voice copied by AI. A plan your family agrees on ahead of time gives your parent a reason to slow down.</p>
      <p class="meta-line">Based on the FTC's advice on <a href="{FTC}" rel="noopener">fake emergency scams</a> and <a href="{FTC_AI}" rel="noopener">AI voice cloning</a>, read {TODAY_TEXT}.</p>

      <section aria-labelledby="signs-h">
        <h2 id="signs-h">What these calls sound like</h2>
        <ul>
          <li>Someone you love is in trouble and needs money right now.</li>
          <li>You're the only one who can help, and you must keep it secret.</li>
          <li>A "lawyer", "police officer" or "doctor" may come on the line.</li>
          <li>They want a wire transfer, cryptocurrency, a payment app or gift card numbers, because those are hard to get back.</li>
        </ul>
      </section>

      <section aria-labelledby="plan-h">
        <h2 id="plan-h">The plan, in five steps</h2>
        <ol>
          <li><strong>Pick a family safe word.</strong> Choose something no one could guess from social media, and say it out loud together. Don't text or post it.</li>
          <li><strong>Agree on the rule.</strong> If anyone calls asking for money in a hurry, your parent asks for the safe word. No word, no money.</li>
          <li><strong>Hang up and call back.</strong> Your parent calls the person on a number they already have, not one the caller gives.</li>
          <li><strong>Call one more person.</strong> Your parent checks with another family member, even if the caller said to keep it secret.</li>
          <li><strong>Know where to report it.</strong> Report scam calls at ReportFraud.ftc.gov and to your state attorney general.</li>
        </ol>
      </section>

      <section class="print-card" aria-labelledby="card-h">
        <h2 id="card-h">Card for next to the phone</h2>
        <p>Print this and fill it in by hand. Write the safe word only if the card stays somewhere private.</p>
        <div class="card-box">
          <p><strong>Before you send money to anyone who calls:</strong></p>
          <ol>
            <li>Ask for our family word.</li>
            <li>Hang up. Call them back on the number below.</li>
            <li>Call one more of us.</li>
          </ol>
          <p>Call back: ______________________ at ______________________</p>
          <p>Also call: ______________________ at ______________________</p>
          <p>Never pay with gift cards, wire transfers or crypto.</p>
        </div>
        <p class="no-print"><button type="button" id="print-card" data-checklist="scam_plan">Print the card</button></p>
      </section>

      <section class="sources" aria-labelledby="sources-h">
        <h2 id="sources-h">Sources</h2>
        <ol>
          <li><a href="{FTC}" rel="noopener">FTC: Scammers use fake emergencies to steal your money</a> (read {TODAY_TEXT})</li>
          <li><a href="{FTC_AI}" rel="noopener">FTC: Scammers use AI to enhance their family emergency schemes</a> (read {TODAY_TEXT})</li>
        </ol>
      </section>
"""
scam_js = """
  <script>document.addEventListener('DOMContentLoaded', function () { document.getElementById('print-card').addEventListener('click', function () { window.print(); }); });</script>"""
pages.append(page("tools/scam-safe-word-plan.html", "Family scam safe-word plan for elderly parents",
    "A five-step family plan and a printable phone card to protect an elderly parent from fake emergency and AI voice-clone scam calls, based on FTC advice.",
    "checklist", scam_body, content_group="tools", extra_head=scam_js))

# ---------------- How we test ----------------
pages.append(page("how-we-test.html", "How we test medical alerts and home safety products",
    "How Safe at Home Parents buys, tests and scores medical alert systems and home safety products, and what we don't do.",
    "trust", """      <h1>How we test</h1>
      <p class="lede">We buy the devices ourselves, test them at home, and publish our own numbers with the date we tested. No company pays for a place on a list.</p>
      <p class="meta-line">Status: our first round of medical alert testing hasn't started yet. This page will show the devices, dates and photos once it does.</p>

      <h2>What we measure on medical alerts</h2>
      <ul>
        <li><strong>Monitoring response time:</strong> seconds from pressing the button to a person answering, timed several times at different hours.</li>
        <li><strong>Fall detection:</strong> how often the device flags a simulated fall onto a crash mat, at set heights and directions, and how often it flags normal movement by mistake.</li>
        <li><strong>Range:</strong> how far from the base station a home unit still connects, inside and in the yard.</li>
        <li><strong>Battery:</strong> how long a mobile unit lasts between charges in normal use.</li>
        <li><strong>Setup:</strong> how long it takes an older adult to set up with the printed instructions alone.</li>
        <li><strong>Cost and contract:</strong> the full cost over three years, cancellation terms and who owns the device, checked against the company's own pages.</li>
      </ul>

      <h2>What we don't do</h2>
      <ul>
        <li>We don't make health claims. A device can call for help; it can't prevent a fall.</li>
        <li>We don't publish made-up reviews, testimonials or ratings.</li>
        <li>We don't rank a product higher because it pays us more.</li>
        <li>We don't sell or compare Medicare or insurance plans.</li>
      </ul>

      <h2>Review</h2>
      <p>Pages about safety will be reviewed by a credentialed professional, such as an occupational therapist, before they're published. Their name, credential and review date will appear on each page they review.</p>"""))

# ---------------- About ----------------
pages.append(page("about.html", "About us, our editorial policy and how we make money",
    "Who writes Safe at Home Parents, how we choose what to recommend, how we use sources and AI, and how the site earns money.",
    "trust", """      <h1>About Safe at Home Parents</h1>
      <p class="lede">We help adult children set up a parent's home so they can keep living there safely, with tested products, real prices and plain words.</p>

      <h2>Who writes this site</h2>
      <p><strong>Michael Jordan, founder.</strong> I'm a tech entrepreneur. After researching products for my own parents, I decided to put what I learned in one place, to help other families care for their aging parents with confidence.</p>
      <p>I'm not a doctor, nurse or care professional. That's why our safety pages go to a credentialed reviewer before they're published, and why every page links to the public health sources it relies on.</p>

      <h2>Editorial policy</h2>
      <ul>
        <li>Every fact about a product comes from the company's own page or our own test, with the date we checked it.</li>
        <li>Safety advice follows public health sources such as the CDC, the National Institute on Aging and the FTC, linked where we use them.</li>
        <li>Safety pages are reviewed by a credentialed professional before they go up, and show who reviewed them and when.</li>
        <li>We fix mistakes as soon as we find them and note the date on the page.</li>
        <li>We use AI tools to help draft and check pages. A person reads, edits and fact-checks every page before it's published.</li>
      </ul>

      <h2>How we make money</h2>
      <p>Some links on this site are affiliate links. If you buy through one, we may earn a commission at no extra cost to you. That never decides what we recommend, and each page says so near its links. Read the full <a href="disclosure.html">disclosure</a>.</p>

      <h2>What this site isn't</h2>
      <p>We're not doctors, lawyers or financial advisers, and nothing here is medical advice. For questions about your parent's health, talk to their doctor. For local help, the <a href="https://eldercare.acl.gov/" rel="noopener">Eldercare Locator</a> connects you with your Area Agency on Aging.</p>"""))

# ---------------- Disclosure ----------------
pages.append(page("disclosure.html", "Affiliate disclosure",
    "How Safe at Home Parents earns money through affiliate links, and how that does and doesn't affect what we recommend.",
    "trust", """      <h1>Affiliate disclosure</h1>
      <p class="lede">We earn a commission if you buy through some links on this site, at no extra cost to you.</p>
      <ul>
        <li>Links that earn us money are marked with a note beside them on each page.</li>
        <li>Companies can't pay to be included or to move up a list.</li>
        <li>If a company gives us a product to test, the review says so.</li>
        <li>As an Amazon Associate we earn from qualifying purchases, once we join that program.</li>
      </ul>
      <p>Questions about how we make money? Contact us at the address on the <a href="about.html">About</a> page.</p>"""))

# ---------------- Privacy ----------------
pages.append(page("privacy.html", "Privacy policy",
    "What Safe at Home Parents collects when you visit, what it never collects, and how to turn analytics off.",
    "trust", """      <h1>Privacy policy</h1>
      <p class="lede">We count visits so we know which pages help. We never collect anything about your parent's health.</p>
      <h2>What we collect</h2>
      <ul>
        <li>Google Analytics counts page views and clicks, such as which link was clicked and how far a page was read. In the EU, UK and Switzerland it waits for your yes.</li>
        <li>What you type into our tools stays on your device. The checklist saves your ticks in your own browser only.</li>
        <li>We don't use advertising cookies.</li>
      </ul>
      <h2>What we never collect</h2>
      <ul>
        <li>Health conditions, medicines or anything about your parent's health.</li>
        <li>Your family safe word. The scam card is printed and filled in by hand.</li>
      </ul>
      <h2>Your choices</h2>
      <p id="ga-choice-msg">You can turn analytics off for this browser at any time.</p>
      <p><button type="button" data-ga-choice="denied">Turn analytics off</button> <button type="button" data-ga-choice="granted">Turn analytics on</button></p>"""))

# ---------------- 404 ----------------
pages.append(page("404.html", "Page not found", "This page doesn't exist on Safe at Home Parents.", "error",
    """      <h1>We can't find that page</h1>
      <p>Try the <a href="index.html">home page</a> or one of our tools.</p>"""))

# ---------------- Assets ----------------
os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
css = open(os.path.join(GEN, "style.css")).read()
css = css.replace("/* STEM Gift Lab: one stylesheet", "/* Safe at Home Parents: one stylesheet")
css = css.replace("--accent: #0b6e6e;", "--accent: #1f5f8b;").replace("--accent-dark: #084f4f;", "--accent-dark: #153f5d;").replace("--accent-soft: #e3f2f1;", "--accent-soft: #e4eef6;")
css = css.replace("--accent: #5cc8c3;", "--accent: #7fb8e0;").replace("--accent-dark: #8fdcd8;", "--accent-dark: #a9d0ec;").replace("--accent-soft: #17302f;", "--accent-soft: #172736;")
css += """
/* Safe at Home Parents additions */
.disclosure-line { font-size: 0.9rem; color: var(--muted); margin: 1rem 0 0; }
.calc .plans { display: grid; grid-template-columns: repeat(auto-fit, minmax(15rem, 1fr)); gap: 1rem; margin: 1rem 0; }
.calc fieldset, .checklist fieldset { border: 1px solid var(--border); border-radius: var(--radius); background: var(--surface); padding: 0.75rem 1rem 1rem; margin: 0 0 1rem; }
.calc legend, .checklist legend { font-weight: 700; padding: 0 0.3rem; }
.calc label { display: block; margin: 0.5rem 0; font-size: 0.95rem; }
.calc label input { display: block; width: 100%; font: inherit; padding: 0.4rem 0.5rem; border: 1px solid var(--border); border-radius: 8px; background: var(--bg); color: var(--text); margin-top: 0.2rem; }
.calc .months input { max-width: 8rem; }
.calc .unit { color: var(--muted); font-size: 0.85rem; }
.calc button, .no-print button, .print-card button, #main button { font: inherit; background: var(--accent); color: #fff; border: 0; border-radius: 8px; padding: 0.55rem 1.1rem; cursor: pointer; }
#main button:hover { background: var(--accent-dark); }
[data-results] table { width: 100%; border-collapse: collapse; }
[data-results] th, [data-results] td { text-align: left; padding: 0.45rem 0.6rem; border-bottom: 1px solid var(--border); }
[data-results] tr.best td { background: var(--accent-soft); font-weight: 700; }
.checks { list-style: none; padding: 0; margin: 0; }
.checks li { padding: 0.45rem 0; border-bottom: 1px solid var(--border); }
.checks li:last-child { border-bottom: 0; }
.checks .fix { display: block; color: var(--muted); font-size: 0.92rem; margin-left: 1.6rem; }
.card-box { border: 2px dashed var(--accent); border-radius: var(--radius); padding: 1rem 1.25rem; max-width: 34rem; background: var(--surface); }
@media print {
  .site-header, .site-footer, .draft-banner, .disclosure-line, .no-print, .skip-link, .lede + .meta-line, [aria-labelledby="next-h"], [aria-labelledby="signs-h"], [aria-labelledby="plan-h"], .sources { display: none !important; }
  body { background: #fff; color: #000; }
}
"""
open(os.path.join(OUT, "assets/style.css"), "w").write(css)

js = open(os.path.join(GEN, "site.js")).read().replace("// STEM Gift Lab:", "// Safe at Home Parents:")
open(os.path.join(OUT, "assets/site.js"), "w").write(js)

a = open(os.path.join(GEN, "analytics.js")).read()
a = a.replace(" * Shared by Vesting Math, STEM Gift Lab and AI Stack Review (same file in each repo; edit all three together).",
              " * Copied from the shared Vesting Math / STEM Gift Lab / AI Stack Review file, plus checklist_print.")
a = a.replace("'article_complete', 'faq_open'];", "'article_complete', 'faq_open', 'checklist_print'];", 1)
a = re.sub(r"var PRODUCTS = \[[\s\S]*?\];", "var PRODUCTS = [\n    // [host, path start, name] for each affiliate program once approved.\n  ];", a, count=1)
a = a.replace("  // ---------- Reading: scroll depth", """  // ---------- Printables (checklist and scam card) ----------
  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('[data-checklist]');
    if (b) send('checklist_print', { calculator_name: b.getAttribute('data-checklist'), link_location: area(b) });
  }, true);

  // ---------- Reading: scroll depth""", 1)
assert "checklist_print'" in a and "send('checklist_print'" in a
open(os.path.join(OUT, "assets/analytics.js"), "w").write(a)

os.makedirs(os.path.join(OUT, "scripts"), exist_ok=True)
shutil.copy(os.path.join(GEN, "make-gtm-container.cjs"), os.path.join(OUT, "scripts/make-gtm-container.cjs"))

# ---------------- Root files ----------------
open(os.path.join(OUT, "CNAME"), "w").write("safeathomeparents.com\n")
open(os.path.join(OUT, "robots.txt"), "w").write("User-agent: *\nAllow: /\nDisallow: /scripts/\n\nSitemap: https://safeathomeparents.com/sitemap.xml\n")
urls = [ORIGIN + "/" + ("" if p == "index.html" else p) for p in pages if p != "404.html"]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n"
open(os.path.join(OUT, "sitemap.xml"), "w").write(sm)
print("\n".join(pages))
