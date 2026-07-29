/* ============================================================
   SORIN'S PREMIER DETAILING — main.css
   Palette: black / red / white, built off the logo
   Display: Anton | Labels: Barlow Condensed | Body: Barlow
   ============================================================ */

:root{
  --ink:#0b0b0d;
  --ink-2:#121215;
  --panel:#17171b;
  --maroon:#7d0913;          /* flyer card red */
  --maroon-deep:#560810;
  --red:#e10024;             /* primary brand red */
  --red-hot:#ff2440;         /* hover / glow */
  --white:#f6f5f4;
  --grey:#a2a2aa;
  --line:rgba(255,255,255,.09);
  --radius:22px;
  --font-display:'Anton',sans-serif;
  --font-label:'Barlow Condensed',sans-serif;
  --font-body:'Barlow',sans-serif;
  --header-h:76px;
}

*{margin:0;padding:0;box-sizing:border-box}
html{scroll-behavior:smooth}
html:focus-within{scroll-behavior:smooth}
body{
  background:var(--ink);
  color:var(--white);
  font-family:var(--font-body);
  font-size:17px;
  line-height:1.6;
  -webkit-font-smoothing:antialiased;
  overflow-x:hidden;
}
img{max-width:100%;display:block}
a{color:inherit;text-decoration:none}
ul{list-style:none}
:focus-visible{outline:3px solid var(--red-hot);outline-offset:3px;border-radius:4px}

/* grain texture over the whole page — echoes the flyer grunge */
body::before{
  content:"";position:fixed;inset:0;pointer-events:none;z-index:1;opacity:.05;
  background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)' opacity='.6'/%3E%3C/svg%3E");
}

/* ---------- type ---------- */
h1,h2,h3,.display{
  font-family:var(--font-display);
  font-weight:400;
  text-transform:uppercase;
  letter-spacing:.01em;
  line-height:1.04;
}
h1{font-size:clamp(2.6rem,7vw,5.2rem)}
h2{font-size:clamp(2rem,4.6vw,3.4rem)}
h3{font-size:clamp(1.25rem,2.4vw,1.7rem)}
.eyebrow{
  font-family:var(--font-label);
  font-weight:600;
  text-transform:uppercase;
  letter-spacing:.28em;
  font-size:.85rem;
  color:var(--red-hot);
  display:flex;align-items:center;gap:.7rem;
}
.eyebrow::before{content:"";width:34px;height:2px;background:var(--red)}
.lead{color:var(--grey);font-size:1.1rem;max-width:56ch}
.accent{color:var(--red-hot)}

.wrap{width:min(1180px,92vw);margin-inline:auto}
section{padding:clamp(4rem,9vw,7.5rem) 0;position:relative}

