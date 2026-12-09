#!/usr/bin/env python3
"""Build one landing page per development for DH Developers.

Reads the shared brand CSS from the main index.html, writes
<repo>/<slug>/index.html for Keelson Court, Highbury and Casa Viva.
Content follows the per-property marketing strategies (audiences, messages, CTAs)
and the brochure facts already on the main site.
"""
import html, json, re, sys
from pathlib import Path

REPO = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent)
BASE = "https://dh-developers-bay.vercel.app"
WA = "233200584558"
# The pages carry their own copy of the brand styles, so they don't depend on the main page.
BASE_CSS = (Path(__file__).resolve().parent / "lp_base.css").read_text()
# Root-relative image paths so the pages work at /keelson-court, /keelson-court/ and /keelson-court/invest
BASE_CSS = BASE_CSS.replace("url(\"data:", "url(\"data:")
e = html.escape

LP_CSS = r"""
  /* ——— Landing pages ——— */
  .lp-nav .bar { height: 4.25rem; }
  .lp-nav .r { display: flex; align-items: center; gap: 1rem; }
  .lp-nav .tel { font-size: .9375rem; color: var(--ink-2); display: none; }
  .lp-nav .tel:hover { color: var(--umber); }
  @media (min-width: 48rem) { .lp-nav .tel { display: inline; } }
  @media (max-width: 26rem) { .lp-nav .btn { display: inline-flex; padding: 0 .75rem; letter-spacing: .1em; font-size: .75rem; } .lp-nav .lockup .rule, .lp-nav .lockup .word { display: none; } }

  .lp-hero { padding: clamp(1.75rem, 5vw, 3.5rem) 0 0; }
  .lp-grid { display: grid; gap: 2rem; }
  @media (min-width: 60rem) { .lp-grid { grid-template-columns: 1fr 1.12fr; gap: 3.5rem; align-items: center; } }
  .lp-hero h1 { font-size: clamp(2.25rem, 4.8vw, 4rem); line-height: 1.06; margin-top: 1.25rem; max-width: 15ch; transition: opacity .35s var(--ease); }
  .lp-hero .lede { margin-top: 1.25rem; max-width: 30rem; transition: opacity .35s var(--ease); }
  .lp-hero .swap { opacity: 0; }
  .lp-hero .ctas { display: flex; flex-wrap: wrap; gap: .625rem; margin-top: 1.75rem; }
  .chips { margin-top: 1.75rem; }
  .chips p { font-size: .75rem; font-weight: 500; letter-spacing: .16em; text-transform: uppercase; color: var(--ink-2); margin-bottom: .625rem; }
  .chips div { display: flex; flex-wrap: wrap; gap: .375rem; }
  .chips button { height: 2.25rem; padding: 0 .875rem; border: 1px solid var(--line); border-radius: var(--radius); font-size: .875rem; color: var(--ink-2); background: var(--ivory); transition: border-color .25s, background .25s, color .25s; }
  .chips button:hover { border-color: var(--umber); color: var(--umber); }
  .chips button[aria-pressed="true"] { background: var(--umber); border-color: var(--umber); color: var(--ivory); }
  /* Phones: the building comes first, then the message */
  @media (max-width: 59.99rem) {
    .lp-grid { display: flex; flex-direction: column; gap: 0; }
    .lp-grid > div:first-child { display: contents; }
    .lp-hero .place { order: 0; margin-bottom: 1rem; }
    .lp-stage { order: 1; }
    .lp-hero h1 { order: 2; font-size: clamp(2rem, 8.6vw, 2.75rem); margin-top: 1.5rem; }
    .lp-hero .lede { order: 3; margin-top: 1rem; font-size: 1.0625rem; }
    .lp-hero .ctas { order: 4; }
    .lp-hero .ctas .btn { flex: 1 1 auto; padding: 0 1rem; letter-spacing: .12em; }
    .chips { order: 5; }
    .lp-stage .stamp { left: .75rem; top: .75rem; }
    .lp-stage .price-tag { left: .75rem; bottom: .75rem; padding: .5rem .75rem; }
    .lp-stage .price-tag b { font-size: 1.0625rem; }
    .lp-stage .ctrl { right: .75rem; bottom: .75rem; }
  }
  .lp-stage .sketch { aspect-ratio: 4 / 3; }
  @media (min-width: 60rem) { .lp-stage .sketch { aspect-ratio: 5 / 4; } }
  .lp-stage .ctrl { top: auto; bottom: 1rem; left: auto; right: 1rem; translate: none; }
  .lp-stage .price-tag { position: absolute; left: 1rem; bottom: 1rem; z-index: 3; background: var(--ivory); border-radius: var(--radius); padding: .625rem .875rem; line-height: 1.15; }
  .lp-stage .price-tag small { display: block; font-size: .6875rem; font-weight: 500; letter-spacing: .16em; text-transform: uppercase; color: var(--ink-2); }
  .lp-stage .price-tag b { font-weight: 500; font-size: 1.25rem; }

  .why { display: grid; gap: 1rem; }
  @media (min-width: 56rem) { .why { grid-template-columns: 1fr 1fr; gap: 1.5rem; align-items: stretch; } }
  .why .ph { border-radius: var(--radius); overflow: hidden; min-height: 20rem; position: relative; }
  .why .ph img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
  .why ol { display: grid; align-content: center; }
  .why li { display: grid; grid-template-columns: 3rem 1fr; gap: .25rem 1rem; padding: 1.5rem 0; border-top: 1px solid rgba(28,25,20,.18); }
  .why li:last-child { border-bottom: 1px solid rgba(28,25,20,.18); }
  .why .n { font-size: .8125rem; font-weight: 500; letter-spacing: .14em; color: var(--ink-2); padding-top: .3rem; }
  .why h3 { font-family: var(--display); font-weight: 500; font-size: 1.25rem; line-height: 1.25; }
  .why p { color: var(--ink-2); margin-top: .375rem; font-size: .9375rem; }

  .homes-grid { display: grid; gap: 1rem; grid-template-columns: repeat(auto-fill, minmax(15.5rem, 1fr)); }
  @media (min-width: 72rem) { .homes-grid { grid-template-columns: repeat(5, 1fr); gap: .75rem; } .homes-grid .card .b { padding: 1rem; } .homes-grid .card .price { font-size: 1.25rem; } }
  .homes-grid .card.pick { border-color: var(--umber); }

  .ask { display: grid; gap: .75rem; }
  @media (min-width: 48rem) { .ask { grid-template-columns: repeat(3, 1fr); } }
  .ask li { background: var(--sand-tint); border-radius: var(--radius); padding: 1.75rem 1.5rem; }
  .ask .q { font-family: var(--display); font-weight: 500; font-size: 1.125rem; line-height: 1.3; }
  .ask .q::before { content: ""; display: block; width: 1.75rem; height: 1px; background: var(--gold); margin-bottom: 1rem; }
  .ask p { color: var(--ink-2); margin-top: .75rem; font-size: .9375rem; }

  .lp-loc { display: grid; gap: 1rem; }
  @media (min-width: 56rem) { .lp-loc { grid-template-columns: 1fr 2fr; gap: 1.5rem; } }
  .lp-loc ul { display: grid; align-content: start; }
  .lp-loc li { display: flex; justify-content: space-between; gap: 1rem; padding: 1rem 0; border-top: 1px solid var(--line); }
  .lp-loc li:last-child { border-bottom: 1px solid var(--line); }
  .lp-loc li b { font-weight: 500; white-space: nowrap; }
  .lp-loc .addr { font-family: var(--display); font-weight: 500; font-size: 1.25rem; line-height: 1.3; margin-bottom: 1.25rem; }

  .cross { display: grid; gap: .75rem; }
  @media (min-width: 48rem) { .cross { grid-template-columns: 1fr 1fr; } }
  .cross a { display: grid; grid-template-columns: 7rem 1fr auto; gap: 1.25rem; align-items: center; padding: .625rem; border: 1px solid var(--line); border-radius: var(--radius); transition: border-color .3s; }
  .cross a:hover { border-color: var(--stone); }
  .cross img { width: 100%; aspect-ratio: 4/3; object-fit: cover; border-radius: var(--radius); }
  .cross b { display: block; font-family: var(--display); font-weight: 500; font-size: 1.125rem; }
  .cross span { font-size: .875rem; color: var(--ink-2); }

  .lp-foot { background: var(--umber); color: var(--on-dark-2); margin-top: clamp(4rem, 9vw, 6.5rem); padding: 2.5rem 0 calc(2.5rem + var(--bar, 0px)); font-size: .875rem; }
  .lp-foot .wrap { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 1.25rem 2rem; }
  .lp-foot .lockup .rule { background: rgba(253,252,249,.25); }
  .lp-foot .lockup .word { color: var(--ivory); }
  .lp-foot .lockup .word span { color: var(--gold); }
  .lp-foot a:hover { color: var(--ivory); text-decoration: underline; text-underline-offset: 3px; }
  .lp-foot .links { display: flex; flex-wrap: wrap; gap: .5rem 1.5rem; }
  .lp-foot .legal { flex-basis: 100%; padding-top: 1.25rem; border-top: 1px solid rgba(253,252,249,.14); display: flex; flex-wrap: wrap; justify-content: space-between; gap: .5rem 1rem; font-size: .8125rem; }
  .lp-foot .slg { font-family: var(--display); font-weight: 500; letter-spacing: .3em; text-transform: uppercase; color: var(--gold); font-size: .875rem; }

  /* Sticky call-to-action on phones */
  .bar-cta { position: fixed; left: 0; right: 0; bottom: 0; z-index: 60; display: grid; grid-template-columns: 1fr 1fr; gap: .5rem; padding: .625rem .75rem calc(.625rem + env(safe-area-inset-bottom)); background: var(--ivory); border-top: 1px solid var(--line); transform: translateY(110%); transition: transform .4s var(--ease); }
  .bar-cta.show { transform: none; }
  .bar-cta .btn { height: 2.875rem; padding: 0 .75rem; letter-spacing: .12em; }
  @media (min-width: 48rem) { .bar-cta { display: none; } }
  @media (max-width: 47.99rem) { body { --bar: 4.25rem; } }

  .contact form .field.third { grid-column: span 1; }
  @media (min-width: 36rem) { .contact form { grid-template-columns: 1fr 1fr; } }
"""


