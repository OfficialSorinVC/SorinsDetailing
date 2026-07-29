#!/usr/bin/env python3
"""Generates all pages for Sorin's Premier Detailing. Run: python3 build.py"""
import json, datetime

DOMAIN = "https://sorinsdetailing.com"
PHONE = "(773) 355-0592"
PHONE_TEL = "+17733550592"
EMAIL = "Contact@SorinsDetailing.com"
SOCIAL = "@SorinsDetailing"

AREAS = [
    "Jefferson Park","Portage Park","Norwood Park","Edison Park","Irving Park","Avondale",
    "Logan Square","Wicker Park","Bucktown","Lincoln Park","Lakeview","River North",
    "Park Ridge","Niles","Skokie","Evanston","Des Plaines","Elmwood Park",
    "Oak Park","Harwood Heights","Morton Grove","Glenview","Arlington Heights","Schaumburg",
]

GSAP = """<script defer src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
<script defer src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>
<script defer src="js/main.js"></script>"""

BIZ_SCHEMA = {
    "@context": "https://schema.org",
    "@type": ["LocalBusiness", "AutoWash"],
    "@id": DOMAIN + "/#business",
    "name": "Sorin's Premier Detailing",
    "description": "Mobile auto detailing and paint correction serving all of Chicagoland. Premium hand washes, clay and seal packages, interior extraction, and multi-stage paint correction.",
    "url": DOMAIN,
    "telephone": PHONE_TEL,
    "email": EMAIL,
    "image": DOMAIN + "/assets/img/logo.png",
    "logo": DOMAIN + "/assets/img/logo.png",
    "priceRange": "$150 - $350+",
    "areaServed": [{"@type": "City", "name": "Chicago"}] + [{"@type": "Place", "name": a + ", IL"} for a in AREAS if a not in ("Jefferson Park","Portage Park","Norwood Park","Edison Park","Irving Park","Avondale","Logan Square","Wicker Park","Bucktown","Lincoln Park","Lakeview","River North")],
    "openingHoursSpecification": [{
        "@type": "OpeningHoursSpecification",
        "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"],
        "opens": "08:00", "closes": "18:00"
    }],
    "sameAs": [
        "https://www.instagram.com/SorinsDetailing",
        "https://www.tiktok.com/@SorinsDetailing",
        "https://www.facebook.com/SorinsDetailing"
    ]
}