/* ---------- buttons ---------- */
.btn{
  display:inline-flex;align-items:center;justify-content:center;gap:.55rem;
  font-family:var(--font-label);font-weight:600;text-transform:uppercase;
  letter-spacing:.14em;font-size:1rem;
  padding:.95rem 1.9rem;border-radius:999px;border:2px solid transparent;
  cursor:pointer;transition:transform .18s ease,box-shadow .18s ease,background .18s ease,color .18s;
  min-height:48px;
}
.btn-red{background:var(--red);color:#fff;box-shadow:0 8px 28px rgba(225,0,36,.35)}
.btn-red:hover{background:var(--red-hot);transform:translateY(-2px);box-shadow:0 12px 34px rgba(255,36,64,.45)}
.btn-ghost{border-color:rgba(255,255,255,.25);color:var(--white)}
.btn-ghost:hover{border-color:var(--red-hot);color:var(--red-hot);transform:translateY(-2px)}
.btn-white{background:var(--white);color:var(--ink)}
.btn-white:hover{background:#fff;transform:translateY(-2px)}

/* ============================================================
   INTRO OVERLAY
   ============================================================ */
.intro{display:none}
.js .intro{
  position:fixed;inset:0;z-index:200;background:var(--ink);
  display:flex;align-items:center;justify-content:center;
}
.js .intro.done{display:none}
.intro-logo{width:min(46vw,280px);opacity:0;filter:drop-shadow(0 20px 60px rgba(225,0,36,.35))}
.intro-wipe{
  position:absolute;top:-10%;bottom:-10%;width:34%;left:-40%;
  background:linear-gradient(100deg,transparent,var(--red) 35%,var(--red-hot) 55%,transparent);
  transform:skewX(-14deg);
}
.intro-skip{
  position:absolute;bottom:2rem;right:2rem;background:none;border:1px solid var(--line);
  color:var(--grey);font-family:var(--font-label);letter-spacing:.2em;text-transform:uppercase;
  padding:.5rem 1.1rem;border-radius:999px;cursor:pointer;font-size:.8rem;
}
.intro-skip:hover{color:var(--white);border-color:var(--white)}
.intro.done{display:none}

/* ============================================================
   HEADER
   ============================================================ */
.site-header{
  position:fixed;top:0;left:0;right:0;z-index:100;height:var(--header-h);
  display:flex;align-items:center;
  background:rgba(11,11,13,.72);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);
  border-bottom:1px solid var(--line);
  transition:background .3s;
}
.header-inner{display:flex;align-items:center;justify-content:space-between;gap:1rem;width:min(1240px,94vw);margin-inline:auto}
.brand{display:flex;align-items:center;gap:.75rem}
.brand img{height:52px;width:auto}
.brand-name{font-family:var(--font-display);font-size:1.05rem;letter-spacing:.04em;line-height:1.05;text-transform:uppercase}
.brand-name small{display:block;font-family:var(--font-label);font-weight:600;font-size:.62rem;letter-spacing:.34em;color:var(--red-hot)}
.nav{display:flex;align-items:center;gap:1.9rem}
.nav a{font-family:var(--font-label);font-weight:600;text-transform:uppercase;letter-spacing:.14em;font-size:.92rem;color:var(--grey);transition:color .15s;position:relative;padding:.35rem 0}
.nav a:hover,.nav a[aria-current="page"]{color:var(--white)}
.nav a[aria-current="page"]::after{content:"";position:absolute;left:0;right:0;bottom:-4px;height:2px;background:var(--red)}
.header-cta{display:flex;align-items:center;gap:.9rem}
.header-phone{font-family:var(--font-label);font-weight:600;letter-spacing:.08em;font-size:1rem;color:var(--white);white-space:nowrap}
.header-phone span{color:var(--red-hot)}
.nav-toggle{display:none;background:none;border:0;cursor:pointer;padding:.6rem;z-index:120}
.nav-toggle span{display:block;width:26px;height:2.5px;background:var(--white);margin:5.5px 0;border-radius:2px;transition:transform .25s,opacity .2s}
.nav-open .nav-toggle span:nth-child(1){transform:translateY(8px) rotate(45deg)}
.nav-open .nav-toggle span:nth-child(2){opacity:0}
.nav-open .nav-toggle span:nth-child(3){transform:translateY(-8px) rotate(-45deg)}

@media (max-width:900px){
  .nav{
    position:fixed;inset:0;background:rgba(11,11,13,.97);
    flex-direction:column;justify-content:center;gap:2.1rem;
    transform:translateX(100%);transition:transform .3s ease;z-index:110;
  }
  .nav a{font-size:1.4rem}
  .nav-open .nav{transform:translateX(0)}
  .nav-toggle{display:block}
  .header-phone{display:none}
  .brand img{height:44px}
}

/* ============================================================
   HERO
   ============================================================ */
.hero{
  min-height:100svh;display:flex;align-items:center;
  padding-top:calc(var(--header-h) + 3rem);padding-bottom:4rem;
  background:
    radial-gradient(900px 520px at 82% 18%, rgba(225,0,36,.22), transparent 65%),
    radial-gradient(700px 500px at 8% 88%, rgba(225,0,36,.12), transparent 60%),
    var(--ink);
  overflow:hidden;
}
.hero-grid{display:grid;grid-template-columns:1.15fr .85fr;gap:3rem;align-items:center}
.hero h1{margin:1.1rem 0 1.2rem}
.hero h1 .line{display:block}
.hero-ctas{display:flex;flex-wrap:wrap;gap:1rem;margin-top:2rem}
.hero-points{display:flex;flex-wrap:wrap;gap:1.4rem;margin-top:2.4rem;color:var(--grey);font-family:var(--font-label);font-weight:600;letter-spacing:.1em;text-transform:uppercase;font-size:.92rem}
.hero-points li{display:flex;align-items:center;gap:.5rem}
.hero-points li::before{content:"×";color:var(--red-hot);font-weight:700}
.hero-visual{position:relative;display:flex;justify-content:center}
.hero-visual img{width:min(78%,420px);filter:drop-shadow(0 30px 70px rgba(225,0,36,.35))}
.hero-visual::before{
  content:"";position:absolute;inset:8% -6% -4% -6%;
  background:conic-gradient(from 210deg,transparent,rgba(225,0,36,.28),transparent 60%);
  border-radius:50%;filter:blur(46px);z-index:-1;
}
@media (max-width:900px){
  .hero-grid{grid-template-columns:1fr;text-align:center}
  .hero .eyebrow{justify-content:center}
  .hero-ctas,.hero-points{justify-content:center}
  .hero-visual{order:-1}
  .hero-visual img{width:min(58%,300px)}
  .lead{margin-inline:auto}
}

/* ---------- neighborhood marquee ---------- */
.ticker{
  border-block:1px solid var(--line);padding:1rem 0;overflow:hidden;
  background:var(--ink-2);position:relative;z-index:2;
}
.ticker-track{display:flex;gap:3rem;width:max-content;will-change:transform;animation:ticker 42s linear infinite}
.ticker span{font-family:var(--font-label);font-weight:600;text-transform:uppercase;letter-spacing:.24em;font-size:.95rem;color:var(--grey);display:flex;align-items:center;gap:3rem;white-space:nowrap}
.ticker span::after{content:"✦";color:var(--red);font-size:.8rem}
@keyframes ticker{to{transform:translateX(-50%)}}
@media (prefers-reduced-motion:reduce){.ticker-track{animation:none;flex-wrap:wrap;width:auto}}

/* ============================================================
   SECTION HEADERS
   ============================================================ */
.sec-head{margin-bottom:3rem;display:grid;gap:1rem;max-width:760px}
.sec-head.center{margin-inline:auto;text-align:center}
.sec-head.center .eyebrow{justify-content:center}

/* ============================================================
   PACKAGE BADGE CARDS  (styled after the print flyers)
   ============================================================ */
.pkg-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:1.6rem;align-items:stretch}
.pkg-card{
  position:relative;display:flex;flex-direction:column;
  background:linear-gradient(165deg,var(--maroon) 0%,var(--maroon-deep) 100%);
  border-radius:var(--radius);
  border:1px solid rgba(255,255,255,.12);
  box-shadow:0 24px 60px rgba(0,0,0,.5), inset 0 1px 0 rgba(255,255,255,.14);
  padding:2.2rem 1.9rem 2rem;
  overflow:hidden;
  transition:transform .25s ease,box-shadow .25s ease;
}
.pkg-card:hover{transform:translateY(-8px);box-shadow:0 34px 80px rgba(225,0,36,.28)}
.pkg-card::before{ /* grunge sheen */
  content:"";position:absolute;inset:0;opacity:.16;pointer-events:none;
  background:
    radial-gradient(400px 200px at 85% 0%,rgba(255,255,255,.5),transparent 60%),
    repeating-linear-gradient(115deg,transparent 0 14px,rgba(255,255,255,.05) 14px 15px);
}
.pkg-marks{
  display:flex;align-items:center;justify-content:center;gap:1rem;
  font-family:var(--font-label);font-weight:700;letter-spacing:.4em;color:#fff;
}
.pkg-marks::before,.pkg-marks::after{content:"× × ×";font-size:.8rem;opacity:.85}
.pkg-name{
  font-family:var(--font-display);text-align:center;font-size:1.9rem;margin:.4rem 0 .2rem;
  text-shadow:2px 3px 0 rgba(0,0,0,.45);
}
.pkg-tag{
  text-align:center;font-family:var(--font-label);font-weight:600;letter-spacing:.22em;
  text-transform:uppercase;font-size:.8rem;color:rgba(255,255,255,.75);margin-bottom:1.4rem;
}
.pkg-list{display:grid;gap:.55rem;margin-bottom:1.8rem;flex:1}
.pkg-list li{
  display:flex;gap:.6rem;align-items:baseline;
  font-family:var(--font-label);font-weight:600;text-transform:uppercase;
  letter-spacing:.08em;font-size:.98rem;color:#fff;
}
.pkg-list li::before{content:"✓";color:#ffd9de;font-weight:700;flex:0 0 auto}
.pkg-list li.is-upgrade{color:#ffd9de}
.pkg-price-row{display:flex;align-items:center;justify-content:space-between;gap:1rem;margin-bottom:1.2rem}
.pkg-price{ /* price tag shape from the flyers */
  position:relative;background:#fff;color:var(--maroon-deep);
  font-family:var(--font-display);font-size:2rem;line-height:1;
  padding:.55rem 1.2rem .5rem;border-radius:12px;
  box-shadow:0 8px 20px rgba(0,0,0,.35);
}
.pkg-price::after{ /* tag hole */
  content:"";position:absolute;right:-11px;top:50%;transform:translateY(-50%);
  width:22px;height:22px;border-radius:50%;border:6px solid #fff;background:transparent;
  box-sizing:border-box;
}
.pkg-duration{font-family:var(--font-label);font-weight:600;letter-spacing:.14em;text-transform:uppercase;font-size:.8rem;color:rgba(255,255,255,.7);text-align:right}
.pkg-card .btn{width:100%}
.pkg-popular{ /* banner */
  position:absolute;top:1.35rem;right:-3.2rem;transform:rotate(38deg);
  background:#fff;color:var(--maroon-deep);
  font-family:var(--font-label);font-weight:700;letter-spacing:.2em;text-transform:uppercase;
  font-size:.72rem;padding:.35rem 3.4rem;box-shadow:0 6px 16px rgba(0,0,0,.4);
}
.pkg-card.is-featured{border-color:rgba(255,255,255,.35);transform:scale(1.03)}
.pkg-card.is-featured:hover{transform:scale(1.03) translateY(-8px)}
.pkg-note{margin-top:1.6rem;text-align:center;color:var(--grey);font-size:.95rem}
@media (max-width:980px){
  .pkg-grid{grid-template-columns:1fr;max-width:520px;margin-inline:auto}
  .pkg-card.is-featured{transform:none}
  .pkg-card.is-featured:hover{transform:translateY(-8px)}
}

/* ============================================================
   PAINT CORRECTION
   ============================================================ */
.pc-teaser{
  background:
    radial-gradient(800px 400px at 15% 20%,rgba(225,0,36,.16),transparent 60%),
    var(--ink-2);
  border-block:1px solid var(--line);
}
.stage-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:1.6rem}
.stage-card{
  background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);
  padding:2rem 1.8rem;position:relative;overflow:hidden;
  transition:transform .25s,border-color .25s;
  display:flex;flex-direction:column;gap:1rem;
}
.stage-card:hover{transform:translateY(-6px);border-color:rgba(225,0,36,.5)}
.stage-num{
  font-family:var(--font-display);font-size:4.2rem;line-height:1;color:transparent;
  -webkit-text-stroke:2px rgba(225,0,36,.65);
}
.stage-card h3{font-size:1.35rem}
.stage-sub{font-family:var(--font-label);font-weight:600;letter-spacing:.18em;text-transform:uppercase;font-size:.82rem;color:var(--red-hot)}
.stage-meta{display:grid;gap:.55rem;padding-top:1rem;border-top:1px solid var(--line);margin-top:auto}
.stage-meta div{display:flex;justify-content:space-between;gap:1rem;font-size:.95rem}
.stage-meta dt{color:var(--grey);font-family:var(--font-label);font-weight:600;letter-spacing:.1em;text-transform:uppercase;font-size:.82rem}
.stage-meta dd{text-align:right;font-weight:600}
.stage-list{display:grid;gap:.45rem}
.stage-list li{display:flex;gap:.6rem;color:#d8d8dc;font-size:.98rem}
.stage-list li::before{content:"—";color:var(--red);flex:0 0 auto}
.correction-bar{height:10px;border-radius:99px;background:rgba(255,255,255,.08);overflow:hidden}
.correction-bar i{display:block;height:100%;background:linear-gradient(90deg,var(--red),var(--red-hot));border-radius:99px;width:var(--fill,60%)}
@media (max-width:980px){.stage-grid{grid-template-columns:1fr}}

/* ---------- before / after slider ---------- */
.ba{
  position:relative;border-radius:var(--radius);overflow:hidden;
  border:1px solid var(--line);aspect-ratio:3/2;user-select:none;
  box-shadow:0 30px 70px rgba(0,0,0,.5);
}
.ba img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.ba-after{clip-path:inset(0 0 0 var(--split,50%))}
.ba-handle{
  position:absolute;top:0;bottom:0;left:var(--split,50%);width:3px;background:#fff;
  transform:translateX(-50%);pointer-events:none;
  box-shadow:0 0 20px rgba(255,255,255,.6);
}
.ba-handle::after{
  content:"◂ ▸";position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);
  background:var(--red);color:#fff;border-radius:999px;padding:.55rem .8rem;
  font-size:.8rem;letter-spacing:.1em;white-space:nowrap;box-shadow:0 8px 24px rgba(225,0,36,.5);
}
.ba-label{
  position:absolute;top:1rem;font-family:var(--font-label);font-weight:700;
  letter-spacing:.24em;text-transform:uppercase;font-size:.8rem;
  background:rgba(11,11,13,.7);padding:.4rem .9rem;border-radius:999px;backdrop-filter:blur(6px);
}
.ba-label.before{left:1rem}
.ba-label.after{right:1rem}
.ba input[type=range]{
  position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:ew-resize;margin:0;
}