def card(p, h):
    msg = f"Hi DH Developers, I'm interested in the {p['name']} {h['t'].lower()}" + (f" (guide price {h['price']})" if h.get('price') else "") + ". Please send floor plans and availability."
    return f"""
        <article class="card rv" data-home="{e(h['t'])}">
          <div class="ph"><img src="/images/{h['img']}-sm.webp" width="560" height="448" alt="{e(p['name'])}: {e(h['t'])}" loading="lazy" /><span class="tag">{e(h['badge'])}</span></div>
          <div class="b">
            <span class="meta">{e(p['name'])} · {e(p['area'])}</span>
            <h3>{e(h['t'])}</h3>
            <button type="button" class="plan-link" data-plan="{h['plan']}" data-name="{e(p['name'])} · {e(h['t'])}" data-size="{e(h['tags'][0])}">View floor plan</button>
            <div class="tags">{''.join(f'<span class="tag">{e(t)}</span>' for t in h['tags'])}</div>
            <div class="foot">
              <span class="price"><small>Guide price</small>{e(h.get('price') or 'On request')}</span>
              <a class="sq fill" data-wamsg="{e(msg)}" href="https://wa.me/{WA}" target="_blank" rel="noopener" aria-label="Ask about the {e(p['name'])} {e(h['t'])} on WhatsApp"><svg><use href="#arr"/></svg></a>
            </div>
          </div>
        </article>"""


def page(p):
    t0 = p["tracks"][p["default"]]
    why = "".join(f'<li><span class="n">{i+1:02d}</span><div><h3>{e(a)}</h3><p>{e(b)}</p></div></li>' for i, (a, b) in enumerate(p["why"]))
    asks = "".join(f'<li class="rv{" d" + str(i) if i else ""}"><p class="q">{e(q)}</p><p>{e(a)}</p></li>' for i, (q, a) in enumerate(p["asks"]))
    faqs = "".join(f'<details{" open" if i == 0 else ""}><summary>{e(q)}<span class="sq"><svg><use href="#plus"/></svg></span></summary><p class="a">{e(a)}</p></details>' for i, (q, a) in enumerate(p["faq"]))
    steps = "".join(f'<li><span class="n">{i+1:02d}</span><div><h3>{e(a)}</h3><p>{e(b)}</p></div><span class="big">{e(c)}</span></li>' for i, (a, b, c) in enumerate(p["steps"]))
    kplans = ""
    if p.get("plans"):
        kplans = f"""
    <div class="wrap">
      <div class="k-plans">
        <div class="k-head"><p class="label">{e(p['name'])} · Three ways to pay</p><p class="muted">Every option starts with a $5,000 reservation.</p></div>
        <ul class="k-grid">{''.join(f'<li><span class="n">{l}</span><h3>{e(a)}</h3><b>{e(b)}</b><span class="k">down payment</span><p>{e(c)}</p></li>' for l, (a, b, c) in zip('ABC', p['plans']))}</ul>
      </div>
    </div>"""
    cards = "".join(card(p, h) for h in p["homes"])
    chips = "".join(f'<button type="button" aria-pressed="{str(k == p["default"]).lower()}" data-track="{k}">{e(v["chip"])}</button>' for k, v in p["tracks"].items())
    near = "".join(f"<li><span>{e(a)}</span><b>{e(b)}</b></li>" for a, b in p["near"])
    cross = "".join(f'<a href="/{c["slug"]}" data-cross="{e(c["name"])}"><img src="/images/{c["img"]}-sm.webp" alt="{e(c["alt"])}" loading="lazy" /><span><b>{e(c["name"])}</b><span>{e(c["line"])}</span></span><span class="sq"><svg><use href="#arr"/></svg></span></a>' for c in p["cross"])
    home_opts = "".join(f"<option>{e(h['t'])}</option>" for h in p["homes"]) + "<option>Not sure yet</option>"
    budget_opts = "".join(f"<option>{e(b)}</option>" for b in p["budgets"])
    reason_opts = "".join(f'<option value="{e(v["reason"])}"{" selected" if k == p["default"] else ""}>{e(v["reason"])}</option>' for k, v in p["tracks"].items()) + "<option>Something else</option>"
    intent_opts = "".join(f"<option>{e(i)}</option>" for i in p["intents"])
    url = f"{BASE}/{p['slug']}"
    cfg = {"name": p["name"], "slug": p["slug"], "def": p["default"],
           "tracks": {k: {kk: v[kk] for kk in ("h1", "lede", "cta", "short", "reason", "intent") if kk in v} for k, v in p["tracks"].items()},
           "map": p["map"]}
    gallery = json.dumps(p["rooms"])
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{e(p['title'])}</title>
<meta name="description" content="{e(p['desc'])}" />
<meta name="theme-color" content="#FDFCF9" />
<link rel="icon" type="image/png" href="/images/favicon.png" />
<link rel="canonical" href="{url}" />
<meta property="og:type" content="website" />
<meta property="og:site_name" content="DH Developers" />
<meta property="og:url" content="{url}" />
<meta property="og:title" content="{e(p['title'])}" />
<meta property="og:description" content="{e(p['desc'])}" />
<meta property="og:image" content="{BASE}/images/og-{p['slug']}.jpg" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta property="og:image:alt" content="{e(p['og_alt'])}" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:image" content="{BASE}/images/og-{p['slug']}.jpg" />
<link rel="preload" as="image" href="/images/{p['sketch']}.webp" fetchpriority="high" />
<script>window.va = window.va || function () {{ (window.vaq = window.vaq || []).push(arguments); }};</script>
<script defer src="/_vercel/insights/script.js"></script>
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600&family=Hanken+Grotesk:wght@300;400;500&display=swap" rel="stylesheet" />
<style>{BASE_CSS}{LP_CSS}</style>
<script>document.documentElement.classList.add("js");</script>
</head>
<body data-project="{e(p['name'])}">
<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <symbol id="arr" viewBox="0 0 14 14"><path d="M3 11L11 3M5 3h6v6" fill="none" stroke="currentColor" stroke-width="1.5"/></symbol>
  <symbol id="plus" viewBox="0 0 14 14"><path d="M7 1v12M1 7h12" fill="none" stroke="currentColor" stroke-width="1.5"/></symbol>
  <symbol id="wa" viewBox="0 0 14 14"><path d="M7 1.2a5.8 5.8 0 0 0-5 8.7L1.3 12.8l3-.8A5.8 5.8 0 1 0 7 1.2z" fill="none" stroke="currentColor" stroke-width="1.3"/></symbol>