def head(title, desc, path, extra_schema=None):
    schemas = [BIZ_SCHEMA] + (extra_schema or [])
    schema_tags = "\n".join(
        f'<script type="application/ld+json">{json.dumps(s, separators=(",", ":"))}</script>' for s in schemas
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{DOMAIN}/{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Sorin's Premier Detailing">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{DOMAIN}/{path}">
<meta property="og:image" content="{DOMAIN}/assets/img/logo.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{DOMAIN}/assets/img/logo.png">
<meta name="theme-color" content="#0b0b0d">
<link rel="icon" type="image/webp" href="assets/img/logo-160.webp">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Barlow:wght@400;600;700&family=Barlow+Condensed:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/main.css">
{schema_tags}
</head>
<body>"""

def header(active):
    def cur(p): return ' aria-current="page"' if p == active else ''
    return f"""
<header class="site-header">
  <div class="header-inner">
    <a class="brand" href="index.html" aria-label="Sorin's Premier Detailing home">
      <img src="assets/img/logo-160.webp" alt="Sorin's Premier Detailing logo" width="52" height="77">
      <span class="brand-name">Sorin's<small>Premier Detailing</small></span>
    </a>
    <nav class="nav" aria-label="Main navigation">
      <a href="index.html"{cur('index')}>Home</a>
      <a href="packages.html"{cur('packages')}>Packages</a>
      <a href="paint-correction.html"{cur('pc')}>Paint Correction</a>
      <a href="gallery.html"{cur('gallery')}>Gallery</a>
      <a href="about.html"{cur('about')}>About</a>
      <a href="contact.html"{cur('contact')}>Contact</a>
    </nav>
    <div class="header-cta">
      <a class="header-phone" href="tel:{PHONE_TEL}"><span>✆</span> {PHONE}</a>
      <a class="btn btn-red" href="contact.html">Book Now</a>
      <button class="nav-toggle" aria-label="Toggle menu" aria-expanded="false">
        <span></span><span></span><span></span>
      </button>
    </div>
  </div>
</header>"""

def footer():
    return f"""
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div class="footer-brand">
        <img src="assets/img/logo-480.webp" alt="Sorin's Premier Detailing" width="60" height="89">
        <p>Premium mobile auto detailing and paint correction, serving every corner of Chicagoland.</p>
      </div>
      <div>
        <h4>Services</h4>
        <a href="packages.html#entry">Entry Detail — $150</a>
        <a href="packages.html#clay-seal">Clay &amp; Seal — $250</a>
        <a href="packages.html#exclusive">Exclusive Detail — $350</a>
        <a href="paint-correction.html">Paint Correction</a>
      </div>
      <div>
        <h4>Company</h4>
        <a href="gallery.html">Our Work</a>
        <a href="about.html">About Sorin's</a>
        <a href="contact.html">Book a Detail</a>
      </div>
      <div>
        <h4>Contact</h4>
        <a href="tel:{PHONE_TEL}">{PHONE}</a>
        <a href="mailto:{EMAIL}">{EMAIL}</a>
        <a href="contact.html">Mon–Sat · 8AM–6PM</a>
        <a href="contact.html">Serving All Chicagoland</a>
      </div>
    </div>
    <div class="footer-bottom">
      <p>© <span id="year"></span> Sorin's Premier Detailing. All rights reserved.</p>
      <div class="socials">
        <a href="https://www.instagram.com/SorinsDetailing" rel="noopener" target="_blank">Instagram</a>
        <a href="https://www.tiktok.com/@SorinsDetailing" rel="noopener" target="_blank">TikTok</a>
        <a href="https://www.facebook.com/SorinsDetailing" rel="noopener" target="_blank">Facebook</a>
      </div>
    </div>
  </div>
</footer>
{GSAP}
</body>
</html>"""

# ---------------- package data ----------------
ENTRY = ["Foam bath (pre-soak)","3-bucket wash","Wheels deep clean","Air blow & towel dry",
         "Tire dressing (non-sling)","Windows cleaned","Interior blowout","Full deep vacuum",
         "Interior wipe down","Door & trunk jambs cleaning"]
CLAY = ["Foam bath (pre-soak)","3-bucket wash","Iron removal treatment","Clay bar treatment",
        "Ceramic sealant","Wheels deep clean","Tire dressing (non-sling)","Air blow & towel dry",
        "Windows cleaned","Door & trunk jambs cleaning","Interior blowout","Full deep vacuum",
        "Interior wipe down"]
EXCL = ["Foam bath (pre-soak)","3-bucket wash","Iron removal treatment","Clay bar treatment",
        "Ceramic sealant","Wheels deep clean","Tire dressing (non-sling)","Air blow & towel dry",
        "Window cleaning","Door & trunk jambs cleaning","Interior blowout","Full deep vacuum",
        "Interior deep cleaning","Carpet & floormat wash & extraction","Seat cleaning wash & extraction"]

def pkg_card(anchor, name, tag, price, duration, items, upgrades=(), featured=False, cta="Book This Detail"):
    lis = "\n".join(
        f'        <li{" class=\"is-upgrade\"" if it in upgrades else ""}>{it}</li>' for it in items
    )
    pop = '\n      <span class="pkg-popular">Most Popular</span>' if featured else ''
    cls = ' is-featured' if featured else ''
    return f"""
    <article class="pkg-card{cls} reveal" id="{anchor}">{pop}
      <div class="pkg-marks" aria-hidden="true"></div>
      <h3 class="pkg-name">{name}</h3>
      <p class="pkg-tag">{tag}</p>
      <ul class="pkg-list">
{lis}
      </ul>
      <div class="pkg-price-row">
        <span class="pkg-price">${price}</span>
        <span class="pkg-duration">{duration}</span>
      </div>
      <a class="btn btn-white" href="contact.html?service={anchor}">{cta}</a>
    </article>"""

def service_schema(name, desc, price, url_frag):
    return {
        "@context": "https://schema.org", "@type": "Service",
        "name": name, "description": desc, "serviceType": "Auto detailing",
        "provider": {"@id": DOMAIN + "/#business"},
        "areaServed": {"@type": "City", "name": "Chicago"},
        "url": DOMAIN + "/" + url_frag,
        **({"offers": {"@type": "Offer", "price": price, "priceCurrency": "USD"}} if price else {})
    }

def breadcrumbs(items):
    return {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + "/" + u}
            for i, (n, u) in enumerate(items)
        ]
    }

area_lis = "\n".join(f'        <li>{a}</li>' for a in AREAS)
ticker_names = " · ".join(AREAS[:16])

# ============================================================
# INDEX
# ============================================================
index_schema = [
    service_schema("Entry Detail", "Full exterior hand wash and interior refresh: foam bath, 3-bucket wash, wheels deep clean, full vacuum, and jamb cleaning.", "150", "packages.html#entry"),
    service_schema("Clay & Seal Detail", "Decontamination detail with iron removal, clay bar treatment, and ceramic sealant protection.", "250", "packages.html#clay-seal"),
    service_schema("Exclusive Detail", "Top-tier detail adding interior deep cleaning with carpet, floormat, and seat shampoo extraction.", "350", "packages.html#exclusive"),
]

index_body = f"""
<div class="intro" aria-hidden="true">
  <img class="intro-logo" src="assets/img/logo-480.webp" alt="" width="480" height="712">
  <div class="intro-wipe"></div>
  <button class="intro-skip">Skip</button>
</div>
{header('index')}
<main>
  <section class="hero" aria-label="Intro">
    <div class="wrap hero-grid">
      <div>
        <p class="eyebrow">Mobile Auto Detailing · All Chicagoland</p>
        <h1><span class="line">Showroom shine.</span><span class="line accent">Your driveway.</span></h1>
        <p class="lead">Sorin's Premier Detailing brings pro-grade hand washing, paint decontamination, and multi-stage paint correction straight to you — anywhere in Chicago and the suburbs, Monday through Saturday.</p>
        <div class="hero-ctas">
          <a class="btn btn-red" href="contact.html">Book Your Detail</a>
          <a class="btn btn-ghost" href="packages.html">View Packages</a>
        </div>
        <ul class="hero-points">
          <li>We come to you</li>
          <li>Pro-grade products</li>
          <li>Mon–Sat · 8AM–6PM</li>
        </ul>
      </div>
      <div class="hero-visual">
        <img src="assets/img/logo.webp" alt="Sorin's Premier Detailing — red car in front of the Chicago skyline" width="624" height="926" fetchpriority="high">
      </div>
    </div>
  </section>

  <div class="ticker" aria-hidden="true">
    <div class="ticker-track">
      <span>{ticker_names}</span>
      <span>{ticker_names}</span>
    </div>
  </div>

  <section aria-labelledby="pkg-h">
    <div class="wrap">
      <div class="sec-head center reveal">
        <p class="eyebrow">Detailing Packages</p>
        <h2 id="pkg-h">Three levels. Zero shortcuts.</h2>
        <p class="lead">Every package starts with a proper foam pre-soak and a swirl-safe 3-bucket wash — the difference is how deep we go.</p>
      </div>
      <div class="pkg-grid">
{pkg_card('entry', 'Entry Detail', 'The full-service reset', '150', '~2–3 hrs', ENTRY)}
{pkg_card('clay-seal', 'Clay & Seal', 'Decontaminate + protect', '250', '~3–4 hrs', CLAY, upgrades=('Iron removal treatment','Clay bar treatment','Ceramic sealant'), featured=True)}
{pkg_card('exclusive', 'Exclusive Detail', 'Inside-out deep clean', '350', '~5–6 hrs', EXCL, upgrades=('Interior deep cleaning','Carpet & floormat wash & extraction','Seat cleaning wash & extraction'))}
      </div>
      <p class="pkg-note reveal">Larger vehicles, pet hair, and heavy soiling may adjust final pricing — you'll always know before we start. <a class="accent" href="packages.html">Compare all three packages →</a></p>
    </div>
  </section>

  <section class="pc-teaser" aria-labelledby="pc-h">
    <div class="wrap">
      <div class="sec-head reveal">
        <p class="eyebrow">Premium Service</p>
        <h2 id="pc-h">Paint correction, explained honestly</h2>
        <p class="lead">Swirls, scratches, and oxidation don't wash off — they get machine-polished out. Slide to see what correction actually does, then read the full stage-by-stage breakdown so you know exactly what you're paying for.</p>
      </div>
      <div class="ba reveal" aria-label="Before and after paint correction comparison. Drag to compare.">
        <img src="assets/img/before-placeholder.webp" alt="Swirled, dull paint before correction" width="1200" height="800" loading="lazy">
        <img class="ba-after" src="assets/img/after-placeholder.webp" alt="Deep glossy paint after correction" width="1200" height="800" loading="lazy">
        <span class="ba-label before">Before</span>
        <span class="ba-label after">After</span>
        <div class="ba-handle" aria-hidden="true"></div>
        <input type="range" min="0" max="100" value="50" aria-label="Comparison slider">
      </div>
      <div class="hero-ctas reveal" style="justify-content:center;margin-top:2.5rem">
        <a class="btn btn-red" href="paint-correction.html">See the 3 Correction Stages</a>
      </div>
    </div>
  </section>

  <section aria-labelledby="trust-h">
    <div class="wrap">
      <h2 id="trust-h" class="sr-only" style="position:absolute;left:-9999px">Why choose us</h2>
      <div class="stats">
        <div class="stat reveal"><b><span data-count="100" data-suffix="%">0</span></b><span>Hand washed — never a tunnel</span></div>
        <div class="stat reveal"><b><span data-count="3">0</span> Buckets</b><span>Swirl-safe wash method</span></div>
        <div class="stat reveal"><b><span data-count="6">0</span> Days</b><span>Mon–Sat availability</span></div>
      </div>
    </div>
  </section>

  <section class="areas" aria-labelledby="areas-h">
    <div class="wrap">
      <div class="sec-head reveal">
        <p class="eyebrow">Service Areas</p>
        <h2 id="areas-h">We detail everywhere in Chicagoland</h2>
        <p class="lead">From the Northwest Side to the suburbs — if you're in the Chicago area, we'll come to your driveway, garage, or workplace.</p>
      </div>
      <ul class="area-grid reveal">
{area_lis}
      </ul>
      <p class="pkg-note reveal">Don't see your neighborhood? <a class="accent" href="contact.html">Ask us</a> — we cover all of Chicagoland.</p>
    </div>
  </section>

  <section aria-label="Book now">
    <div class="wrap">
      <div class="cta-band reveal">
        <h2>Your car is one text away from its best look ever</h2>
        <p>Call, text, or send a booking request — we'll confirm your date and show up ready.</p>
        <a class="btn btn-white" href="tel:{PHONE_TEL}">✆ {PHONE}</a>
      </div>
    </div>
  </section>
</main>
{footer()}"""

index_html = head(
    "Auto Detailing Chicago | Sorin's Premier Detailing",
    "Premium mobile auto detailing across Chicagoland. Details from $150, clay & seal, interior extraction, and paint correction. Mon–Sat — we come to you.",
    "", index_schema
) + index_body

# ============================================================
# PACKAGES
# ============================================================
rows = [
    ("Foam bath (pre-soak)", 1, 1, 1), ("3-bucket hand wash", 1, 1, 1), ("Wheels deep clean", 1, 1, 1),
    ("Tire dressing (non-sling)", 1, 1, 1), ("Air blow & towel dry", 1, 1, 1), ("Windows cleaned", 1, 1, 1),
    ("Door & trunk jambs", 1, 1, 1), ("Interior blowout", 1, 1, 1), ("Full deep vacuum", 1, 1, 1),
    ("Interior wipe down", 1, 1, 1), ("Iron removal treatment", 0, 1, 1), ("Clay bar treatment", 0, 1, 1),
    ("Ceramic sealant", 0, 1, 1), ("Interior deep cleaning", 0, 0, 1),
    ("Carpet & floormat extraction", 0, 0, 1), ("Seat wash & extraction", 0, 0, 1),
]
def cell(v): return '<td class="yes">✓</td>' if v else '<td>—</td>'
compare_rows = "\n".join(
    f'          <tr><td>{n}</td>{cell(a)}{cell(b)}{cell(c)}</tr>' for n, a, b, c in rows
)

packages_schema = index_schema + [breadcrumbs([("Home", ""), ("Detailing Packages", "packages.html")])]

packages_body = f"""
{header('packages')}
<main>
  <section class="page-hero">
    <div class="wrap">
      <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> <span>›</span> Packages</nav>
      <p class="eyebrow">Detailing Packages</p>
      <h1>Pick your level of clean</h1>
      <p class="lead">Three packages, clearly priced, no upsell games. Every detail is done by hand with pro-grade products — at your home or workplace, anywhere in Chicagoland.</p>
    </div>
  </section>

  <section style="padding-top:0">
    <div class="wrap">
      <div class="pkg-grid">
{pkg_card('entry', 'Entry Detail', 'The full-service reset', '150', '~2–3 hrs', ENTRY)}
{pkg_card('clay-seal', 'Clay & Seal', 'Decontaminate + protect', '250', '~3–4 hrs', CLAY, upgrades=('Iron removal treatment','Clay bar treatment','Ceramic sealant'), featured=True)}
{pkg_card('exclusive', 'Exclusive Detail', 'Inside-out deep clean', '350', '~5–6 hrs', EXCL, upgrades=('Interior deep cleaning','Carpet & floormat wash & extraction','Seat cleaning wash & extraction'))}
      </div>
    </div>
  </section>

  <section class="areas" aria-labelledby="cmp-h">
    <div class="wrap">
      <div class="sec-head reveal">
        <p class="eyebrow">Side by Side</p>
        <h2 id="cmp-h">What's included in each package</h2>
      </div>
      <div class="compare-scroll reveal">
        <table class="compare">
          <thead>
            <tr><th scope="col">Service</th><th scope="col">Entry · $150</th><th scope="col">Clay &amp; Seal · $250</th><th scope="col">Exclusive · $350</th></tr>
          </thead>
          <tbody>
{compare_rows}
          </tbody>
        </table>
      </div>
      <p class="pkg-note reveal">Oversized vehicles, excessive pet hair, or heavy soiling may add to the final price — confirmed with you up front, never after.</p>
    </div>
  </section>

  <section aria-labelledby="which-h">
    <div class="wrap">
      <div class="sec-head reveal">
        <p class="eyebrow">Not Sure?</p>
        <h2 id="which-h">Which package is right for you</h2>
      </div>
      <div class="stage-grid">
        <div class="stage-card reveal">
          <p class="stage-sub">Choose Entry if…</p>
          <h3>Your car needs a reset</h3>
          <p class="lead" style="font-size:1rem">Regular commuter, kept in decent shape, just needs a proper hand wash inside and out. Great as a monthly maintenance detail.</p>
        </div>
        <div class="stage-card reveal">
          <p class="stage-sub">Choose Clay &amp; Seal if…</p>
          <h3>Your paint feels rough</h3>
          <p class="lead" style="font-size:1rem">Run your hand over the paint after a wash — if it feels gritty, it's contaminated. Iron removal, clay bar, and ceramic sealant restore that glass-smooth finish and add protection.</p>
        </div>
        <div class="stage-card reveal">
          <p class="stage-sub">Choose Exclusive if…</p>
          <h3>The inside needs real work</h3>
          <p class="lead" style="font-size:1rem">Kids, pets, spills, or years of daily driving. Everything in Clay &amp; Seal, plus hot-water extraction on carpets, floormats, and seats.</p>
        </div>
      </div>
      <div class="hero-ctas reveal" style="justify-content:center;margin-top:3rem">
        <a class="btn btn-red" href="contact.html">Book a Package</a>
        <a class="btn btn-ghost" href="paint-correction.html">Need Paint Correction?</a>
      </div>
    </div>
  </section>
</main>
{footer()}"""

packages_html = head(
    "Chicago Detailing Packages & Prices | Sorin's Premier Detailing",
    "Compare our three mobile detailing packages: Entry $150, Clay & Seal $250 with ceramic sealant, Exclusive $350 with seat & carpet extraction.",
    "packages.html", packages_schema
) + packages_body

# ============================================================
# PAINT CORRECTION
# ============================================================
FAQS = [
    ("What causes swirl marks in the first place?",
     "Almost always improper washing — automatic tunnel washes, dirty sponges, and dry wiping drag grit across the clear coat and leave thousands of fine circular scratches. That's also why every Sorin's detail uses a foam pre-soak and a 3-bucket hand wash: so we never put swirls back in."),
    ("How long does paint correction last?",
     "Correction is permanent — the defects are physically removed, not hidden. How long the paint stays flawless depends on how it's washed and protected afterward. With proper hand washing and a sealant or ceramic coating, corrected paint can look freshly polished for years."),
    ("Why should I add ceramic sealant or coating after correction?",
     "Correction removes a microscopic layer of clear coat to level the surface, leaving the paint perfect but unprotected. Sealing it locks in the gloss, adds UV and chemical resistance, and makes every future wash safer and easier."),
    ("Does paint correction remove rock chips or deep scratches?",
     "No — correction removes defects within the clear coat. A scratch that catches your fingernail or a chip that exposes primer needs touch-up or paint work. During inspection, we'll tell you honestly what will and won't come out."),
    ("Why do you quote after an in-person inspection?",
     "Every car's paint is different — clear coat thickness, defect depth, previous work, and even the paint color change how many stages are needed. We inspect with proper lighting, recommend the right stage (never more than you need), and give you a firm quote before any machine touches your paint."),
]
faq_html = "\n".join(
    f"""        <details class="reveal">
          <summary>{q}</summary>
          <p>{a}</p>
        </details>""" for q, a in FAQS
)
faq_schema = {
    "@context": "https://schema.org", "@type": "FAQPage",
    "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in FAQS
    ]
}
pc_schema = [
    service_schema("Stage 1 Paint Correction", "Single-stage machine polish removing light swirl marks and adding deep gloss. Quote after in-person paint inspection.", None, "paint-correction.html"),
    service_schema("Stage 2 Paint Correction", "Two-step compound and polish removing moderate swirls and deeper defects. Quote after in-person paint inspection.", None, "paint-correction.html"),
    service_schema("Stage 3 Paint Correction", "Multi-stage full correction for heavily defected paint, targeting a show-car finish. Quote after in-person paint inspection.", None, "paint-correction.html"),
    faq_schema,
    breadcrumbs([("Home", ""), ("Paint Correction", "paint-correction.html")]),
]

pc_body = f"""
{header('pc')}
<main>
  <section class="page-hero">
    <div class="wrap">
      <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> <span>›</span> Paint Correction</nav>
      <p class="eyebrow">Premium Service · Chicago</p>
      <h1>Paint correction, <span class="accent">stage by stage</span></h1>
      <p class="lead">Machine polishing physically removes swirls, scratches, and oxidation from your clear coat — it's the only way to truly restore paint. Here's exactly what each stage does, so you can make an informed call instead of guessing.</p>
    </div>
  </section>

  <section style="padding-top:1rem">
    <div class="wrap">
      <div class="ba reveal" aria-label="Before and after paint correction comparison. Drag to compare.">
        <img src="assets/img/before-placeholder.webp" alt="Swirl marks and dull, oxidized paint before correction" width="1200" height="800">
        <img class="ba-after" src="assets/img/after-placeholder.webp" alt="Mirror-gloss corrected paint after machine polishing" width="1200" height="800">
        <span class="ba-label before">Before</span>
        <span class="ba-label after">After</span>
        <div class="ba-handle" aria-hidden="true"></div>
        <input type="range" min="0" max="100" value="50" aria-label="Comparison slider">
      </div>
    </div>
  </section>

  <section aria-labelledby="stages-h" style="padding-top:2rem">
    <div class="wrap">
      <div class="sec-head reveal">
        <p class="eyebrow">The Breakdown</p>
        <h2 id="stages-h">Three stages of correction</h2>
        <p class="lead">More stages = more defect removal = more machine time. We'll always recommend the lowest stage that gets your paint where you want it.</p>
      </div>
      <div class="stage-grid">
        <article class="stage-card reveal">
          <span class="stage-num" aria-hidden="true">01</span>
          <p class="stage-sub">Single-Stage Polish</p>
          <h3>Gloss Enhancement</h3>
          <ul class="stage-list">
            <li>Removes light swirl marks &amp; wash marring</li>
            <li>Clears up light oxidation &amp; haze</li>
            <li>One machine pass with a finishing polish</li>
            <li>Massive gloss and color depth boost</li>
          </ul>
          <div class="stage-meta">
            <div><dt>Defect removal</dt><dd>~50–70%</dd></div>
            <div class="correction-bar" role="img" aria-label="Approximately 50 to 70 percent defect removal"><i style="--fill:60%"></i></div>
            <div><dt>Time</dt><dd>3–5 hours</dd></div>
            <div><dt>Best for</dt><dd>Well-kept daily drivers</dd></div>
            <div><dt>Pricing</dt><dd>Quote after inspection</dd></div>
          </div>
        </article>
        <article class="stage-card reveal">
          <span class="stage-num" aria-hidden="true">02</span>
          <p class="stage-sub">Compound + Polish</p>
          <h3>Two-Stage Correction</h3>
          <ul class="stage-list">
            <li>Removes moderate swirling &amp; deeper marring</li>
            <li>Targets RIDS (random isolated deep scratches)</li>
            <li>Cutting compound pass, then refining polish</li>
            <li>The most popular choice for neglected paint</li>
          </ul>
          <div class="stage-meta">
            <div><dt>Defect removal</dt><dd>~75–90%</dd></div>
            <div class="correction-bar" role="img" aria-label="Approximately 75 to 90 percent defect removal"><i style="--fill:82%"></i></div>
            <div><dt>Time</dt><dd>Full day (6–9 hrs)</dd></div>
            <div><dt>Best for</dt><dd>Swirled or tunnel-washed cars</dd></div>
            <div><dt>Pricing</dt><dd>Quote after inspection</dd></div>
          </div>
        </article>
        <article class="stage-card reveal">
          <span class="stage-num" aria-hidden="true">03</span>
          <p class="stage-sub">Multi-Stage Full Correction</p>
          <h3>Show-Car Finish</h3>
          <ul class="stage-list">
            <li>Heavy defects, deep scratches, severe oxidation</li>
            <li>Multiple cutting + refining passes per panel</li>
            <li>Wet sanding where the paint allows it</li>
            <li>The closest your paint gets to flawless</li>
          </ul>
          <div class="stage-meta">
            <div><dt>Defect removal</dt><dd>90%+</dd></div>
            <div class="correction-bar" role="img" aria-label="Over 90 percent defect removal"><i style="--fill:95%"></i></div>
            <div><dt>Time</dt><dd>1–2 days</dd></div>
            <div><dt>Best for</dt><dd>Show cars, resale prep, black paint</dd></div>
            <div><dt>Pricing</dt><dd>Quote after inspection</dd></div>
          </div>
        </article>
      </div>
      <p class="pkg-note reveal"><strong>Every correction is quoted after an in-person paint inspection.</strong> Clear coat depth, defect severity, and vehicle size all affect the work required — we'll measure, walk you through what we see, and give you a firm number before starting.</p>
    </div>
  </section>

  <section class="areas" aria-labelledby="guide-h">
    <div class="wrap">
      <div class="sec-head reveal">
        <p class="eyebrow">Quick Guide</p>
        <h2 id="guide-h">Which stage do I need?</h2>
      </div>
      <div class="compare-scroll reveal">
        <table class="compare">
          <thead><tr><th scope="col">What you see in sunlight</th><th scope="col">Recommended</th></tr></thead>
          <tbody>
            <tr><td>Paint looks good, just want maximum gloss and depth</td><td class="yes">Stage 1</td></tr>
            <tr><td>Fine spider-web swirls visible under direct light</td><td class="yes">Stage 1–2</td></tr>
            <tr><td>Obvious swirling everywhere + scattered deeper scratches</td><td class="yes">Stage 2</td></tr>
            <tr><td>Dull, hazy, heavily scratched, or oxidized paint</td><td class="yes">Stage 3</td></tr>
            <tr><td>Show car / concours / black paint perfectionist</td><td class="yes">Stage 3</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <section aria-labelledby="faq-h">
    <div class="wrap">
      <div class="sec-head reveal">
        <p class="eyebrow">Straight Answers</p>
        <h2 id="faq-h">Paint correction FAQ</h2>
      </div>
      <div class="faq">
{faq_html}
      </div>
      <div class="hero-ctas reveal" style="margin-top:3rem">
        <a class="btn btn-red" href="contact.html?service=paint-correction">Request a Paint Inspection</a>
        <a class="btn btn-ghost" href="tel:{PHONE_TEL}">✆ {PHONE}</a>
      </div>
    </div>
  </section>
</main>
{footer()}"""

pc_html = head(
    "Paint Correction Chicago | Stages 1–3 Explained | Sorin's",
    "Honest paint correction in Chicago: Stage 1 polish, Stage 2 compound & polish, and Stage 3 show-car correction — what each removes and who it's for.",
    "paint-correction.html", pc_schema
) + pc_body

# ============================================================
# GALLERY
# ============================================================
GAL = [
    ("gallery-1.webp", "exterior", "Exterior · Foam Bath"),
    ("gallery-2.webp", "interior", "Interior · Deep Vacuum"),
    ("gallery-3.webp", "correction", "Paint Correction · Stage 2"),
    ("gallery-4.webp", "ceramic", "Ceramic Sealant"),
    ("gallery-5.webp", "interior", "Interior · Seat Extraction"),
    ("gallery-6.webp", "correction", "Paint Correction · Stage 3"),
]
gal_items = "\n".join(
    f"""        <figure class="gal-item reveal" data-cat="{cat}">
          <img src="assets/img/{img}" alt="{cap} — auto detailing work by Sorin's Premier Detailing Chicago" loading="lazy" width="900" height="900">
          <figcaption>{cap}</figcaption>
        </figure>""" for img, cat, cap in GAL
)
gallery_body = f"""
{header('gallery')}
<main>
  <section class="page-hero">
    <div class="wrap">
      <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> <span>›</span> Gallery</nav>
      <p class="eyebrow">Our Work</p>
      <h1>Results you can see</h1>
      <p class="lead">Real details, real transformations, all around Chicagoland. Follow {SOCIAL} on Instagram and TikTok for daily before-and-afters.</p>
    </div>
  </section>
  <section style="padding-top:1rem">
    <div class="wrap">
      <div class="filter-row" role="group" aria-label="Filter gallery">
        <button class="filter-btn active" data-filter="all">All</button>
        <button class="filter-btn" data-filter="exterior">Exterior</button>
        <button class="filter-btn" data-filter="interior">Interior</button>
        <button class="filter-btn" data-filter="correction">Paint Correction</button>
        <button class="filter-btn" data-filter="ceramic">Ceramic</button>
      </div>
      <div class="gal-grid">
{gal_items}
      </div>
    </div>
  </section>
  <section aria-label="Book now" style="padding-top:0">
    <div class="wrap">
      <div class="cta-band reveal">
        <h2>Want yours in this gallery?</h2>
        <p>Book a detail and watch your car become the next before-and-after.</p>
        <a class="btn btn-white" href="contact.html">Book Your Detail</a>
      </div>
    </div>
  </section>
</main>
{footer()}"""

gallery_html = head(
    "Before & After Gallery | Sorin's Premier Detailing Chicago",
    "Before-and-after photos from Sorin's Premier Detailing: exterior hand washes, interior extraction, ceramic sealant, and paint correction across Chicagoland.",
    "gallery.html", [breadcrumbs([("Home", ""), ("Gallery", "gallery.html")])]
) + gallery_body

# ============================================================
# ABOUT
# ============================================================
about_body = f"""
{header('about')}
<main>
  <section class="page-hero">
    <div class="wrap">
      <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> <span>›</span> About</nav>
      <p class="eyebrow">About Sorin's</p>
      <h1>Built by a car guy, <span class="accent">for car people</span></h1>
      <p class="lead">Sorin's Premier Detailing was started for one reason: Chicago cars deserve better than tunnel washes and rushed "details" that leave swirls behind.</p>
    </div>
  </section>
  <section style="padding-top:1rem">
    <div class="wrap" style="display:grid;grid-template-columns:1fr 1fr;gap:3rem;align-items:center">
      <div class="reveal">
        <h2 style="margin-bottom:1.2rem">The standard is simple</h2>
        <p class="lead" style="margin-bottom:1rem">Every car — whether it's a daily commuter or a weekend build — gets the same process: foam pre-soak, 3-bucket hand wash, dedicated wheel buckets, air blow-out before towels ever touch the paint, and non-sling tire dressing. No shortcuts, because shortcuts are exactly what put swirls in paint.</p>
        <p class="lead" style="margin-bottom:1rem">We're mobile across all of Chicagoland, Monday through Saturday, 8AM to 6PM. Your driveway, your garage, your office parking lot — we bring everything.</p>
        <p class="lead">And when your paint needs more than a wash, we're one of the few mobile outfits that will inspect your clear coat honestly and tell you which correction stage you actually need — not the most expensive one.</p>
        <div class="hero-ctas" style="margin-top:2rem">
          <a class="btn btn-red" href="contact.html">Book a Detail</a>
          <a class="btn btn-ghost" href="gallery.html">See the Work</a>
        </div>
      </div>
      <div class="hero-visual reveal">
        <img src="assets/img/logo.webp" alt="Sorin's Premier Detailing logo — red sports car against the Chicago skyline" width="624" height="926" loading="lazy">
      </div>
    </div>
  </section>
  <section class="areas" aria-labelledby="promise-h">
    <div class="wrap">
      <div class="sec-head reveal">
        <p class="eyebrow">The Promise</p>
        <h2 id="promise-h">What every customer gets</h2>
      </div>
      <div class="stage-grid">
        <div class="stage-card reveal"><p class="stage-sub">01 · Transparency</p><h3>Price before we start</h3><p class="lead" style="font-size:1rem">Package prices are posted. Anything that changes the price — size, pet hair, heavy soiling — is confirmed with you first.</p></div>
        <div class="stage-card reveal"><p class="stage-sub">02 · Process</p><h3>Swirl-safe, every time</h3><p class="lead" style="font-size:1rem">3-bucket method, clean media, air drying. The wash itself will never damage your paint.</p></div>
        <div class="stage-card reveal"><p class="stage-sub">03 · Pride</p><h3>Your car is our ad</h3><p class="lead" style="font-size:1rem">Most of our work comes from neighbors seeing results in the driveway. That only works if every single detail is our best one.</p></div>
      </div>
    </div>
  </section>
</main>
{footer()}"""

about_html = head(
    "About Us | Sorin's Premier Detailing — Chicagoland",
    "A Chicago mobile detailing service built on swirl-safe hand washing, honest paint correction advice, and posted pricing. Mon–Sat across Chicagoland.",
    "about.html", [breadcrumbs([("Home", ""), ("About", "about.html")])]
) + about_body

# ============================================================
# CONTACT
# ============================================================
contact_body = f"""
{header('contact')}
<main>
  <section class="page-hero">
    <div class="wrap">
      <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> <span>›</span> Contact</nav>
      <p class="eyebrow">Book a Detail</p>
      <h1>Let's get you scheduled</h1>
      <p class="lead">Call or text for the fastest response, or send the form and we'll get back to you the same day.</p>
    </div>
  </section>
  <section style="padding-top:1rem">
    <div class="wrap contact-grid">
      <div class="contact-info reveal">
        <div class="contact-line"><b>Call/Text</b><a href="tel:{PHONE_TEL}" style="font-family:var(--font-display);font-size:1.6rem">{PHONE}</a></div>
        <div class="contact-line"><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></div>
        <div class="contact-line"><b>Hours</b><span>Monday–Saturday · 8AM–6PM</span></div>
        <div class="contact-line"><b>Area</b><span>Mobile — serving all Chicagoland</span></div>
        <div class="contact-line"><b>Social</b><span class="socials" style="display:inline-flex">
          <a href="https://www.instagram.com/SorinsDetailing" rel="noopener" target="_blank">Instagram</a>
          <a href="https://www.tiktok.com/@SorinsDetailing" rel="noopener" target="_blank">TikTok</a>
          <a href="https://www.facebook.com/SorinsDetailing" rel="noopener" target="_blank">Facebook</a>
        </span></div>
        <div style="margin-top:1rem;padding:1.4rem;background:var(--panel);border:1px solid var(--line);border-radius:16px">
          <p class="stage-sub" style="margin-bottom:.5rem">Good to know</p>
          <ul class="stage-list">
            <li>We need access to water &amp; power, or let us know and we'll bring our own setup</li>
            <li>Paint correction requires a quick in-person inspection first</li>
            <li>Same-week appointments usually available</li>
          </ul>
        </div>
      </div>
      <form class="form reveal" name="booking" method="POST" data-netlify="true" netlify-honeypot="bot-field" action="/thank-you.html">
        <input type="hidden" name="form-name" value="booking">
        <p style="display:none"><label>Don't fill this out: <input name="bot-field"></label></p>
        <div class="form-row">
          <label>Name<input type="text" name="name" autocomplete="name" required></label>
          <label>Phone<input type="tel" name="phone" autocomplete="tel" required></label>
        </div>
        <label>Email<input type="email" name="email" autocomplete="email"></label>
        <div class="form-row">
          <label>Service
            <select name="service" required>
              <option value="">Select…</option>
              <option value="entry">Entry Detail — $150</option>
              <option value="clay-seal">Clay &amp; Seal — $250</option>
              <option value="exclusive">Exclusive Detail — $350</option>
              <option value="paint-correction">Paint Correction (inspection)</option>
              <option value="other">Something else</option>
            </select>
          </label>
          <label>Vehicle<input type="text" name="vehicle" placeholder="e.g. 2019 Honda Accord"></label>
        </div>
        <label>Neighborhood / Suburb<input type="text" name="area" placeholder="e.g. Jefferson Park"></label>
        <label>Anything we should know?<textarea name="message" rows="4" placeholder="Preferred days, condition of the car, pet hair, etc."></textarea></label>
        <button class="btn btn-red" type="submit">Send Booking Request</button>
      </form>
    </div>
  </section>
</main>
{footer()}"""

contact_html = head(
    "Book Auto Detailing in Chicago | Contact Sorin's Premier Detailing",
    "Book mobile auto detailing anywhere in Chicagoland. Call or text (773) 355-0592, Mon–Sat 8AM–6PM, or send a booking request online.",
    "contact.html", [breadcrumbs([("Home", ""), ("Contact", "contact.html")])]
) + contact_body

# ---------------- thank you ----------------
thanks_body = f"""
{header('contact')}
<main>
  <section class="page-hero" style="min-height:70vh;display:flex;align-items:center">
    <div class="wrap" style="text-align:center">
      <p class="eyebrow" style="justify-content:center">Request Sent</p>
      <h1>You're on the list ✓</h1>
      <p class="lead" style="margin-inline:auto">We got your booking request and we'll reach out the same day to confirm your appointment. Need us sooner? Call or text <a class="accent" href="tel:{PHONE_TEL}">{PHONE}</a>.</p>
      <div class="hero-ctas" style="justify-content:center;margin-top:2rem">
        <a class="btn btn-red" href="index.html">Back to Home</a>
        <a class="btn btn-ghost" href="gallery.html">Browse the Gallery</a>
      </div>
    </div>
  </section>
</main>
{footer()}"""
thanks_html = head(
    "Booking Request Received — Sorin's Premier Detailing",
    "Thanks — your detailing booking request was received. We'll confirm your appointment the same day.",
    "thank-you.html"
).replace("<body>", '<body>\n<meta name="robots" content="noindex">') + thanks_body

# ---------------- write files ----------------
pages = {
    "index.html": index_html,
    "packages.html": packages_html,
    "paint-correction.html": pc_html,
    "gallery.html": gallery_html,
    "about.html": about_html,
    "contact.html": contact_html,
    "thank-you.html": thanks_html,
}
for name, html in pages.items():
    with open(name, "w") as f:
        f.write(html)

today = datetime.date.today().isoformat()
urls = ["", "packages.html", "paint-correction.html", "gallery.html", "about.html", "contact.html"]
sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u in urls:
    pr = "1.0" if u == "" else ("0.9" if u in ("packages.html", "paint-correction.html") else "0.7")
    sitemap += f"  <url><loc>{DOMAIN}/{u}</loc><lastmod>{today}</lastmod><priority>{pr}</priority></url>\n"
sitemap += "</urlset>\n"
open("sitemap.xml", "w").write(sitemap)

open("robots.txt", "w").write(f"User-agent: *\nAllow: /\nDisallow: /thank-you.html\n\nSitemap: {DOMAIN}/sitemap.xml\n")

print("Built:", ", ".join(pages), "+ sitemap.xml, robots.txt")