/* ============================================================
   GALLERY
   ============================================================ */
.filter-row{display:flex;flex-wrap:wrap;gap:.7rem;margin-bottom:2.2rem}
.filter-btn{
  font-family:var(--font-label);font-weight:600;letter-spacing:.14em;text-transform:uppercase;
  font-size:.88rem;color:var(--grey);background:var(--panel);border:1px solid var(--line);
  border-radius:999px;padding:.6rem 1.3rem;cursor:pointer;transition:all .2s;min-height:44px;
}
.filter-btn:hover{color:var(--white);border-color:rgba(255,255,255,.3)}
.filter-btn.active{background:var(--red);border-color:var(--red);color:#fff}
.gal-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:1.2rem}
.gal-item{
  position:relative;border-radius:16px;overflow:hidden;aspect-ratio:1;
  border:1px solid var(--line);cursor:pointer;
}
.gal-item img{width:100%;height:100%;object-fit:cover;transition:transform .5s ease}
.gal-item:hover img{transform:scale(1.06)}
.gal-item figcaption{
  position:absolute;inset:auto 0 0 0;padding:2.2rem 1.1rem .9rem;
  background:linear-gradient(transparent,rgba(11,11,13,.9));
  font-family:var(--font-label);font-weight:600;letter-spacing:.14em;text-transform:uppercase;font-size:.85rem;
}
.gal-item.hidden{display:none}
@media (max-width:800px){.gal-grid{grid-template-columns:repeat(2,1fr)}}
@media (max-width:480px){.gal-grid{grid-template-columns:1fr}}