</svg>

<header class="nav lp-nav">
  <div class="wrap bar">
    <a href="#top" class="lockup" aria-label="DH Developers, back to top">
      <img src="/images/dh-mark.png" alt="DH Developers" width="48" height="26" />
      <span class="rule" aria-hidden="true"></span>
      <span class="word"><b>DH</b><span>DEVELOPERS</span></span>
    </a>
    <div class="r">
      <a class="tel" href="tel:+233200584558">+233 200 584 558</a>
      <a class="btn btn-solid js-cta js-short" href="#enquire">{e(t0.get('short', t0['cta']))}</a>
    </div>
  </div>
</header>

<dialog class="plan-dlg" id="plan-dlg" aria-labelledby="plan-title">
  <div class="top"><h3 class="caps-head" id="plan-title">Floor plan</h3><button type="button" class="sq" id="plan-close" aria-label="Close floor plan"><svg viewBox="0 0 14 14"><path d="M2 2l10 10M12 2L2 12" fill="none" stroke="currentColor" stroke-width="1.5"/></svg></button></div>
  <img id="plan-img" src="" alt="" />
  <div class="bot"><span>Layouts are indicative and can change during construction.</span><a class="btn btn-solid" id="plan-wa" href="https://wa.me/{WA}" target="_blank" rel="noopener">Ask about this home<svg><use href="#arr"/></svg></a></div>
</dialog>

<main id="top">
  <section class="lp-hero" aria-label="{e(p['name'])}">
    <div class="wrap lp-grid">
      <div>
        <p class="place"><span class="caps-head">{e(p['name'])}</span><span class="where">{e(p['where'])}</span><span class="from">From {e(p['from'])}</span></p>
        <h1 id="lp-h1">{e(t0['h1'])}</h1>
        <p class="lede muted" id="lp-lede">{e(t0['lede'])}</p>
        <div class="ctas">
          <a class="btn btn-solid js-cta" href="#enquire">{e(t0['cta'])}<svg><use href="#arr"/></svg></a>
          <a class="btn btn-line" id="hero-wa" href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp us</a>
        </div>
        <div class="chips" role="group" aria-labelledby="chips-l"><p id="chips-l">I'm buying</p><div>{chips}</div></div>
      </div>
      <div class="stage lp-stage" id="stage">
        <div class="sketch" aria-label="{e(p['name'])}, from sketch to render">
          <div class="slide on" id="slide">
            <div class="drift">
              <img class="ghost" src="/images/{p['sketch']}.webp" alt="" aria-hidden="true" />
              <img class="sk" src="/images/{p['sketch']}.webp" alt="Pencil sketch of {e(p['name'])}" fetchpriority="high" />
              <img class="rd" src="/images/{p['render']}.webp" alt="{e(p['render_alt'])}" />
            </div>
            <span class="level" aria-hidden="true"></span>
            <span class="wipe" aria-hidden="true"></span>
          </div>
        </div>
        <span class="tag stamp"><span class="s1">Drawn before it's built</span><span class="s2" aria-hidden="true">Built as it was drawn</span></span>
        <span class="price-tag"><small>{e(p['tag_k'])}</small><b>{e(p['tag_v'])}</b></span>
        <div class="ctrl"><button type="button" class="sq" id="h-pause" aria-label="Pause"><svg viewBox="0 0 14 14"><path id="h-pi" d="M4 2v10M10 2v10" fill="none" stroke="currentColor" stroke-width="1.5"/></svg></button></div>
      </div>
    </div>
    <div class="wrap">
      <div class="figures">{''.join(f'<div class="rv{" d" + str(i) if i else ""}"><b{" data-count" if c else ""}>{e(a)}</b><span>{e(b)}</span></div>' for i, (a, b, c) in enumerate(p['figures']))}</div>
    </div>
  </section>

  <section class="block" id="why">
    <div class="wrap">
      <div class="head">
        <div class="rv"><p class="label eyebrow">Why {e(p['name'])}</p><h2 class="h2">{e(p['why_h'])}</h2></div>
        <p class="muted rv d1">{e(p['why_p'])}</p>
      </div>
      <div class="why">
        <div class="ph rv" data-px><img src="/images/{p['why_img']}.webp" alt="{e(p['why_alt'])}" loading="lazy" /></div>
        <ol class="rv d1">{why}</ol>
      </div>
    </div>
  </section>

  <section class="block sand" id="homes">
    <div class="wrap">
      <div class="head">
        <div class="rv"><p class="label eyebrow">Homes &amp; prices</p><h2 class="h2">{e(p['homes_h'])}</h2></div>
        <p class="muted rv d1">{e(p['homes_p'])}</p>
      </div>
      <div class="homes-grid">{cards}</div>
      <p class="rail-note" style="margin-top:1.25rem">{e(p['price_note'])}</p>
    </div>
  </section>

  <section class="block" id="inside">
    <div class="wrap">
      <div class="head">
        <div class="rv"><p class="label eyebrow">Inside</p><h2 class="h2">{e(p['inside_h'])}</h2></div>
        <p class="muted rv d1">{e(p['inside_p'])}</p>
      </div>
      <div class="inside rv">
        <div class="mosaic" id="mosaic"></div>
        <div class="viewer"><img id="v-img" src="/images/{p['rooms'][0][0]}.webp" alt="{e(p['rooms'][0][2])}" loading="lazy" /><span class="tag" id="v-cap" aria-live="polite">{e(p['rooms'][0][1])}</span><span class="count" id="v-count"></span></div>
      </div>
    </div>
  </section>

  <section class="block" id="questions" style="padding-top:0">
    <div class="wrap">
      <div class="head">
        <div class="rv"><p class="label eyebrow">Before you decide</p><h2 class="h2">{e(p['asks_h'])}</h2></div>
        <p class="muted rv d1">{e(p['asks_p'])}</p>
      </div>
      <ul class="ask">{asks}</ul>
    </div>
  </section>

  <section class="block sand plan" id="payment">
    <div class="wrap grid">
      <div class="intro rv">
        <p class="label eyebrow">Payment plan</p>
        <h2 class="h2">{e(p['pay_h'])}</h2>
        <p class="muted">{e(p['pay_p'])}</p>
        <a class="btn btn-solid js-cta" href="#enquire">{e(t0['cta'])}<svg><use href="#arr"/></svg></a>
      </div>
      <div class="rv"><ol class="steps">{steps}</ol></div>
    </div>{kplans}
  </section>

  <section class="block" id="location">
    <div class="wrap">
      <div class="head">
        <div class="rv"><p class="label eyebrow">Location</p><h2 class="h2">{e(p['loc_h'])}</h2></div>
        <p class="muted rv d1">{e(p['loc_p'])}</p>
      </div>
      <div class="lp-loc rv">
        <div><p class="addr">{e(p['address'])}</p><ul>{near}</ul></div>
        <div class="map">
          <iframe id="map" title="Map of {e(p['name'])}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
          <a class="btn btn-solid map-open" id="map-open" href="#" target="_blank" rel="noopener">Open in Google Maps<svg><use href="#arr"/></svg></a>
        </div>
      </div>
    </div>
  </section>

  <section class="block" id="faq" style="padding-top:0">
    <div class="wrap faq-grid">
      <aside class="rv">
        <p class="label eyebrow">Questions</p>
        <h2 class="h2">Asked often, answered plainly.</h2>
        <p class="muted">Anything else? A real person replies on WhatsApp.</p>
        <a class="btn btn-solid" id="faq-wa" href="https://wa.me/{WA}" target="_blank" rel="noopener">Ask us<svg><use href="#arr"/></svg></a>
      </aside>
      <div class="rv d1">{faqs}</div>
    </div>
  </section>

  <section id="enquire" aria-label="Enquire">
    <div class="wrap">
      <div class="contact rv">
        <div class="ph" data-px>
          <img src="/images/{p['form_img']}.webp" alt="{e(p['form_alt'])}" loading="lazy" />
          <dl class="info">
            <div><dt>Phone</dt><dd><a href="tel:+233200584558">+233 200 584 558</a> · <a href="tel:+233200440730">+233 200 440 730</a></dd></div>
            <div><dt>Sales office</dt><dd>No. 3 Bamboo St, East Legon, Accra. Visits by appointment.</dd></div>
          </dl>
        </div>
        <form id="lead-form">
          <p class="label eyebrow">{e(p['name'])}</p>
          <h2 id="form-h">{e(p['form_h'])}</h2>
          <p class="muted">{e(p['form_p'])}</p>
          <label class="field"><span>Phone (required)</span><input name="phone" type="tel" autocomplete="tel" placeholder="+233" required pattern="[0-9 +\\(\\)\\-]{{9,}}" /></label>
          <label class="field half"><span>Name</span><input name="name" autocomplete="name" /></label>
          <label class="field half"><span>Email</span><input name="email" type="email" autocomplete="email" placeholder="you@example.com" /></label>
          <label class="field half"><span>Home</span><select name="home" id="f-home">{home_opts}</select></label>
          <label class="field half"><span>Budget</span><select name="budget"><option value="">Choose a range</option>{budget_opts}<option>Prefer to discuss</option></select></label>
          <label class="field half"><span>Main reason</span><select name="reason" id="f-reason">{reason_opts}</select></label>
          <label class="field half"><span>When</span><select name="when"><option>Ready now</option><option>Within 3 months</option><option>3–12 months</option><option>Just exploring</option></select></label>
          <label class="field"><span>I'd like to</span><select name="intent" id="f-intent">{intent_opts}</select></label>
          <label class="field"><span>Anything else</span><textarea name="msg" placeholder="{e(p['msg_ph'])}"></textarea></label>
          <label class="consent"><input type="checkbox" name="consent" required /><span>I agree that DH Developers may contact me by phone, WhatsApp or email about this enquiry. We won't share your details.</span></label>
          <button class="btn btn-solid" type="submit">Send on WhatsApp<svg><use href="#arr"/></svg></button>
          <p class="note">{e(p['reply'])} Prefer to call? <a href="tel:+233200584558" style="text-decoration:underline">+233 200 584 558</a></p>
        </form>
      </div>
    </div>
  </section>

  <section class="block" aria-label="Our other developments" style="padding-bottom:0">
    <div class="wrap">
      <p class="label eyebrow rv" style="margin-bottom:1.5rem">{e(p['cross_h'])}</p>
      <div class="cross rv">{cross}</div>
    </div>
  </section>