/* ============================================================
   TRUST / STATS / REVIEWS
   ============================================================ */
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:1.4rem;text-align:center}
.stat b{font-family:var(--font-display);font-size:clamp(2.4rem,5vw,3.6rem);color:var(--white);display:block}
.stat b .accent{color:var(--red-hot)}
.stat span{font-family:var(--font-label);font-weight:600;letter-spacing:.2em;text-transform:uppercase;font-size:.85rem;color:var(--grey)}
@media (max-width:700px){.stats{grid-template-columns:1fr;gap:2rem}}

.review-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:1.4rem}
.review{
  background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);
  padding:1.8rem;display:flex;flex-direction:column;gap:.9rem;
}
.review .stars{color:#ffb400;letter-spacing:.2em}
.review p{color:#d8d8dc;font-size:1rem}
.review footer{font-family:var(--font-label);font-weight:600;letter-spacing:.12em;text-transform:uppercase;font-size:.85rem;color:var(--grey)}
@media (max-width:900px){.review-grid{grid-template-columns:1fr}}

/* ============================================================
   SERVICE AREAS
   ============================================================ */
.areas{background:var(--ink-2);border-block:1px solid var(--line)}
.area-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:.7rem 1.4rem}
.area-grid li{
  display:flex;align-items:center;gap:.6rem;color:#d8d8dc;
  font-family:var(--font-label);font-weight:600;letter-spacing:.08em;text-transform:uppercase;font-size:.95rem;
}
.area-grid li::before{content:"✦";color:var(--red);font-size:.7rem}
@media (max-width:900px){.area-grid{grid-template-columns:repeat(2,1fr)}}

/* ============================================================
   FAQ
   ============================================================ */
.faq{display:grid;gap:.9rem;max-width:820px}
.faq details{background:var(--panel);border:1px solid var(--line);border-radius:16px;overflow:hidden}
.faq summary{
  cursor:pointer;padding:1.2rem 1.5rem;font-family:var(--font-label);font-weight:600;
  letter-spacing:.06em;text-transform:uppercase;font-size:1.05rem;list-style:none;
  display:flex;justify-content:space-between;align-items:center;gap:1rem;
}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";color:var(--red-hot);font-size:1.5rem;font-family:var(--font-body);transition:transform .2s}
.faq details[open] summary::after{transform:rotate(45deg)}
.faq details p{padding:0 1.5rem 1.3rem;color:var(--grey)}

/* ============================================================
   CTA BAND
   ============================================================ */
.cta-band{
  background:linear-gradient(120deg,var(--maroon-deep),var(--maroon) 55%,#9c0d1c);
  border-radius:calc(var(--radius) + 6px);
  padding:clamp(2.5rem,6vw,4.5rem);text-align:center;
  position:relative;overflow:hidden;
  box-shadow:0 30px 80px rgba(225,0,36,.25);
}
.cta-band::before{
  content:"";position:absolute;inset:0;opacity:.12;
  background:repeating-linear-gradient(115deg,transparent 0 18px,rgba(255,255,255,.35) 18px 19px);
}
.cta-band h2{margin-bottom:.8rem}
.cta-band p{color:#ffd9de;max-width:52ch;margin:0 auto 1.8rem}
.cta-band .btn-white{position:relative}

/* ============================================================
   CONTACT
   ============================================================ */
.contact-grid{display:grid;grid-template-columns:1fr 1fr;gap:3rem;align-items:start}
.contact-info{display:grid;gap:1.4rem}
.contact-line{display:flex;gap:1rem;align-items:baseline}
.contact-line b{font-family:var(--font-label);font-weight:700;letter-spacing:.16em;text-transform:uppercase;font-size:.85rem;color:var(--red-hot);flex:0 0 92px}
.contact-line a:hover{color:var(--red-hot)}
.form{display:grid;gap:1rem;background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);padding:2rem}
.form label{font-family:var(--font-label);font-weight:600;letter-spacing:.14em;text-transform:uppercase;font-size:.82rem;color:var(--grey);display:grid;gap:.45rem}
.form input,.form select,.form textarea{
  background:var(--ink);border:1px solid var(--line);border-radius:12px;color:var(--white);
  font-family:var(--font-body);font-size:1rem;padding:.85rem 1rem;width:100%;
}
.form input:focus,.form select:focus,.form textarea:focus{border-color:var(--red);outline:none}
.form-row{display:grid;grid-template-columns:1fr 1fr;gap:1rem}
@media (max-width:900px){.contact-grid{grid-template-columns:1fr}.form-row{grid-template-columns:1fr}}

/* ============================================================
   FOOTER
   ============================================================ */
.site-footer{border-top:1px solid var(--line);background:var(--ink-2);padding:3.5rem 0 2rem}
.footer-grid{display:grid;grid-template-columns:1.4fr 1fr 1fr 1fr;gap:2.5rem;margin-bottom:2.5rem}
.footer-grid h4{font-family:var(--font-label);font-weight:700;letter-spacing:.2em;text-transform:uppercase;font-size:.85rem;color:var(--red-hot);margin-bottom:1rem}
.footer-grid a{color:var(--grey);display:block;padding:.25rem 0;font-size:.98rem}
.footer-grid a:hover{color:var(--white)}
.footer-brand img{height:74px;margin-bottom:1rem}
.footer-brand p{color:var(--grey);font-size:.95rem;max-width:32ch}
.footer-bottom{border-top:1px solid var(--line);padding-top:1.6rem;display:flex;justify-content:space-between;gap:1rem;flex-wrap:wrap;color:var(--grey);font-size:.88rem}
.socials{display:flex;gap:1rem}
.socials a{font-family:var(--font-label);font-weight:600;letter-spacing:.1em;text-transform:uppercase;font-size:.85rem;color:var(--grey)}
.socials a:hover{color:var(--red-hot)}
@media (max-width:900px){.footer-grid{grid-template-columns:1fr 1fr}}
@media (max-width:520px){.footer-grid{grid-template-columns:1fr}}

/* ---------- page hero (interior pages) ---------- */
.page-hero{
  padding-top:calc(var(--header-h) + clamp(3rem,8vw,5.5rem));
  padding-bottom:clamp(2.5rem,6vw,4rem);
  background:
    radial-gradient(700px 380px at 85% 10%,rgba(225,0,36,.18),transparent 60%),
    var(--ink);
}
.crumbs{font-family:var(--font-label);font-weight:600;letter-spacing:.16em;text-transform:uppercase;font-size:.82rem;color:var(--grey);margin-bottom:1.2rem}
.crumbs a:hover{color:var(--red-hot)}
.crumbs span{color:var(--red)}

/* comparison table */
.compare{width:100%;border-collapse:collapse;background:var(--panel);border-radius:var(--radius);overflow:hidden;border:1px solid var(--line)}
.compare th,.compare td{padding:.95rem 1.1rem;text-align:left;border-bottom:1px solid var(--line);font-size:.98rem}
.compare th{font-family:var(--font-label);font-weight:700;letter-spacing:.14em;text-transform:uppercase;font-size:.85rem;background:rgba(225,0,36,.12)}
.compare td:first-child{color:var(--grey)}
.compare .yes{color:var(--red-hot);font-weight:700}
.compare-scroll{overflow-x:auto;border-radius:var(--radius)}
@media (max-width:700px){.compare th,.compare td{padding:.75rem .7rem;font-size:.88rem}}

/* reveal defaults (GSAP animates in; visible without JS) */
.reveal{opacity:1}
.js .reveal{opacity:0;transform:translateY(34px)}
@media (prefers-reduced-motion:reduce){
  .js .reveal{opacity:1;transform:none}
  *,*::before,*::after{animation-duration:.01ms !important;transition-duration:.01ms !important}
}