</main>

<footer class="lp-foot">
  <div class="wrap">
    <a href="#top" class="lockup" aria-label="DH Developers, back to top"><img src="/images/dh-mark-flat.png" alt="DH Developers" width="48" height="26" /><span class="rule" aria-hidden="true"></span><span class="word"><b>DH</b><span>DEVELOPERS</span></span></a>
    <span class="slg">The Gold Standard</span>
    <div class="links">
      <a href="https://wa.me/{WA}" id="foot-wa" target="_blank" rel="noopener">WhatsApp</a>
      <a href="tel:+233200440730">+233 200 440 730</a>
      <a href="https://instagram.com/dhdevelopersgh" target="_blank" rel="noopener">@dhdevelopersgh</a>
    </div>
    <div class="legal"><span>© 2026 DH Developers, formerly Daimler Homes. Accra, Ghana.</span><span>Renders and sketches are artist's impressions. Prices are guides and can change.</span></div>
  </div>
</footer>

<div class="bar-cta" id="bar-cta">
  <a class="btn btn-line" id="bar-wa" href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp</a>
  <a class="btn btn-solid js-cta js-short" href="#enquire">{e(t0.get('short', t0['cta']))}</a>
</div>

<script>const LP = {json.dumps(cfg, ensure_ascii=False)}; const ROOMS = {gallery};</script>
<script>{JS}</script>
</body>
</html>
"""


JS = r"""
(() => {
  const WA = "233200584558";
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const still = matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* Audience: /keelson-court/invest or ?track=invest. Unknown values fall back to the default. */
  const q = new URLSearchParams(location.search);
  const seg = location.pathname.replace(/\/+$/, "").split("/")[2] || "";
  let track = [q.get("track"), seg].map(v => (v || "").toLowerCase()).find(v => LP.tracks[v]) || LP.def;

  /* Lead source: remember the post or ad (?utm_source=instagram&utm_campaign=...&utm_content=...) */
  const SRC_KEY = "dh_src";
  const fresh = ["utm_source", "utm_medium", "utm_campaign", "utm_content", "ref"].reduce((o, k) => (q.get(k) ? { ...o, [k]: q.get(k).slice(0, 60) } : o), {});
  try { if (Object.keys(fresh).length) sessionStorage.setItem(SRC_KEY, JSON.stringify(fresh)); } catch (e) {}
  const src = (() => { try { return JSON.parse(sessionStorage.getItem(SRC_KEY)) || {}; } catch (e) { return {}; } })();
  const refTag = () => [LP.name, track, src.ref || src.utm_source, src.utm_campaign, src.utm_content].filter(Boolean).join(" / ");
  const track_ = (name, data = {}) => {
    const payload = { project: LP.name, audience: track, ...data, source: src.utm_source || src.ref || "direct", campaign: src.utm_campaign || "" };
    try { window.va && window.va("event", { name, data: payload }); } catch (e) {}
    (window.dataLayer = window.dataLayer || []).push({ event: name, ...payload });
  };
  const wa = text => `https://wa.me/${WA}?text=${encodeURIComponent(text + `\n\n(Ref: ${refTag()})`)}`;
  const openWa = (text, placement, extra = {}) => { track_("whatsapp_click", { placement, ...extra }); window.open(wa(text), "_blank", "noopener"); };
  const hello = () => `Hi DH Developers, I'm interested in ${LP.name}.`;
  const bindWa = (el, placement, msg) => { if (!el) return; el.addEventListener("click", ev => { ev.preventDefault(); openWa(typeof msg === "function" ? msg() : msg, placement); }); };
  bindWa($("#hero-wa"), "hero", hello); bindWa($("#faq-wa"), "faq", () => `Hi DH Developers, I have a question about ${LP.name}.`);
  bindWa($("#foot-wa"), "footer", hello); bindWa($("#bar-wa"), "sticky_bar", hello);
  $$('a[href^="tel:"]').forEach(a => a.addEventListener("click", () => track_("call_click", { number: a.getAttribute("href").slice(4) })));
  $$("[data-cross]").forEach(a => a.addEventListener("click", () => track_("cross_click", { to: a.dataset.cross })));

  /* Audience switch: headline, lede, CTA label and the form's defaults follow the buyer */
  const h1 = $("#lp-h1"), lede = $("#lp-lede"), fReason = $("#f-reason"), fIntent = $("#f-intent");
  const setCtas = t => $$(".js-cta").forEach(a => { const svg = a.querySelector("svg"); a.textContent = a.classList.contains("js-short") ? (t.short || t.cta) : t.cta; if (svg) a.append(svg); });
  const applyTrack = (k, animate) => {
    track = k; const t = LP.tracks[k];
    $$(".chips button").forEach(b => b.setAttribute("aria-pressed", b.dataset.track === k));
    const swap = () => { h1.textContent = t.h1; lede.textContent = t.lede; h1.classList.remove("swap"); lede.classList.remove("swap"); };
    if (animate && !still) { h1.classList.add("swap"); lede.classList.add("swap"); setTimeout(swap, 300); } else swap();
    setCtas(t);
    fReason.value = t.reason;
    if ([...fIntent.options].some(o => o.text === t.intent)) fIntent.value = t.intent;
  };
  $$(".chips button").forEach(b => b.addEventListener("click", () => {
    applyTrack(b.dataset.track, true); track_("audience_select", { to: b.dataset.track });
    const u = new URL(location.href); u.pathname = `/${LP.slug}/${b.dataset.track}`; u.searchParams.delete("track"); history.replaceState(null, "", u);
  }));
  applyTrack(track, false);
  track_("lp_view", { path: location.pathname });
  $$(".js-cta").forEach(a => a.addEventListener("click", () => track_("cta_click", { cta: a.textContent.trim() })));

  /* Hero: sketch rises floor by floor, then the render wipes in. Loops; pausable. */
  const stage = $("#stage"), slide = $("#slide"); let paused = still, loopT, proofT;
  const play = () => {
    clearTimeout(loopT); clearTimeout(proofT);
    slide.classList.remove("on"); void slide.offsetWidth; slide.classList.add("on");
    stage.classList.remove("proofed"); proofT = setTimeout(() => stage.classList.add("proofed"), still ? 0 : 5000);
    if (!paused) loopT = setTimeout(play, 13000);
  };
  const pb = $("#h-pause");
  const setPause = on => { paused = on; pb.setAttribute("aria-label", on ? "Play" : "Pause"); $("#h-pi").setAttribute("d", on ? "M4 2l8 5-8 5z" : "M4 2v10M10 2v10"); if (on) clearTimeout(loopT); else play(); };
  pb.addEventListener("click", () => setPause(!paused));
  if (still) { stage.classList.add("proofed"); setPause(true); } else play();

  /* Home cards: WhatsApp, floor plans, and preselect the home in the form */
  $$(".card a.sq").forEach(a => a.addEventListener("click", ev => { ev.preventDefault(); openWa(a.dataset.wamsg, "home_card", { home: $("h3", a.closest(".card")).textContent }); }));
  const dlg = $("#plan-dlg"); let planName = "";
  document.addEventListener("click", ev => {
    const b = ev.target.closest(".plan-link"); if (!b) return;
    planName = b.dataset.name;
    $("#plan-img").src = `/images/plan-${b.dataset.plan}.webp`;
    $("#plan-img").alt = `Floor plan: ${b.dataset.name}, ${b.dataset.size}`;
    $("#plan-title").textContent = `${b.dataset.name} · ${b.dataset.size}`;
    const home = b.closest(".card").dataset.home; const fh = $("#f-home"); if (fh) fh.value = home;
    track_("floorplan_view", { home: b.dataset.name });
    dlg.showModal();
  });
  $("#plan-close").addEventListener("click", () => dlg.close());
  dlg.addEventListener("click", ev => { if (ev.target === dlg) dlg.close(); });
  $("#plan-wa").addEventListener("click", ev => { ev.preventDefault(); openWa(`Hi DH Developers, I've seen the floor plan for the ${planName}. Please send availability.`, "floorplan", { home: planName }); });

  /* Inside: thumbnails and a large viewer */
  const mosaic = $("#mosaic"), vImg = $("#v-img"), vCap = $("#v-cap"), vCount = $("#v-count");
  let cur = -1;
  const show = i => {
    if (i === cur) return; cur = i;
    thumbs.forEach((b, j) => j === i ? b.setAttribute("aria-current", "true") : b.removeAttribute("aria-current"));
    vImg.style.opacity = 0;
    setTimeout(() => { vImg.src = "/images/" + ROOMS[i][0] + ".webp"; vImg.alt = ROOMS[i][2]; vCap.textContent = ROOMS[i][1]; vCount.textContent = String(i + 1).padStart(2, "0") + " / " + String(ROOMS.length).padStart(2, "0"); vImg.style.opacity = 1; }, 200);
  };
  mosaic.style.gridTemplateColumns = ROOMS.length <= 4 ? "repeat(2, 1fr)" : "";
  mosaic.innerHTML = ROOMS.map((r, i) => `<button type="button" aria-label="Show ${r[1].toLowerCase()} image ${i + 1}"><img src="/images/${r[0]}-sm.webp" alt="${r[2]}" loading="lazy" /></button>`).join("");
  const thumbs = $$("button", mosaic);
  thumbs.forEach((b, i) => { b.addEventListener("click", () => show(i)); b.addEventListener("mouseenter", () => { if (matchMedia("(hover:hover)").matches) show(i); }); });
  show(0);

  /* Map loads when it comes near the screen */
  const map = $("#map"), qq = encodeURIComponent(LP.map);
  $("#map-open").href = `https://www.google.com/maps/search/?api=1&query=${qq}`;
  const mio = new IntersectionObserver(es => { if (es[0].isIntersecting) { map.src = `https://maps.google.com/maps?q=${qq}&z=15&output=embed`; mio.disconnect(); } }, { rootMargin: "300px" });
  mio.observe(map);

  /* Lead form → WhatsApp, with every answer the sales team qualifies on */
  $("#lead-form").addEventListener("submit", ev => {
    ev.preventDefault();
    const d = new FormData(ev.target);
    const lines = [`Hi DH Developers, I'd like to ${d.get("intent").toLowerCase()} at ${LP.name}.`];
    if (d.get("name")) lines.push(`Name: ${d.get("name")}`);
    lines.push(`Phone: ${d.get("phone")}`);
    if (d.get("email")) lines.push(`Email: ${d.get("email")}`);
    lines.push(`Home: ${d.get("home")}`);
    if (d.get("budget")) lines.push(`Budget: ${d.get("budget")}`);
    lines.push(`Main reason: ${d.get("reason")}`, `Timing: ${d.get("when")}`);
    if (d.get("msg")) lines.push(d.get("msg"));
    openWa(lines.join("\n"), "lead_form", { intent: d.get("intent"), home: d.get("home"), budget: d.get("budget"), reason: d.get("reason"), when: d.get("when") });
    track_("lead_submit", { intent: d.get("intent"), home: d.get("home") });
  });

  /* Sticky bar on phones: after the hero, hidden while the form is on screen */
  const bar = $("#bar-cta"), hero = $(".lp-hero"), form = $("#enquire");
  let pastHero = false, atForm = false;
  const sync = () => bar.classList.toggle("show", pastHero && !atForm);
  new IntersectionObserver(es => { pastHero = !es[0].isIntersecting; sync(); }).observe(hero);
  new IntersectionObserver(es => { atForm = es[0].isIntersecting; sync(); }, { threshold: .15 }).observe(form);

  /* Figures count up */
  const countUp = el => {
    const raw = el.textContent, m = raw.match(/[\d,]+/); if (!m || still) return;
    const end = +m[0].replace(/,/g, ""), t0 = performance.now(), dur = 1400;
    const tick = t => { const k = Math.min(1, (t - t0) / dur), v = Math.round(end * (1 - Math.pow(1 - k, 3)));
      el.textContent = raw.replace(m[0], v.toLocaleString("en-US")); if (k < 1) requestAnimationFrame(tick); };
    requestAnimationFrame(tick);
  };
  const cio = new IntersectionObserver(es => es.forEach(en => { if (en.isIntersecting) { countUp(en.target); cio.unobserve(en.target); } }), { threshold: .6 });
  $$("[data-count]").forEach(el => cio.observe(el));

  /* Parallax */
  const pxs = $$("[data-px]");
  if (!still && pxs.length) {
    let ticking = false;
    const px = () => { ticking = false; const vh = innerHeight; pxs.forEach(el => { const r = el.getBoundingClientRect(); if (r.bottom < 0 || r.top > vh) return; const p = (r.top + r.height / 2 - vh / 2) / vh; el.style.setProperty("--py", (p * -8).toFixed(2) + "%"); }); };
    addEventListener("scroll", () => { if (!ticking) { ticking = true; requestAnimationFrame(px); } }, { passive: true }); px();
  }

  /* Gold cursor + ripples (mouse and trackpad only) */
  if (matchMedia("(hover: hover) and (pointer: fine)").matches) {
    const root = document.documentElement; root.classList.add("cur");
    const dot = document.createElement("div"), ring = document.createElement("div"); dot.className = "cur-dot"; ring.className = "cur-ring";
    const cv = document.createElement("canvas"); cv.id = "ripples"; document.body.append(cv, ring, dot);
    const ctx = cv.getContext("2d"); let dpr = 1;
    const size = () => { dpr = Math.min(2, devicePixelRatio || 1); cv.width = innerWidth * dpr; cv.height = innerHeight * dpr; cv.style.width = innerWidth + "px"; cv.style.height = innerHeight + "px"; };
    size(); addEventListener("resize", size);
    let mx = -100, my = -100, rx = -100, ry = -100, lx = 0, ly = 0, lt = 0, running = false;
    const ripples = [];
    const add = (x, y, big) => { if (!still) ripples.push({ x, y, t: performance.now(), max: big ? 70 : 34, life: big ? 1100 : 900 }); };
    const loop = t => {
      rx += (mx - rx) * (still ? 1 : .18); ry += (my - ry) * (still ? 1 : .18);
      dot.style.transform = `translate(${mx}px,${my}px)`; ring.style.transform = `translate(${rx}px,${ry}px)`;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, innerWidth, innerHeight);
      for (let i = ripples.length - 1; i >= 0; i--) {
        const r = ripples[i], k = Math.max(0, (t - r.t) / r.life); if (k >= 1) { ripples.splice(i, 1); continue; }
        const e = 1 - Math.pow(1 - k, 3);
        ctx.beginPath(); ctx.arc(r.x, r.y, 3 + r.max * e, 0, Math.PI * 2);
        ctx.strokeStyle = `rgba(198,161,78,${(.75 * (1 - k)).toFixed(3)})`; ctx.lineWidth = 1.5; ctx.stroke();
      }
      if (ripples.length || Math.abs(mx - rx) + Math.abs(my - ry) > .2) requestAnimationFrame(loop); else running = false;
    };
    const kick = () => { if (!running) { running = true; requestAnimationFrame(loop); } };
    addEventListener("mousemove", ev => {
      mx = ev.clientX; my = ev.clientY; root.classList.add("cur-on");
      const now = performance.now();
      if (Math.hypot(mx - lx, my - ly) > 26 || now - lt > 140) { add(mx, my); lx = mx; ly = my; lt = now; }
      ring.classList.toggle("hot", !!ev.target.closest("a, button, select, input, textarea, label, summary, [role=button]"));
      kick();
    }, { passive: true });
    addEventListener("mousedown", ev => { add(ev.clientX, ev.clientY, true); kick(); });
    document.addEventListener("mouseleave", () => root.classList.remove("cur-on"));
  }

  /* Slow reveals */
  const io = new IntersectionObserver(es => es.forEach(en => { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } }), { threshold: .12, rootMargin: "0px 0px -6% 0px" });
  $$(".rv").forEach(el => io.observe(el));
})();
"""

K_HOMES = [
    dict(t="Studio apartment", img="keelson-living-balcony", plan="k-studio", tags=["31–45 m²", "Studio"], price="$95,000", badge="Award winner"),
    dict(t="1-bed apartment", img="keelson-bedroom-niche", plan="k-1bed", tags=["64–70 m²", "1 bedroom"], price="$120,000", badge="Award winner"),
    dict(t="2-bed apartment", img="keelson-open-plan", plan="k-2bed", tags=["89–95 m²", "2 bedrooms"], price="$195,000", badge="Award winner"),
    dict(t="3-bed penthouse", img="keelson-render", plan="k-3ph", tags=["175 m²", "3 bed + study"], badge="Penthouse"),
    dict(t="2-bed duplex penthouse", img="keelson-living-lit", plan="k-2ph", tags=["185 m²", "2 bed + office"], price="$320,000", badge="Penthouse"),
]
H_HOMES = [
    dict(t="Studio apartment", img="highbury-apartments", plan="h-studio", tags=["40 m²", "Studio"], price="$75,000", badge="Off-plan"),
    dict(t="1-bed apartment", img="highbury-kitchen", plan="h-1bed", tags=["50 m²", "1 bedroom"], price="$99,000", badge="Off-plan"),
    dict(t="2-bed apartment", img="highbury-bedroom", plan="h-2bed", tags=["80 m²", "2 bedrooms"], price="$169,000", badge="Off-plan"),
    dict(t="3-bed detached home", img="highbury-homes-day", plan="h-3bed", tags=["210 m²", "3 bedrooms"], price="$320,000", badge="Detached"),
    dict(t="4-bed detached home", img="highbury-homes-night", plan="h-4bed", tags=["270 m²", "4 bedrooms"], price="$350,000", badge="Detached"),
]
C_HOMES = [
    dict(t="Studio apartment", img="casaviva-living", plan="c-studio", tags=["50 m²", "Studio"], price="$120,000", badge="Off-plan"),
    dict(t="1-bed apartment", img="casaviva-bedroom", plan="c-1bed", tags=["65–75 m²", "1 bedroom"], price="$165,000", badge="Off-plan"),
    dict(t="2-bed apartment", img="casaviva-kitchen", plan="c-2bed", tags=["100–125 m²", "2 bedrooms"], price="$240,000", badge="Off-plan"),
    dict(t="3-bed townhome", img="casaviva-render", plan="c-3th", tags=["160 m²", "3 bedrooms"], price="$450,000", badge="Townhome"),
    dict(t="4-bed townhome", img="casaviva-townhome-dining", plan="c-4th", tags=["220 m²", "4 bedrooms"], price="$620,000", badge="Townhome"),
]
X_K = dict(slug="keelson-court", name="Keelson Court", img="keelson-render", alt="Render of Keelson Court at dusk", line="East Legon apartments, from ₵1.4M")
X_H = dict(slug="highbury", name="Highbury", img="highbury-homes-day", alt="Render of Highbury's detached homes", line="Gated family community, from $75,000")
X_C = dict(slug="casa-viva", name="Casa Viva", img="casaviva-front", alt="Render of Casa Viva among trees", line="Airport Residential, from $120,000")
STEPS_HC = [
    ("Reserve", "A reservation fee holds your home at today's price.", "$5,000"),
    ("Deposit", "An initial deposit on the offer price.", "20%"),
    ("Balance", "Spread over the build on an off-plan payment plan.", "Up to 3 yrs"),
    ("Keys", "Collect your keys at handover.", "Yours"),
]
FAQ_OFFPLAN = ("What does buying off-plan mean?", "You reserve a home before it's finished and pay in stages while it's built, at today's price.")

PAGES = [
    dict(
        slug="keelson-court", name="Keelson Court", area="East Legon",
        title="Keelson Court, East Legon · DH Developers",
        desc="Award-winning apartments in East Legon, from studios to penthouses. Reserve with $5,000 and pay in stages while it's built.",
        og_alt="Render of Keelson Court at dusk",
        where="Nii Kotey Amlin Street, East Legon", from_="", sketch="keelson-sketch", render="keelson-render", render_alt="Render of Keelson Court at dusk",
        tag_k="African Property Awards", tag_v="Winner",
        default="live",
        tracks={
            "live": dict(chip="To live in", h1="Your own place in East Legon.", lede="Pay as it's built, not two years of rent up front. Studios to penthouses, with a pool and rooftop lounge, a gym and a concierge downstairs.", cta="Book a viewing", reason="To live in", intent="Book a viewing"),
            "invest": dict(chip="To rent out", h1="A Keelson Court studio works while you do.", lede="Managed, secure and in demand. Approved for short and long-term lettings, with furnishing packages ready for your first tenant.", cta="Get the numbers", reason="Rental income", intent="Get prices and a rental example"),
            "abroad": dict(chip="From abroad", h1="Your East Legon base.", lede="Lived in when you're home, let when you're not. About 13 minutes from the airport, with live video tours at a time that suits you.", cta="Book a video tour", reason="A base for when I'm home", intent="Book a video tour"),
            "company": dict(chip="For staff", h1="Staff housing that runs itself.", lede="Several 1 and 2-bed apartments in one managed building: secure, close to work, with a gym, pool and restaurant on site.", cta="Request a proposal", reason="Housing for staff", intent="Request a multi-unit proposal"),
        },
        intents=["Book a viewing", "Book a video tour", "Get prices and a rental example", "Request a multi-unit proposal", "Start a reservation", "Ask a question"],
        budgets=["Under $100,000", "$100,000–$200,000", "$200,000–$350,000", "Over $350,000"],
        figures=[("5", "Home types, studio to penthouse", True), ("10", "Storeys in East Legon", True), ("$5,000", "Reserves a unit", True), ("13 min", "From the airport", False)],
        why_h="Four sizes of life, one award-winning address.",
        why_p="Winner of Best Apartment/Condominium Development in Ghana at the African Property Awards.",
        why_img="keelson-render", why_alt="Render of Keelson Court at dusk",
        why=[("From a first studio to a family penthouse", "Studios, 1 and 2-bed apartments on floors one to five, with 2 and 3-bed penthouses above."),
             ("A building that runs itself", "Concierge, lifts and backup power, so the building keeps working when you're busy or away."),
             ("Downstairs, upstairs", "A pool and rooftop lounge, a gym, a restaurant and a dental clinic, all in the building."),
             ("In the middle of East Legon", "Near banks, malls, restaurants and international schools, about 13 minutes from the airport.")],
        homes_h="Real numbers, up front.", homes_p="Every Keelson Court home with its size and guide price. Tap the arrow and we reply on WhatsApp with floor plans and availability.",
        price_note="Guide prices are averages across layouts from our current brochure. Prices can change, so confirm with us.",
        homes=K_HOMES,
        inside_h="Every room, considered.", inside_p="Marble floors, handleless kitchens, backlit feature walls and en-suite baths.",
        rooms=[["keelson-living-balcony", "Living", "Keelson Court living room with ring pendant, backlit TV wall and doors to the balcony"],
               ["keelson-kitchen-wide", "Kitchen", "Keelson Court handleless charcoal kitchen with marble waterfall counter"],
               ["keelson-bedroom-niche", "Bedroom", "Keelson Court bedroom with a lit display niche above the bed"],
               ["keelson-open-plan", "Open plan", "Keelson Court open-plan living and kitchen with marble floors"],
               ["keelson-bedroom-ensuite", "Bedroom", "Keelson Court bedroom with floating console and a view into the en-suite"],
               ["keelson-shower", "Bath", "Keelson Court walk-in shower room with backlit mirror"],
               ["keelson-living-lit", "Living", "Keelson Court living room with linear light strips and a backlit media wall"],
               ["keelson-bedroom-warm", "Bedroom", "Keelson Court warm-lit bedroom with linen curtains and brass lamps"]],
        asks_h="The questions buyers ask first.", asks_p="Straight answers before you book anything.",
        asks=[("Can I afford it without a big lump sum?", "Reserve with $5,000, put down 20% or 30%, and pay the rest in quarterly instalments while it's built. Or finance it by mortgage."),
              ("Will it rent?", "Keelson Court is approved for short and long-term lettings. Ask for a rental example on the home you're considering. It's a forecast, not a promise."),
              ("Will it look like the renders?", "Every project starts as a sketch and is built to it. Book a viewing and see the finishes for yourself.")],
        pay_h="Pay while it's built.", pay_p="Reserve, put down a deposit and spread the balance over 12 to 15 months. Or finance it by mortgage.",
        steps=[("Reserve", "A reservation fee holds your home at today's price.", "$5,000"),
               ("Deposit", "20% on the standard plan, 30% on the flexible plan.", "20–30%"),
               ("Balance", "Four quarterly instalments after 20% down, or five after 30%. Or a mortgage.", "12–15 months"),
               ("Keys", "Collect your keys at handover. Move in, or let it out.", "Yours")],
        plans=[("Standard cash", "20%", "Balance of 80% over four quarterly instalments (12 months)."),
               ("Flexible cash", "30%", "Balance of 70% over five quarterly instalments (15 months)."),
               ("Mortgage", "20–30%", "Balance of 70–80% financed by mortgage.")],
        loc_h="In the heart of East Legon.", loc_p="Walk-to-work convenience for East Legon and Airport City, with schools, banks and malls close by.",
        address="Nii Kotey Amlin Street, East Legon, Accra", map="Nii Kotey Amlin Street, East Legon, Accra",
        near=[("Kotoka International Airport", "about 13 min"), ("Chartered Institute of Accountants", "about 2 min"), ("Malls, banks and restaurants", "nearby"), ("International schools", "nearby")],
        faq=[FAQ_OFFPLAN,
             ("How much do I need to reserve?", "A $5,000 reservation fee holds your home. Then a deposit of 20% (standard plan) or 30% (flexible plan)."),
             ("How long do I have to pay the balance?", "Four quarterly instalments after a 20% deposit, or five after 30%. You can also finance the balance with a mortgage."),
             ("Can I rent my home out?", "Yes. Keelson Court is approved for short and long-term lettings. Ask us for a rental example on the home you're considering."),
             ("Can I buy it furnished?", "Yes. Furnishing packages cover everything a tenant needs to move in: from $9,000 for a 1-bed, $12,000 for a 2-bed and $23,000 for a penthouse, excluding VAT."),
             ("I live abroad. How do I buy?", "Book a live video tour at a time that suits you, and we'll take you through the floor plans, the payment schedule and the documents."),
             ("Can my company buy several units?", "Yes. Tell us how many staff and for how long, and we'll prepare a multi-unit proposal."),
             ("Can I visit?", "Yes. Book a viewing, or come to our sales office at No. 3 Bamboo St, East Legon.")],
        form_img="keelson-open-plan", form_alt="Keelson Court open-plan living and kitchen",
        form_h="Book a viewing, or just ask.", form_p="Leave your number and a named salesperson replies within 15 minutes in working hours (7 am to 10 pm). Sending opens WhatsApp with your details ready.",
        msg_ph="Where do you work, or when does your current rent run out?", reply="We reply within 15 minutes, 7 am to 10 pm. After hours, we call by 9 am.",
        cross_h="Also selling", cross=[X_H, X_C],
    ),
    dict(
        slug="highbury", name="Highbury", area="East Legon Adjiringanor",
        title="Highbury, East Legon Adjiringanor · DH Developers",
        desc="A gated family community in Adjiringanor: apartments from $75,000 and detached homes from $320,000. Reserve with $5,000.",
        og_alt="Render of Highbury's detached homes and apartment building",
        where="Adjiringanor, East Legon", from_="$75,000", sketch="highbury-sketch", render="highbury-apartments", render_alt="Render of the Highbury apartment building",
        tag_k="Detached homes from", tag_v="$320,000",
        default="family",
        tracks={
            "family": dict(chip="For my family", h1="Room for your family to grow, and neighbours to grow up with.", lede="A gated community in Adjiringanor with a pool, a gym and 24-hour security. Detached 3 and 4-bed homes, and apartments from $75,000.", cta="Book a family tour", reason="A home for my family", intent="Book a family site tour"),
            "renting": dict(chip="To stop renting", h1="Stop renting someone else's house.", lede="Start paying for your own as it's built. Reserve with $5,000 and spread the balance over up to 3 years.", cta="Book a family tour", reason="To stop renting", intent="Book a family site tour"),
            "abroad": dict(chip="From abroad", h1="A family home in Ghana, ready whenever you are.", lede="And looked after while you're away, in a gated, managed community about 17 minutes from the airport.", cta="Book a video tour", reason="A family base in Ghana", intent="Book a video tour"),
            "invest": dict(chip="To rent out", h1="An easy first rental.", lede="Managed, secure, inside a family community. Studios from $75,000 and 1-beds from $99,000.", cta="Get the numbers", reason="Rental income", intent="Get prices and a rental example"),
        },
        intents=["Book a family site tour", "Book a video tour", "Get prices and a rental example", "Start a reservation", "Ask a question"],
        budgets=["Under $100,000", "$100,000–$200,000", "$200,000–$350,000", "Over $350,000"],
        figures=[("270 m²", "Largest detached home", False), ("4", "Bedrooms, at most", True), ("$5,000", "Reserves a home", True), ("3 yrs", "To pay the balance, at most", False)],
        why_h="A community, not just a compound.",
        why_p="If community doesn't feel like family, it's just a compound.",
        why_img="highbury-aerial", why_alt="Aerial render of Highbury with apartment block, pool and detached homes",
        why=[("Gated and watched over", "A gated community with 24-hour security and a concierge."),
             ("A house with its own front door", "Fully detached 3 and 4-bed homes of 210 and 270 m², beside an apartment building."),
             ("Somewhere to be together", "A pool and a gym inside the gates."),
             ("Everyday life, close by", "Hospitals, schools and supermarkets within five minutes. Calmer than central East Legon, still within reach of it.")],
        homes_h="From a first studio to a family home.", homes_p="Every Highbury home with its size and guide price. Tap the arrow and we reply on WhatsApp with floor plans and availability.",
        price_note="Guide prices from our current price list. Prices can change, so confirm with us.",
        homes=H_HOMES,
        inside_h="Made for everyday family life.", inside_p="Open kitchens with breakfast bars, light-filled bedrooms and a double-height living room.",
        rooms=[["highbury-kitchen", "Kitchen", "Highbury kitchen with breakfast bar and pendant lights"],
               ["highbury-bedroom", "Bedroom", "Highbury bedroom with rattan headboard and green artwork"],
               ["highbury-living", "Living", "Highbury living room seen from above, with a double-height stair"],
               ["highbury-homes-night", "Homes", "Evening render of Highbury's detached homes"]],
        asks_h="What families ask first.", asks_p="The questions that matter before a family tour.",
        asks=[("Is it safe for the children?", "Highbury is gated, with 24-hour security and a concierge."),
              ("Can we afford it on a family budget?", "Reserve with $5,000, put down 20% and spread the balance over up to 3 years while it's built."),
              ("What's nearby?", "Hospitals, schools and supermarkets are within five minutes. Ask us for drive times to your children's schools.")],
        pay_h="Stop paying rent. Start paying for your own.", pay_p="Lock today's price, then pay in stages while your home is built.",
        steps=STEPS_HC,
        loc_h="Calm, and close to everything.", loc_p="In Adjiringanor, East Legon, with schools, hospitals and supermarkets a few minutes away.",
        address="Adjiringanor, East Legon, Accra", map="Adjiringanor, East Legon, Accra",
        near=[("Kotoka International Airport", "about 17 min"), ("Hospitals", "within 5 min"), ("Schools", "within 5 min"), ("Supermarkets", "within 5 min")],
        faq=[FAQ_OFFPLAN,
             ("How much do I need to reserve?", "A $5,000 reservation fee holds your home, followed by a 20% deposit on the offer price."),
             ("How long do I have to pay the balance?", "Up to 3 years on an off-plan payment plan."),
             ("What's the difference between the homes?", "Studios, 1 and 2-bed apartments are in the apartment building. The 3 and 4-bed homes are fully detached, at 210 and 270 m²."),
             ("Is Highbury gated?", "Yes. It's a gated community with 24-hour security, a concierge, a pool and a gym."),
             ("Can I rent out a studio or 1-bed?", "Yes. Ask us for a rental example on the home you're considering. It's a forecast, not a promise."),
             ("Can we see it as a family?", "Yes. Book a family site tour. Saturdays suit most families. If you're abroad, we'll do a video tour at your local time.")],
        form_img="highbury-homes-day", form_alt="Daytime aerial render of Highbury's detached homes",
        form_h="Book a family tour, or just ask.", form_p="Leave your number and we'll call to find a time the whole family can make. Sending opens WhatsApp with your details ready.",
        msg_ph="How many in the family, and which schools are the children in?", reply="We reply within 15 minutes, 7 am to 10 pm. After hours, we call by 9 am.",
        cross_h="Also selling", cross=[X_K, X_C],
    ),
    dict(
        slug="casa-viva", name="Casa Viva", area="Airport Residential",
        title="Casa Viva, Airport Residential · DH Developers",
        desc="Apartments and townhomes in Airport Residential, composed around wood, light and a garden courtyard. Private viewings by appointment.",
        og_alt="Render of Casa Viva among trees",
        where="37 Aviation Road, Airport Residential", from_="$120,000", sketch="casaviva-sketch", render="casaviva-front", render_alt="Render of the Casa Viva apartment building among trees",
        tag_k="Townhomes from", tag_v="$450,000",
        default="legacy",
        tracks={
            "legacy": dict(chip="To hand down", h1="Built to be handed down, with papers to match.", lede="Apartments and townhomes in Airport Residential, composed around wood, light and a garden courtyard. Reserve before it's real.", cta="Request a private viewing", short="Private viewing", reason="A home to hand down", intent="Request a private viewing"),
            "abroad": dict(chip="From abroad", h1="Eight minutes from arrivals to your own courtyard.", lede="Watch it being built from wherever you are, with a video viewing at your local time and a named contact throughout.", cta="Book a video viewing", reason="A home for when I'm in Ghana", intent="Book a video viewing"),
            "downsize": dict(chip="To downsize", h1="Less to look after. More life to live.", lede="Apartments raised above shared gardens, with a pool and lounge, and far less upkeep than the family house.", cta="Request a private viewing", short="Private viewing", reason="Moving to something smaller", intent="Request a private viewing"),
            "invest": dict(chip="To invest", h1="Something you can stand in.", lede="A part of your portfolio built to last, at an established, central address. Apartments from $120,000.", cta="Request a private viewing", short="Private viewing", reason="Part of my portfolio", intent="Request a private viewing"),
        },
        intents=["Request a private viewing", "Book a video viewing", "Get the brochure and prices", "Start a reservation", "Ask a question"],
        budgets=["Under $250,000", "$250,000–$500,000", "Over $500,000"],
        figures=[("220 m²", "Largest townhome", False), ("8 min", "From the airport", False), ("$5,000", "Reserves a home", True), ("3 yrs", "To pay the balance, at most", False)],
        why_h="Courtyard living in Airport Residential.",
        why_p="Every Casa Viva home is a statement. Yours could say, '1 of 1'.",
        why_img="casaviva-courtyard", why_alt="Render of the Casa Viva courtyard",
        why=[("Composed around light and garden", "Wood, curves and greenery, with a garden courtyard at the centre."),
             ("Two ways to live", "Studio to 2-bed apartments, and 3 and 4-bed townhomes of 160 and 220 m²."),
             ("Quietly well equipped", "Pool and lounge, gym, concierge and optional smart-home technology."),
             ("An established address", "Airport Residential, close to the airport, international schools, hospitals, embassies and offices.")],
        homes_h="Apartments and townhomes.", homes_p="Every Casa Viva home with its size and guide price. Tap the arrow to ask about one on WhatsApp.",
        price_note="Guide prices from our current brochure. Prices can change, so confirm with us.",
        homes=C_HOMES,
        inside_h="Timber, stone and greenery.", inside_p="Apartments and townhomes built around a garden courtyard and an indoor pool.",
        rooms=[["casaviva-living", "Living", "Casa Viva apartment living room in timber and stone"],
               ["casaviva-kitchen", "Kitchen", "Casa Viva open kitchen and dining area"],
               ["casaviva-bedroom", "Bedroom", "Casa Viva bedroom with timber feature wall"],
               ["casaviva-townhome-dining", "Townhome", "Casa Viva townhome living and dining room"],
               ["casaviva-townhome-bedroom", "Townhome", "Casa Viva townhome bedroom with round mirror"],
               ["casaviva-pool", "Pool", "Casa Viva indoor pool with loungers"],
               ["casaviva-garden", "Courtyard", "Casa Viva garden courtyard with a tree at its centre"]],
        asks_h="What buyers ask before they commit.", asks_p="Unhurried answers, in private.",
        asks=[("Can my lawyer review everything?", "Yes. Ask for the project documents before you reserve, so your own lawyer can review them."),
              ("How do I follow the build from abroad?", "Book a video viewing at your local time. A named contact stays with you from the first call to handover."),
              ("How do the payments work?", "Reserve with $5,000, put down 20%, then spread the balance over up to 3 years while it's built.")],
        pay_h="Reserve before it's real.", pay_p="Lock today's price while it's still a sketch, then pay in stages as it's built.",
        steps=STEPS_HC,
        loc_h="Minutes from departures.", loc_p="37 Aviation Road, Airport Residential: close to the airport, international schools, hospitals, embassies and offices.",
        address="37 Aviation Road, Airport Residential Area, Accra", map="37 Aviation Road, Airport Residential Area, Accra",
        near=[("Kotoka International Airport", "about 8 min"), ("International schools", "nearby"), ("Hospitals", "nearby"), ("Embassies and offices", "nearby")],
        faq=[FAQ_OFFPLAN,
             ("How much do I need to reserve?", "A $5,000 reservation fee holds your home, followed by a 20% deposit on the offer price."),
             ("How long do I have to pay the balance?", "Up to 3 years on an off-plan payment plan."),
             ("What's the difference between the apartments and the townhomes?", "The apartments are studios to 2-beds of 50 to 125 m². The townhomes are 3 and 4-bed, at 160 and 220 m²."),
             ("Can my lawyer see the documents first?", "Yes. Ask us for the project documents before you reserve."),
             ("I live abroad. How do I view it?", "We'll arrange a video viewing at your local time, and an in-person viewing for your next visit."),
             ("Is smart-home technology included?", "It's optional. Ask us what's available for the home you're considering.")],
        form_img="casaviva-courtyard", form_alt="Render of the Casa Viva courtyard",
        form_h="Request a private viewing.", form_p="Leave your number and a senior member of our sales team will be in touch personally within the hour (7 am to 10 pm).",
        msg_ph="Who is this home for, and when are you next in Accra?", reply="A personal reply within the hour, 7 am to 10 pm.",
        cross_h="Also selling", cross=[X_K, X_H],
    ),
]

for p in PAGES:
    p["from"] = p.pop("from_") or "₵1.4M"
    for t in p["tracks"].values():
        assert t["intent"] in p["intents"], (p["name"], t["intent"])
    out = REPO / p["slug"] / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(page(p))
    print("wrote", out, len(out.read_text()))
