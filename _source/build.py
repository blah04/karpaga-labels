# -*- coding: utf-8 -*-
"""Build the static multi-page site for Sri Karpaga Vinayagar Labels (v9).
Chrome and page order follow saiimpression.com (utility bar, sticky main bar, mega menus,
right-hand mobile drawer with search, bottom action bar, dark footer with a quote card),
in the company's orange and white. Every picture is made with Kling from the company's own
label photos; no customer names appear in the text. Titles use Archivo; everything else Comic Sans with a Comic Neue fallback."""
import json, os, sys
from html import escape as E
from urllib.parse import quote
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from content import *

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..', 'v6')
A = os.path.join(OUT, 'assets')
_dims = {}
def dims(src):
    if src not in _dims:
        with Image.open(os.path.join(A, src)) as im:
            _dims[src] = im.size
    return _dims[src]

def img(src, alt, cls='', lazy=True, sizes='(max-width: 700px) 100vw, 50vw'):
    w, h = dims(src)
    ss = ''
    small = src[:-4] + '-800.jpg'
    if os.path.exists(os.path.join(A, small)):
        sw = dims(small)[0]
        ss = f' srcset="assets/{small} {sw}w, assets/{src} {w}w" sizes="{sizes}"'
    return (f'<img src="assets/{src}"{ss} alt="{E(alt)}" width="{w}" height="{h}"'
            + (f' class="{cls}"' if cls else '') + (' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"') + '>')

def S(d, sw='1.8', fill='none'):
    return f'<svg viewBox="0 0 24 24" fill="{fill}" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
I = {
 'phone': S('<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>', '2'),
 'mail': S('<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>', '2'),
 'pin': S('<path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 1 1 16 0z"/><circle cx="12" cy="10" r="3"/>', '2'),
 'wa': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5.3-.5c.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.5.2-.7.2-1.3.2-1.5-.1-.1-.3-.2-.6-.3zM12 21.8c-1.8 0-3.5-.5-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4A9.8 9.8 0 1 1 12 21.8zm8.4-18.2A11.8 11.8 0 0 0 1.7 17.9L0 24l6.3-1.7a11.8 11.8 0 0 0 5.7 1.5c6.5 0 11.8-5.3 11.8-11.8 0-3.2-1.2-6.1-3.4-8.4z"/></svg>',
 'chev': '<svg viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m2 4 4 4 4-4"/></svg>',
 'arrow': S('<path d="M5 12h14M13 6l6 6-6 6"/>', '2.2'),
 'menu': S('<path d="M4 7h16M4 12h16M4 17h16"/>', '2'),
 'x': S('<path d="M6 6l12 12M18 6 6 18"/>', '2.2'),
 'search': S('<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>', '2.2'),
 'quote': S('<path d="M14 3H6v18h12V7z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>', '2'),
 'roll': S('<circle cx="8" cy="9" r="5"/><circle cx="8" cy="9" r="1.6"/><path d="M8 14h12v6H8M13 4h7v10"/>'),
 'ruler': S('<path d="m3 17 14-14 4 4L7 21z"/><path d="m7 13 2 2M10 10l2 2M13 7l2 2"/>'),
 'check': S('<rect x="4" y="3" width="16" height="18" rx="2"/><path d="m8.5 12 2.5 2.5 4.5-5"/>'),
 'shield': S('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>'),
 'clock': S('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
 'rupee': S('<path d="M6 4h12M6 9h12M10 4c6 0 6 10 0 10H6l8 7"/>'),
 'barcode': S('<path d="M4 6v12M7 6v12M10 6v12M13 6v12M17 6v12M20 6v12"/><path d="M8.5 6v12M15 6v12" stroke-width="1"/>', '1.7'),
 'sheet': S('<rect x="5" y="3" width="14" height="18" rx="1.5"/><rect x="7.5" y="6" width="9" height="3.5" rx=".8"/><rect x="7.5" y="11" width="9" height="3.5" rx=".8"/><path d="M7.5 17.5h5"/>', '1.7'),
 'spark': S('<path d="M12 3l2 5.5L19.5 10.5 14 12.5 12 18l-2-5.5L4.5 10.5 10 8.5z"/><path d="M18.5 16.5l.8 2 2 .8-2 .8-.8 2-.8-2-2-.8 2-.8z"/>', '1.7'),
 'holo': S('<path d="M12 21s7.5-3.5 7.5-9.5V5.5L12 3 4.5 5.5v6C4.5 17.5 12 21 12 21z"/><path d="M8 10.5c2.5-1.5 5.5-1.5 8 0M8.5 13.5c2.2-1.2 4.8-1.2 7 0"/>', '1.7'),
 'gear': S('<circle cx="12" cy="12" r="3"/><path d="M12 2.5v3M12 18.5v3M2.5 12h3M18.5 12h3M5.3 5.3l2.1 2.1M16.6 16.6l2.1 2.1M5.3 18.7l2.1-2.1M16.6 7.4l2.1-2.1"/>', '1.7'),
 'shirt': S('<path d="M8.5 3.5 4 6l1.8 4L7.5 9v11.5h9V9l1.7 1 1.8-4-4.5-2.5c-.5 1.6-1.9 2.6-3.5 2.6S9 5.1 8.5 3.5z"/>', '1.7'),
 'gem': S('<path d="M6.5 4h11L21 9l-9 11L3 9z"/><path d="M3 9h18M9.5 4 8 9l4 11 4-11-1.5-5"/>', '1.7'),
 'pill': S('<rect x="3" y="8" width="18" height="8" rx="4" transform="rotate(-35 12 12)"/><path d="m9.7 8.7 4.6 6.6"/>', '1.7'),
 'jar': S('<rect x="6" y="3.5" width="12" height="4" rx="1"/><path d="M6.5 7.5h11v11a2 2 0 0 1-2 2h-7a2 2 0 0 1-2-2z"/><rect x="8.5" y="11" width="7" height="5" rx=".8"/>', '1.7'),
 'sweet': S('<rect x="3.5" y="9" width="17" height="11" rx="1.2"/><path d="M3.5 13h17M12 9v11"/><path d="M12 9c-1.5-3-5-4-5-1.5S10 9 12 9zM12 9c1.5-3 5-4 5-1.5S14 9 12 9z"/>', '1.7'),
 'car': S('<path d="M3.5 16.5v-3.5l2.2-5h12.6l2.2 5v3.5z"/><path d="M5.5 13h13"/><circle cx="7.5" cy="16.5" r="1.8"/><circle cx="16.5" cy="16.5" r="1.8"/>', '1.7'),
 'box': S('<path d="M12 3 3.5 7.5v9L12 21l8.5-4.5v-9z"/><path d="M3.5 7.5 12 12l8.5-4.5M12 12v9"/>', '1.7'),
 'printer': S('<path d="M7 9V3h10v6"/><rect x="3" y="9" width="18" height="8" rx="2"/><path d="M7 14h10v7H7z"/>', '1.8'),
 'building': S('<path d="M4 21V5l8-2v18M12 8h8v13M2 21h20"/><path d="M8 8h.01M8 12h.01M8 16h.01M16 12h.01M16 16h.01" stroke-width="2.4"/>', '1.7'),
 'file': S('<path d="M14 3H6v18h12V7z"/><path d="M14 3v4h4M9 13h6M9 17h6"/>', '1.7'),
 'chat': S('<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20.5l1.4-4.6A8 8 0 1 1 21 12z"/>', '1.8'),
}
AR = f'<span class="ar">{I["arrow"]}</span>'

def wa_link(text='Hello, I would like a quote for labels.'):
    return f'https://wa.me/{WA}?text={quote(text)}'

IND_ICON = {'textiles': 'shirt', 'jewellery': 'gem', 'pharma': 'pill', 'beauty': 'jar', 'food': 'sweet', 'automotive': 'car', 'retail': 'barcode', 'logistics': 'box'}
IND_SUB = {'textiles': 'Dhoti, lungi, shirt and showroom labels', 'jewellery': 'Dumbbell tags for weight and purity', 'pharma': 'Carton, bottle and batch labels',
           'beauty': 'Labels for creams, oils and soaps', 'food': 'Sweet box seals, bakery and MRP labels', 'automotive': 'Part, warning and serial labels',
           'retail': 'Price labels, billing rolls and printers', 'logistics': 'Shipping, carton and sorting labels'}
IND_LINE = {'textiles': 'Folds, poly packs and showroom racks', 'jewellery': 'Small tags that carry weight, purity and a barcode', 'pharma': 'Batch, expiry and seals that show tampering',
            'beauty': 'Wet hands, oil and steamy bathrooms', 'food': 'Oil jars, the fridge and a date panel', 'automotive': 'Oil, heat and the shop floor',
            'retail': 'Fast billing and barcodes that scan', 'logistics': 'Cartons that must still scan on arrival'}
COMPANY = [('about.html', 'about', 'building', 'About us', 'Label makers in Madurai since 1992'), ('why-us.html', 'why-us', 'shield', 'Why choose us', 'How we work and what to expect'),
           ('resources.html', 'resources', 'file', 'Artwork guide and FAQs', 'Files, bleed, barcodes, roll direction'), ('contact.html', 'contact', 'phone', 'Contact us', 'Call, WhatsApp, email or visit')]
HERO_CARDS = [  # surface, colour var, line, range, image, alt
    ('Folded', 'c1', 'Stickers that sit flat on a dhoti fold or a shirt box', 'textile-labels', 'labels/hero-folded.jpg', 'Gold-bordered label on a folded white dhoti'),
    ('Oily', 'c2', 'Creams, hair oil and soaps that would stain paper', 'beauty-labels', 'labels/hero-oily.jpg', 'Pearl label on a cream jar lid with drops of oil on it'),
    ('Scanned', 'c3', 'Barcodes that read first time at the counter', 'barcode-labels', 'labels/hero-scanned.jpg', 'Barcode label on a shipping carton with a red scan line'),
    ('Handled', 'c4', 'Polyester that survives oil, heat and the plant', 'industrial-labels', 'labels/hero-handled.jpg', 'Brushed silver polyester label on a brake caliper beside a grease smudge'),
]
PRESS = [('labels/press-web.jpg', 'Label web running over the press rollers'), ('labels/press-diecut.jpg', 'Round foil seals after die-cutting'),
         ('labels/press-rewind.jpg', 'Barcode rolls coming off the rewinder'), ('labels/press-proof.jpg', 'A proof sheet checked under the loupe')]

# ---------- structured data ----------
ORG_ID = BASE + '#org'
ORG = {
 "@type": ["LocalBusiness", "Organization"], "@id": ORG_ID, "name": NAME, "alternateName": "Sri Karpaga Labels",
 "url": BASE, "logo": BASE + "assets/logo.png", "image": BASE + "assets/og-image.jpg",
 "description": "Self-adhesive label manufacturer in Madurai, Tamil Nadu, since 1992. Barcode, textile, jewellery, product, industrial and security labels; dealer for barcode printers, scanners and ribbons.",
 "foundingDate": "1992", "taxID": GSTIN, "telephone": ["+91-94433-26264", "+91-97897-13714"], "email": EMAIL,
 "address": {"@type": "PostalAddress", "streetAddress": "26/1A, GG Road (AA Private Road), behind Abhiman Kidney Centre, Balarengapuram", "addressLocality": "Madurai", "addressRegion": "Tamil Nadu", "postalCode": "625009", "addressCountry": "IN"},
 "hasMap": MAP_LINK, "areaServed": {"@type": "Country", "name": "India"},
 "contactPoint": {"@type": "ContactPoint", "contactType": "sales", "name": "M.S. Rajan", "telephone": "+91-94433-26264", "availableLanguage": ["en", "ta"]},
 "knowsAbout": [p['name'] for p in PRODUCTS] + ["Barcode printers", "Thermal transfer ribbons"],
 "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Labels", "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": p['name'], "url": BASE + p['slug'] + '.html'}} for p in PRODUCTS]},
}
def crumbs_ld(trail):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": k + 1, "name": n, "item": BASE + (u if u != 'index.html' else '')} for k, (n, u) in enumerate(trail)]}
def faq_ld(faqs):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

# ---------- chrome ----------
def head(title, desc, path, ld):
    url = BASE + ('' if path == 'index.html' else path)
    graph = {"@context": "https://schema.org", "@graph": [ORG] + ld}
    return f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow">
<meta name="theme-color" content="#ffffff">
<meta name="geo.region" content="IN-TN"><meta name="geo.placename" content="Madurai">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}assets/og-image.jpg"><meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/mark.png" type="image/png"><link rel="apple-touch-icon" href="assets/mark.png">
<link rel="stylesheet" href="assets/site.css">
<script type="application/ld+json">{json.dumps(graph, ensure_ascii=False, separators=(',', ':'))}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''

def mi(href, icon, title, sub, cur=False):
    return f'<li><a href="{href}"' + (' aria-current="page"' if cur else '') + f'><i>{I[icon]}</i><span><b>{title}</b><small>{sub}</small></span></a></li>'

def menu_lists(cur):
    types = ''.join(mi(f'{s}.html', ic, PBY[s]['nav'], sub, cur == s) for s, ic, sub in MENU_TYPES)
    trades = ''.join(mi(f'{s}.html', ic, PBY[s]['nav'], sub, cur == s) for s, ic, sub in MENU_TRADES)
    inds = ''.join(mi(f'industries.html#{k}', IND_ICON[k], n, IND_SUB[k]) for k, n, *_ in INDUSTRIES)
    comp = ''.join(mi(h, ic, t, s, cur == key) for h, key, ic, t, s in COMPANY)
    return types, trades, inds, comp

def header(cur):
    types, trades, inds, comp = menu_lists(cur)
    stock_mi = mi('ready-stock.html', 'roll', 'Ready stock sizes', 'Plain labels, tags and ribbons in stock', cur == 'stock')
    lab_cur = cur in PBY or cur in ('products', 'stock')
    co_cur = cur in ('about', 'why-us', 'resources')
    top = f'''<div class="topbar"><div class="wrap">
  <p class="tag">Self-adhesive labels, barcode printers and ribbons<i>&middot;</i><b>Madurai</b><i>&middot;</i><b>Since 1992</b></p>
  <ul><li><a href="tel:{PHONE1_T}">{I['phone']}{PHONE1}</a></li><li><a href="{wa_link()}" target="_blank" rel="noopener">{I['wa']}WhatsApp {PHONE1}</a></li><li><a href="mailto:{EMAIL}">{I['mail']}{EMAIL}</a></li></ul>
</div></div>'''
    nav = f'''<nav class="nav" aria-label="Main">
    <ul class="menu">
      <li class="has{' cur' if lab_cur else ''}"><button type="button" aria-expanded="false" aria-controls="dd-labels">Labels {I['chev']}</button>
        <div class="dd" id="dd-labels">
          <div class="mcols"><div><p class="mh">Label types</p><ul class="mi-list">{types}{stock_mi}</ul></div><div><p class="mh">Labels by trade</p><ul class="mi-list">{trades}</ul></div>
            <div class="mfoot"><a class="lnk" href="products.html">All label ranges, materials and finishes {I['arrow']}</a></div></div>
          <div class="promo"><p class="t">Send us the product. We will pick the label.</p><p>Tell us the surface, what it goes through and where it is stored. You get the face stock, adhesive and finish in writing.</p>
            <img class="pimg" src="assets/menu/labels.jpg" alt="" width="480" height="240" loading="lazy" decoding="async">
            <a class="btn g sm" href="{wa_link('Hello, I need advice on which label to use for my product.')}" target="_blank" rel="noopener">Ask a label expert {AR}</a><i class="flap" aria-hidden="true"></i></div>
        </div></li>
      <li class="has{' cur' if cur == 'industries' else ''}"><button type="button" aria-expanded="false" aria-controls="dd-ind">Industries {I['chev']}</button>
        <div class="dd" id="dd-ind">
          <div><p class="mh">Industries we print for</p><ul class="mi-list two">{inds}</ul>
            <div class="mfoot"><a class="lnk" href="industries.html">All industries {I['arrow']}</a></div></div>
          <div class="promo dk"><p class="t">Describe the product. We work out the label.</p><p>Bottle, carton, cloth, tag or metal part: send the product, the size and the monthly quantity.</p>
            <img class="pimg" src="assets/menu/industries.jpg" alt="" width="480" height="240" loading="lazy" decoding="async">
            <a class="btn g sm" href="contact.html#quote">Describe my product {AR}</a><i class="flap" aria-hidden="true"></i></div>
        </div></li>
      <li class="has{' cur' if co_cur else ''}"><button type="button" aria-expanded="false" aria-controls="dd-co">Company {I['chev']}</button>
        <div class="dd small" id="dd-co">
          <div><p class="mh">Sri Karpaga Vinayagar Labels</p><ul class="mi-list">{comp}</ul></div>
          <div class="promo"><p class="t">Since 1992 in Madurai.</p><p>Office in Balarengapuram, printing and finishing at our unit in Mela Anuppanadi.</p><img class="pimg" src="assets/menu/company.jpg" alt="" width="480" height="240" loading="lazy" decoding="async"><a class="btn g sm" href="about.html">Our story {AR}</a><i class="flap" aria-hidden="true"></i></div>
        </div></li>
      <li><a href="contact.html"{' aria-current="page"' if cur == 'contact' else ''}>Contact</a></li>
    </ul>
    <a class="npill" href="printers-ribbons.html"{' aria-current="page"' if cur == 'printers' else ''}>{I['printer']}Printers &amp; ribbons</a>
  </nav>'''
    bar = f'''<header class="hdr"><div class="wrap bar">
  <a class="logo" href="index.html" aria-label="{NAME}, home"><img src="assets/logo.png" alt="" width="1152" height="651"></a>
  {nav}
  <div class="hact">
    <a class="call" href="tel:{PHONE1_T}"><i>{I['phone']}</i><span><small>Call sales</small><b>{PHONE1}</b></span></a>
    <a class="btn p sm" href="contact.html#quote">Get a quote {AR}</a>
    <a class="mcall" href="tel:{PHONE1_T}" aria-label="Call {PHONE1}">{I['phone']}</a>
    <button class="burger" type="button" aria-expanded="false" aria-controls="drawer" aria-label="Open menu">{I['menu']}</button>
  </div>
</div><div class="prog" aria-hidden="true"><i></i></div></header>'''
    drawer = f'''<div class="scrim" aria-hidden="true"></div>
<div class="drawer" id="drawer" role="dialog" aria-modal="true" aria-label="Menu" aria-hidden="true">
  <div class="dtop"><a href="index.html" aria-label="{NAME}, home"><img src="assets/logo.png" alt="" width="1152" height="651"></a><button class="dx" type="button" aria-label="Close menu">{I['x']}</button></div>
  <div class="dbody">
    <form class="dsearch" role="search"><input type="search" placeholder="Search labels, industries" aria-label="Search labels and industries" autocomplete="off"><span>{I['search']}</span></form>
    <ul class="dres" aria-live="polite"></ul>
    <ul class="acc">
      <li><button type="button" aria-expanded="false">Labels {I['chev']}</button><div class="panel"><p class="mh">Label types</p><ul class="mi-list">{types}</ul><p class="mh">Labels by trade</p><ul class="mi-list">{trades}</ul><ul class="mi-list">{stock_mi}{mi('products.html', 'roll', 'All label ranges', 'Materials and finishes', cur == 'products')}</ul></div></li>
      <li><button type="button" aria-expanded="false">Industries {I['chev']}</button><div class="panel"><p class="mh">Industries we print for</p><ul class="mi-list">{inds}</ul></div></li>
      <li><button type="button" aria-expanded="false">Company {I['chev']}</button><div class="panel"><ul class="mi-list">{comp}</ul></div></li>
      <li><a href="contact.html">Contact</a></li>
    </ul>
    <a class="dpill" href="printers-ribbons.html">{I['printer']}Barcode printers &amp; ribbons</a>
    <div class="dcta">
      <a class="btn p block" href="contact.html#quote">Get a quote {AR}</a>
      <a class="dcard" href="tel:{PHONE1_T}">{I['phone']}<span><small>Call</small><b>{PHONE1}</b></span></a>
      <a class="dcard wa" href="{wa_link()}" target="_blank" rel="noopener">{I['wa']}<span><small>WhatsApp</small><b>{PHONE1}</b></span></a>
    </div>
  </div>
</div>'''
    return top + '\n' + bar + '\n' + drawer + '\n<main id="main">'

def footer():
    types = ''.join(f'<li><a href="{s}.html">{PBY[s]["nav"]}</a></li>' for s, *_ in MENU_TYPES)
    trades = ''.join(f'<li><a href="{s}.html">{PBY[s]["nav"]}</a></li>' for s, *_ in MENU_TRADES)
    inds = ''.join(f'<li><a href="industries.html#{k}">{n}</a></li>' for k, n, *_ in INDUSTRIES)
    return f'''</main>
<footer class="ftr">
  <div class="wrap">
    <div class="fcta-card"><div><h2>Tell us the product. We will print the label that fits it.</h2><p>Send the product, the label size and the quantity. You get the stock, the adhesive, the finish and a price.</p></div>
      <div class="ctas"><a class="btn g" href="contact.html#quote">Get my quote {AR}</a><a class="wacard" href="{wa_link()}" target="_blank" rel="noopener"><i>{I['wa']}</i><span><small>WhatsApp</small><b>{PHONE1}</b></span></a></div><i class="flap" aria-hidden="true"></i></div>
    <div class="cols">
      <div class="brand"><img src="assets/logo.png" alt="{NAME}" width="1152" height="651" loading="lazy">
        <p>{NAME} is a self-adhesive label manufacturer in Madurai. Since 1992 we have printed barcode, textile, jewellery, product and security labels, and we supply the barcode printers and ribbons that print them.</p>
        <ul><li>{I['pin']}<span>{', '.join(OFFICE_LINES)}</span></li><li>{I['phone']}<span><a href="tel:{PHONE1_T}">{PHONE1}</a>, <a href="tel:{PHONE2_T}">{PHONE2}</a></span></li><li>{I['mail']}<a href="mailto:{EMAIL}">{EMAIL}</a></li></ul></div>
      <div><h4>Label types</h4><ul class="l">{types}<li><a href="products.html">All label ranges</a></li></ul></div>
      <div><h4>Labels by trade</h4><ul class="l">{trades}</ul></div>
      <div><h4>Industries</h4><ul class="l">{inds}</ul></div>
      <div><h4>Company</h4><ul class="l"><li><a href="about.html">About us</a></li><li><a href="why-us.html">Why choose us</a></li><li><a href="printers-ribbons.html">Printers and ribbons</a></li><li><a href="ready-stock.html">Ready stock sizes</a></li><li><a href="resources.html">Artwork guide and FAQs</a></li><li><a href="contact.html">Contact us</a></li></ul></div>
    </div>
  </div>
  <div class="wrap bot"><span>&copy; <span class="yr-now">2026</span> {NAME}, Madurai. GSTIN {GSTIN}</span><span>Product images are based on our own labels</span></div>
</footer>
<a class="fab" href="{wa_link()}" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp">{I['wa']}</a>
<nav class="mbar" aria-label="Quick contact"><a class="w" href="{wa_link()}" target="_blank" rel="noopener">{I['wa']}WhatsApp</a><a class="q" href="contact.html#quote">{I['quote']}Get a quote</a><a class="c" href="tel:{PHONE1_T}">{I['phone']}Call</a></nav>
<dialog class="lb" aria-label="Photo"><button class="x" aria-label="Close">&times;</button><img src="data:," alt=""><p></p></dialog>
<script src="assets/site.js" defer></script>
</body>
</html>
'''

def page(path, title, desc, cur, body, ld=()):
    html = head(title, desc, path, list(ld)) + header(cur) + body + footer()
    with open(os.path.join(OUT, path), 'w', encoding='utf-8') as f:
        f.write(html)
    print('wrote', path, len(html) // 1024, 'KB')

# ---------- shared sections ----------
def crumbs(trail):
    li = ''.join((f'<li><a href="{u}">{n}</a></li>' if k < len(trail) - 1 else f'<li aria-current="page">{n}</li>') for k, (n, u) in enumerate(trail))
    return f'<ol class="crumbs">{li}</ol>'

def shead(h, sub='', hid='', link=None):
    l = f'<a class="lnk" href="{link[1]}">{link[0]} {I["arrow"]}</a>' if link else ''
    right = f'<div>{f"<p>{sub}</p>" if sub else ""}{l}</div>' if (sub or l) else '<div></div>'
    return f'<div class="shead"><h2 id="{hid}">{h}</h2>{right}</div>'

def wacard(label='WhatsApp', text=None):
    return f'<a class="wacard" href="{wa_link(text) if text else wa_link()}" target="_blank" rel="noopener"><i>{I["wa"]}</i><span><small>{label}</small><b>{PHONE1}</b></span></a>'

SEAL_D = "M50.00 4.00A6.2 6.2 0 0 1 62.96 5.86A6.2 6.2 0 0 1 74.87 11.30A6.2 6.2 0 0 1 84.76 19.88A6.2 6.2 0 0 1 91.84 30.89A6.2 6.2 0 0 1 95.53 43.45A6.2 6.2 0 0 1 95.53 56.55A6.2 6.2 0 0 1 91.84 69.11A6.2 6.2 0 0 1 84.76 80.12A6.2 6.2 0 0 1 74.87 88.70A6.2 6.2 0 0 1 62.96 94.14A6.2 6.2 0 0 1 50.00 96.00A6.2 6.2 0 0 1 37.04 94.14A6.2 6.2 0 0 1 25.13 88.70A6.2 6.2 0 0 1 15.24 80.12A6.2 6.2 0 0 1 8.16 69.11A6.2 6.2 0 0 1 4.47 56.55A6.2 6.2 0 0 1 4.47 43.45A6.2 6.2 0 0 1 8.16 30.89A6.2 6.2 0 0 1 15.24 19.88A6.2 6.2 0 0 1 25.13 11.30A6.2 6.2 0 0 1 37.04 5.86A6.2 6.2 0 0 1 50.00 4.00Z"
def seal_svg(fill='url(#sg)'):
    return f'<svg viewBox="0 0 100 100" aria-hidden="true"><defs><linearGradient id="sg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f3dc9c"/><stop offset=".45" stop-color="#d9b25a"/><stop offset="1" stop-color="#b98d34"/></linearGradient></defs><path d="{SEAL_D}" fill="{fill}"/><circle cx="50" cy="50" r="36" fill="none" stroke="#7a5a17" stroke-opacity=".45" stroke-width="1.2" stroke-dasharray="2 3"/></svg>'

def board(inner, cls='', tilt=7, seal=False):
    cm = ''.join(f'<i style="--c:{c}"></i>' for c in ('#00a0e0', '#e4007c', '#ffe100', '#1d1f24', '#ff6600', '#c9a24b'))
    sl = f'<div class="seal" aria-hidden="true"><div class="si">{seal_svg()}<span><small>since</small><b>1992</b><small>Madurai</small></span></div></div>' if seal else ''
    return (f'<div class="stage" data-tilt="{tilt}"><div class="board {cls}"><span class="crop tl"></span><span class="crop tr"></span><span class="crop bl"></span><span class="crop br"></span>'
            f'<div class="cmyk" aria-hidden="true">{cm}</div>{inner}{sl}<i class="sheen" aria-hidden="true"></i></div></div>')

def docket(p):
    rows = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in p['docket'][:6])
    return f'<div class="docket"><div class="dhead"><h2>Job docket</h2><span>{p["name"]}</span></div><dl>{rows}</dl></div>'

def phero(trail, h1, lead, image=None, alt='', ctas=True, product=None, extra=''):
    c = ''
    if ctas:
        q = f'contact.html?product={product}#quote' if product else 'contact.html#quote'
        dp = f' data-product="{product}"' if product else ''
        c = f'<div class="ctas"><a class="btn p" href="{q}"{dp}>Get my quote {AR}</a>{wacard()}</div>'
    right = ''
    if image:
        right = board(f'<figure class="shot" style="margin:0">{img(image, alt, lazy=False, sizes="(max-width: 960px) 100vw, 46vw")}</figure>{extra}', 'pboard', tilt=4)
    return f'''<section class="phero{'' if image else ' slim'}"><div class="hglow" aria-hidden="true"></div><div class="wrap">
  <div>{crumbs(trail)}<h1>{h1}</h1><p class="lead">{lead}</p>{c}</div>{right}
</div></section>'''

def industry_grid(cls='sec'):
    cs = ''.join(f'<a class="ind" href="industries.html#{k}" data-cursor="Open"><figure>{img(im, alt, sizes=("(max-width: 1000px) 100vw, 50vw" if j == 0 else "(max-width: 1000px) 50vw, 25vw"))}</figure><i class="ic">{I[IND_ICON[k]]}</i><span class="go">{I["arrow"]}</span><div class="b"><h3>{n}</h3><p>{IND_LINE[k]}</p></div></a>' for j, (k, n, line, typ, rngs, im, alt) in enumerate(INDUSTRIES))
    return f'''<section class="{cls}" aria-labelledby="in-h"><div class="wrap">
  {shead('Every trade asks something different of a label', 'Pick yours. Each one shows the labels we make for it and the ranges to look at.', 'in-h')}
  <div class="inds bento">{cs}</div>
  <div class="after"><a class="opill" href="contact.html#quote">Not on the list? Describe the product {I['arrow']}</a></div>
</div></section>'''

def work(cls='sec', title='Labels we print again and again', sub='Hologram strips, metallic rolls, shaped stickers and showroom rolls, printed and finished at our unit in Madurai.'):
    shapes = [('arch', -2.5), ('round', 2), ('seal', -1.5), ('ticket', 2.5)]
    cs = ''.join(f'<a class="wcard" href="{slug}.html" data-cursor="Open"><figure class="stk sh-{shapes[j % 4][0]}" style="--r:{shapes[j % 4][1]}deg"><span>{img(im, alt, sizes="(max-width: 1000px) 50vw, 25vw")}</span></figure><h3>{t}</h3><p>{d}</p><span class="lnk">{l} {I["arrow"]}</span></a>' for j, (im, alt, t, d, slug, l) in enumerate(WORK))
    return f'''<section class="{cls}" aria-labelledby="wk-h"><div class="wrap">
  {shead(title, sub, 'wk-h')}
  <div class="works">{cs}</div>
</div></section>'''

def range_rows(cls='sec tint', title='Ten label ranges, one unit in Madurai', sub='Not sure which you need? Start with the closest. We will tell you if a simpler label will do the job.', hid='rg-h', link=('See ready stock sizes', 'ready-stock.html')):
    rs = ''.join(f'<li><a href="{p["slug"]}.html" data-cursor="View"><span class="th">{img(p["img"], p["alt"], sizes="96px")}</span><h3>{p["name"]}</h3><p>{p["card"]}</p><span class="go">See the page {I["arrow"]}</span></a></li>' for p in PRODUCTS)
    return f'''<section class="{cls}" id="ranges" aria-labelledby="{hid}"><div class="wrap">
  {shead(title, sub, hid, link)}
  <ul class="rows">{rs}</ul>
</div></section>'''

def collage(items):
    cols = [items[0::2], items[1::2]]
    def fig(s, c):
        return f'<figure><button type="button" data-full="assets/{s}" data-cap="{E(c)}" aria-label="Enlarge: {E(c)}" data-cursor="Zoom">{img(s, c, sizes="(max-width: 900px) 50vw, 24vw")}</button><figcaption>{c}</figcaption></figure>'
    sp = ['-0.05', '0.07']
    return '<div class="collage">' + ''.join(f'<div class="col" data-speed="{sp[k]}">' + ''.join(fig(s, c) for s, c in col) + '</div>' for k, col in enumerate(cols) if col) + '</div>'

def press_section(cls='sec', items=PRESS, h='Nothing prints until you approve the proof', rows=None, link=('Read the artwork guide', 'resources.html')):
    rows = rows or [('You send', 'A photo of the product, the label size, the quantity and what the label goes through.'),
                    ('You approve', 'Artwork, size, colours and finish on a proof, with the face stock and adhesive named.'),
                    ('We print', 'Printing, foil, die-cutting and winding at our unit in Mela Anuppanadi, Madurai.'),
                    ('You label', 'Rolls wound to the core and direction your printer or applicator takes, or sheets for hand labelling.')]
    dl = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in rows)
    return f'''<section class="{cls}" aria-labelledby="pr-h"><div class="wrap press">
  {collage(items)}
  <div><h2 id="pr-h">{h}</h2><dl class="dlist">{dl}</dl><a class="opill" href="{link[1]}">{link[0]} {I['arrow']}</a></div>
</div></section>'''

def printer_band():
    return f'''<section class="pband" aria-labelledby="pb-h"><div class="pbimg" data-speed="0.12">{img('labels/printer-band.jpg', 'Desktop barcode label printer with its cover open, showing a ribbon and a roll of barcode labels', sizes='100vw')}</div>
  <div class="wrap"><div class="b"><h2 id="pb-h">The label and the printer, from one supplier</h2>
    <p>We deal in barcode printers, scanners and thermal ribbons, and wind our labels to fit them, so the first roll prints right.</p>
    <div class="ctas"><a class="btn p" href="printers-ribbons.html">See printers and ribbons {AR}</a>{wacard('Ask about your printer', 'Hello, I would like to ask about barcode printers and ribbons.')}</div></div></div>
</section>'''

def fails_cards(cls='sec'):
    pick = [('barcode-labels', 0, ''), ('beauty-labels', 0, ' dk'), ('industrial-labels', 1, '')]
    cs = ''
    for slug, k, c in pick:
        prob, cause, fix = PBY[slug]['fail'][k]
        cs += f'<a class="fcard{c}" href="{slug}.html"><small>Common fault, {PBY[slug]["nav"].lower()}</small><h3>{prob}</h3><p>{cause}. {fix}.</p><span class="lnk">See {PBY[slug]["nav"].lower()} {I["arrow"]}</span><i class="flap" aria-hidden="true"></i></a>'
    return f'''<section class="{cls}" aria-labelledby="fl-h"><div class="wrap">
  {shead('What goes wrong with labels, and what we change', 'Most label problems come from the wrong stock, adhesive or ribbon. Here are three of the most common.', 'fl-h')}
  <div class="fails">{cs}</div>
  <div class="after"><a class="opill" href="products.html">All label ranges {I['arrow']}</a></div>
</div></section>'''

def faq_block(faqs, title='Before you order labels', cls='sec'):
    d = ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in faqs)
    return f'''<section class="{cls}" aria-labelledby="fq-h"><div class="wrap faq-grid">
  <div class="side"><h2 id="fq-h">{title}</h2><p>Something else on your mind? <a href="{wa_link()}" target="_blank" rel="noopener">Ask us on WhatsApp</a> or call <a href="tel:{PHONE1_T}">{PHONE1}</a>.</p></div>
  <div class="faq">{d}</div>
</div></section>'''

def quote_form(fid='quote'):
    opts = ''.join(f'<option value="{p["slug"]}">{p["name"]}</option>' for p in PRODUCTS) + '<option value="printers">Barcode printers, scanners or ribbons</option><option value="other">Not sure yet</option>'
    rt = ''.join(f'<label class="rchip"><input type="radio" name="need" value="{v}"{" checked" if k == 0 else ""}><span>{t}</span></label>' for k, (v, t) in enumerate(REQUEST_TYPES))
    return f'''<form class="form" id="{fid}" novalidate aria-label="Quote request">
      <fieldset class="full need"><legend>I would like</legend><div class="rchips">{rt}</div></fieldset>
      <label>Your name *<input name="name" autocomplete="name" required></label>
      <label>Phone or WhatsApp *<input name="phone" type="tel" autocomplete="tel" inputmode="tel" required></label>
      <label>Company<input name="company" autocomplete="organization"></label>
      <label>Email<input name="email" type="email" autocomplete="email"></label>
      <label class="full">Label range<select name="product"><option value="">Choose a range</option>{opts}</select></label>
      <label>Label size<input name="size" placeholder="e.g. 50 x 25 mm"></label>
      <label>Quantity<input name="qty" placeholder="e.g. 10,000 labels"></label>
      <label class="full">What you are labelling<textarea name="message" placeholder="Product, surface, finish, printer model, date you need them"></textarea></label>
      <div class="full acts"><button class="btn g" type="submit">{I['wa']}Send on WhatsApp</button><button class="btn w" type="button" data-email>{I['mail']}Send by email</button><span class="note">Opens WhatsApp or email with your details filled in.</span><span class="err" role="alert"></span></div>
    </form>'''

def quote_location(cls='sec', sid='get-quote'):
    tabs = (f'<button role="tab" id="t-off" aria-controls="p-off" aria-selected="true" tabindex="0">Office</button>'
            f'<button role="tab" id="t-unit" aria-controls="p-unit" aria-selected="false" tabindex="-1">Manufacturing unit</button>')
    return f'''<section class="{cls}" id="{sid}" aria-label="Quote and location"><div class="wrap qloc">
  <div class="qcard"><h2>Send us the label details</h2><p class="hint">Product, label size and quantity are enough to start. We reply by phone or WhatsApp.</p>{quote_form()}<i class="flap" aria-hidden="true"></i></div>
  <div class="lcard"><h2>Balarengapuram and Mela Anuppanadi, Madurai</h2>
    <div class="mapbox" data-src="{MAP_EMBED}"><button type="button"><i>{I['pin']}</i>Show the office map</button><p>The map loads from Google when you ask for it.</p></div>
    <div class="tabs" role="tablist" aria-label="Our sites">{tabs}</div>
    <div class="lpanel" role="tabpanel" id="p-off" aria-labelledby="t-off"><address>Office: {', '.join(OFFICE_LINES)}</address><p>Call <a href="tel:{PHONE1_T}">{PHONE1}</a> or <a href="tel:{PHONE2_T}">{PHONE2}</a></p><a href="{MAP_LINK}" target="_blank" rel="noopener">Get directions</a></div>
    <div class="lpanel" role="tabpanel" id="p-unit" aria-labelledby="t-unit" hidden><address>Manufacturing unit: {', '.join(UNIT_LINES)}</address><p>Contact: M.S. Rajan, <a href="tel:{PHONE1_T}">{PHONE1}</a></p><p class="note">Please call before visiting the unit.</p></div>
  </div>
</div></section>'''

def why(cls='sec'):
    items = ''.join(f'<div><span class="ic">{I[ic]}</span><h3>{t}</h3><p>{d}</p></div>' for ic, t, d in WHY)
    return f'<section class="{cls}" aria-labelledby="wy-h"><div class="wrap">{shead("What you can expect from us", "", "wy-h")}<div class="why">{items}</div></div></section>'

def steps(cls='sec paper'):
    li = ''.join(f'<li><h3>{t}</h3><p>{d}</p></li>' for t, d in STEPS)
    return f'''<section class="{cls}" aria-labelledby="st-h"><div class="wrap">
  {shead('From enquiry to delivery', 'Four steps, and you sign off the proof before anything is printed.', 'st-h', ('Artwork guide', 'resources.html'))}
  <ol class="steps">{li}</ol>
</div></section>'''

def shelf(links, cls='sec paper', title='On the same shelf'):
    li = ''.join(f'<li><a href="{h}"><b>{t}</b><span>{s}</span></a></li>' for h, t, s in links)
    return f'<section class="{cls}" aria-labelledby="sh-h"><div class="wrap"><h2 id="sh-h" style="font-size:clamp(26px,2.4vw,34px);margin-bottom:24px">{title}</h2><ul class="shelf">{li}</ul></div></section>'

BARS = '<svg viewBox="0 0 90 40" preserveAspectRatio="none" fill="#1d1f24" aria-hidden="true"><path d="M0 0h3v40H0zM5 0h1v40H5zM8 0h2v40H8zM13 0h1v40h-1zM16 0h3v40h-3zM21 0h1v40h-1zM24 0h2v40h-2zM28 0h1v40h-1zM31 0h3v40h-3zM36 0h1v40h-1zM39 0h2v40h-2zM43 0h3v40h-3zM48 0h1v40h-1zM51 0h1v40h-1zM54 0h3v40h-3zM59 0h2v40h-2zM63 0h1v40h-1zM66 0h3v40h-3zM71 0h1v40h-1zM74 0h2v40h-2zM78 0h1v40h-1zM81 0h3v40h-3zM86 0h1v40h-1zM88 0h2v40h-2z"/></svg>'
def finishes(cls='sec'):
    sw = ''
    for key, t, name, note in FINISHES:
        extra = BARS if key == 'bar' else ''
        sw += f'<div class="sw {key}" tabindex="0" role="button" aria-label="{name}: {note}"><div class="s">{extra}<div class="t" aria-hidden="true">{t}</div></div><div class="n"><b>{name}</b><span>{note}</span></div></div>'
    return f'''<section class="{cls}" id="finishes" aria-labelledby="fi-h"><div class="wrap">
  {shead('Finishes you can see and feel', 'Hover or tap a sample. These are the finishes customers ask for most.', 'fi-h', ('Foil, metallic and embossed labels', 'foil-embossed-labels.html'))}
  <div class="book">{sw}</div>
</div></section>'''

def stock_table(rows):
    tr = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in rows)
    return f'<div class="tscroll"><table class="rtable"><thead><tr><th scope="col">Face stock</th><th scope="col">Best for</th><th scope="col">Holds up to</th><th scope="col">Ribbon</th></tr></thead><tbody>{tr}</tbody></table></div>'

# ---------- pages ----------
def home():
    under = ''.join(f'<u data-k="{k}" style="--c:var(--{c})">{t.lower()}</u>' + (', ' if k < 2 else (' and ' if k == 2 else '')) for k, (t, c, *_r) in enumerate(HERO_CARDS))
    fan = [(-2.6, 30), (2.2, 60), (1.8, 45), (-2.2, 75)]
    labs = ''.join(f'<a class="lab" href="{slug}.html" data-k="{k}" data-cursor="Open" style="--c:var(--{c});--r:{fan[k][0]}deg;--z:{fan[k][1]}px;--k:{k}"><span class="im">{img(im, alt, lazy=False, sizes="(max-width: 960px) 50vw, 22vw")}</span><span class="t"><b>{t}</b><span>{line}</span></span><i class="flap" aria-hidden="true"></i></a>' for k, (t, c, line, slug, im, alt) in enumerate(HERO_CARDS))
    hero = f'''<section class="hero" aria-labelledby="h1"><div class="hglow" aria-hidden="true"></div><div class="wrap">
  <div class="copy"><h1 id="h1">Labels for products that get {under}</h1>
    <p class="lead">{NAME} is a label manufacturer in Balarengapuram, Madurai. We match the stock and adhesive to what your product goes through, print and finish at our own unit, and supply the barcode printers and ribbons that print them.</p>
    <div class="ctas"><a class="btn p" href="#get-quote">Get my quote {AR}</a>{wacard()}</div>
    <ul class="stats"><li><b>Since 1992</b><span>Family-run, in Madurai</span></li><li><b>10 label ranges</b><span>Paper, film, foil and hologram</span></li><li><b>Printers &amp; ribbons</b><span>Matched to your labels</span></li></ul></div>
  {board(f'<div class="labs">{labs}</div>', seal=True)}
</div></section>'''
    body = (hero + web_band() + industry_grid('sec') + work('sec paper') + range_rows('sec tint') + press_section('sec')
            + printer_band() + fails_cards('sec') + faq_block(FAQS[:6], cls='sec paper') + quote_location('sec'))
    page('index.html', 'Label Manufacturer in Madurai | Sri Karpaga Vinayagar Labels',
         'Self-adhesive label manufacturer in Madurai since 1992: barcode and thermal labels, textile and jewellery tags, food, pharma and beauty labels, hologram and security labels. Dealer for barcode printers and ribbons.',
         'index', body, [{"@type": "WebSite", "@id": BASE + "#site", "url": BASE, "name": NAME, "publisher": {"@id": ORG_ID}}, faq_ld(FAQS[:6])])

def industries_page():
    trail = [('Home', 'index.html'), ('Industries', 'industries.html')]
    body = phero(trail, 'Labels for the trade you are in', 'Every trade asks something different of a label. Here is what we make for each, and the ranges to look at.', 'labels/ind-textiles.jpg', 'Folded white cotton dhotis beside copper, gold and silver label rolls')
    jump = ''.join(f'<li><a href="#{k}">{n.split(",")[0].split(" and ")[0]}</a></li>' for k, n, *_ in INDUSTRIES)
    body += f'<nav class="jump" aria-label="Industries on this page"><div class="wrap"><ul>{jump}</ul></div></nav>'
    for n_, (k, n, line, typ, rngs, im, alt) in enumerate(INDUSTRIES):
        chips = ''.join(f'<li>{t}</li>' for t in typ)
        links = ''.join(f'<a class="lnk" href="{s}.html">{PBY[s]["name"]} {I["arrow"]}</a>' for s in rngs)
        body += f'''<section class="sec{' paper' if n_ % 2 else ''} indsec" id="{k}" aria-labelledby="h-{k}"><div class="wrap split{' rev' if n_ % 2 else ''}">
  <div class="copy"><h2 id="h-{k}">{n}</h2><p class="lead" style="margin-top:16px">{line}</p>
    <h3 class="sub">Labels we make for you</h3><ul class="chips">{chips}</ul>
    <div class="rlinks">{links}</div></div>
  <figure class="photo"><i class="ol" data-speed="0.06" aria-hidden="true"></i>{img(im, alt)}</figure>
</div></section>'''
    page('industries.html', 'Labels by Industry | Sri Karpaga Vinayagar Labels, Madurai',
         'Labels for textiles and garments, jewellery, pharma, beauty, food and sweets, automotive and engineering, retail billing and warehousing, made in Madurai.',
         'industries', body, [crumbs_ld(trail)])

def about():
    trail = [('Home', 'index.html'), ('About us', 'about.html')]
    body = phero(trail, 'About Sri Karpaga Vinayagar Labels', 'A family-run label manufacturer in Madurai, making self-adhesive labels since 1992.', 'labels/jewellery-green-roll.jpg', 'Roll of green dumbbell jewellery tag labels', ctas=False)
    body += f'''<section class="sec" aria-labelledby="os-h"><div class="wrap split">
  <div class="copy"><h2 id="os-h">From a screen printing unit to a full label house</h2>
    <p style="margin-top:22px">Sri Karpaga Vinayagar Labels was established in 1992 as Sri Karpaga Vinayagar Screen Printing, in Madurai. We manufacture a wide range of self-adhesive labels, barcode sticker labels and thermal ribbons.</p>
    <p>Our years in the industry have let us build a quality range of self-adhesive stickers and product labels, barcode labels, thermal ribbons, A4 size label sheets, hot stamping foil and holographic labels, security labels and serial number labels.</p>
    <p>We have always brought new technology and machinery into our unit. That is how a screen printing unit grew into the label supplier for textile showrooms, jewellers, bakeries, pharma companies and engineering plants.</p>
    <p>Today we are also a dealer for barcode printers, scanners and ribbons, so customers can get their labels and the equipment to print them from one place. Labels remain our main business.</p></div>
  <figure class="photo"><i class="ol" data-speed="0.06" aria-hidden="true"></i>{img('labels/press-web.jpg', 'Label web running over the press rollers')}</figure>
</div></section>
<section class="sec paper" aria-labelledby="tn-h"><div class="wrap">
  {shead('What has changed since 1992, and what has not', '', 'tn-h')}
  <div class="then-now">
    <div><span class="yr">1992</span><h3>Sri Karpaga Vinayagar Screen Printing</h3><p>The business began as a screen printing unit in Madurai. The same family runs it today.</p></div>
    <div><span class="yr">Today</span><h3>Sri Karpaga Vinayagar Labels</h3><p>A self-adhesive label manufacturer and dealer for barcode printers, scanners and ribbons.</p>
      <ul class="ticks"><li>Barcode, thermal and serial number labels</li><li>Textile, jewellery, food, pharma and beauty labels</li><li>Hologram, void and security labels</li><li>Hot stamping foil, A4 label sheets and thermal ribbons</li></ul></div>
  </div>
</div></section>
<section class="sec" aria-labelledby="mv-h"><div class="wrap">
  {shead('Mission, vision and values', '', 'mv-h')}
  <div class="mv"><div><h3>Our mission</h3><p>Make labels that do their job: they stick, they scan, they last, and they make the product look right.</p><i class="flap" aria-hidden="true"></i></div><div><h3>Our vision</h3><p>To be the label supplier businesses in Tamil Nadu call first, for every label and the printers that run them.</p><i class="flap" aria-hidden="true"></i></div></div>
  <div class="values" style="margin-top:clamp(32px,4vw,48px)">
    <div><h3>Straight answers</h3><p>Clear quotes and honest advice on stock and finish, even when the cheaper option will do.</p></div>
    <div><h3>Proof first</h3><p>Nothing goes to press until you have seen and approved it.</p></div>
    <div><h3>On time</h3><p>We plan your job around your dispatch date, not ours.</p></div>
    <div><h3>Ready for the repeat order</h3><p>We keep your specifications so the next order matches the last.</p></div>
  </div>
</div></section>'''
    body += press_section('sec paper', h='Where your labels are made') + quote_location('sec', 'visit')
    page('about.html', 'About Us | Sri Karpaga Vinayagar Labels, Madurai',
         'Sri Karpaga Vinayagar Labels began in 1992 as Sri Karpaga Vinayagar Screen Printing in Madurai. Today we make self-adhesive, barcode, hologram and security labels and deal in barcode printers and ribbons.',
         'about', body, [crumbs_ld(trail), {"@type": "AboutPage", "url": BASE + "about.html", "about": {"@id": ORG_ID}}])

def why_page():
    trail = [('Home', 'index.html'), ('Why choose us', 'why-us.html')]
    body = phero(trail, 'Why choose us', 'What you can expect when you order labels from us: the right stock for the job, a proof before printing, delivery on the date we agree, and one place for labels, printers and ribbons.', 'labels/press-proof.jpg', 'A proof sheet of colour labels with a magnifier loupe and a steel ruler')
    body += why('sec')
    body += f'''<section class="sec paper" aria-labelledby="qa-h"><div class="wrap split">
  <div class="copy"><h2 id="qa-h">How we keep every order consistent</h2>
    <p style="margin-top:22px">A label fails in small ways: it lifts on a curved jar, the barcode will not scan, the colour drifts from the last order. These are the checks we build into every job to stop that happening.</p>
    <ul class="ticks" style="margin-top:24px"><li>Stock and adhesive chosen for your surface, storage and handling</li><li>Artwork, colours, size and text checked on the proof you approve</li><li>Barcode size, quiet zone and contrast checked before printing</li><li>Labels wound or sheeted to suit your printer or applicator</li><li>Your specifications kept on file so repeat orders match</li></ul></div>
  <figure class="photo"><i class="ol" data-speed="0.06" aria-hidden="true"></i>{img('labels/press-rewind.jpg', 'Barcode label rolls stacked beside a rewinding machine')}</figure>
</div></section>'''
    body += steps('sec') + printer_band() + range_rows('sec tint', 'Ten label ranges, one supplier', 'From barcode rolls to gold foil sweet box seals, every range is made to your size and artwork.')
    page('why-us.html', 'Why Choose Us | Sri Karpaga Vinayagar Labels',
         'Why businesses choose Sri Karpaga Vinayagar Labels: labels made to your size and artwork, a proof before print, quality checks, on-time delivery, fair pricing, and barcode printers and ribbons from the same supplier.',
         'why-us', body, [crumbs_ld(trail)])

def products_page():
    trail = [('Home', 'index.html'), ('Labels', 'products.html')]
    body = phero(trail, 'Our label ranges', 'Self-adhesive labels in paper, film, foil and hologram, made to your size and artwork, on rolls or sheets. Barcode labels are our main line; every range below is made at our unit in Madurai.', 'labels/hero-group.jpg', 'Colour, foil border and plain white label rolls')
    body += range_rows('sec', 'Pick a range', 'Each page lists the label types, face stocks, finishes and the problems we help customers avoid.')
    fm = ''.join(f'<li><h3>{t}</h3><p>{d}</p></li>' for t, d in FORMATS)
    body += f'''<section class="sec cream" aria-labelledby="fm-h"><div class="wrap">
  {shead('Rolls, sheets, shapes and finishes', 'Any range can be made in these formats. Tell us how the label will be applied and we will suggest one.', 'fm-h')}
  <ul class="kinds">{fm}</ul>
</div></section>
<section class="sec" id="materials" aria-labelledby="mt-h"><div class="wrap">
  {shead('Which face stock does what', 'The face stock decides what the label can survive, and which ribbon prints it best.', 'mt-h')}
  {stock_table([STOCKS[k] for k in ('dt', 'chromo', 'maplitho', 'synthetic', 'pp', 'pet', 'metallic', 'holo')])}
  <div class="two-col" style="margin-top:clamp(32px,4vw,48px)"><div><h3 class="sub">Adhesives, formats and extras</h3>
    <ul class="ticks"><li>Permanent or removable adhesive; high-tack for oily or curved surfaces</li><li>Rolls wound to fit your barcode printer or applicator</li><li>A4 sheets for office laser and inkjet printers</li><li>Any shape: rectangle, round, oval or a custom die-cut outline</li><li>Gloss or matte varnish, lamination, hot foil and embossing</li><li>Serial numbers, barcodes and blank panels for batch coding</li></ul></div>
    <div class="askbox"><h3 class="sub">Not sure what to choose?</h3><p>Tell us what the label goes on and where it will be used, and we will recommend the stock and finish.</p><a class="btn p" href="contact.html#quote">Ask for a recommendation {AR}</a><i class="flap" aria-hidden="true"></i></div></div>
</div></section>'''
    body += work('sec paper') + finishes('sec')
    page('products.html', 'Label Ranges & Materials | Sri Karpaga Vinayagar Labels',
         'Barcode and thermal labels, textile and garment labels, jewellery tags, pharma, beauty and food labels, industrial labels, hologram and security labels, foil and embossed labels, plain and A4 sheet labels.',
         'products', body, [crumbs_ld(trail), {"@type": "CollectionPage", "url": BASE + "products.html", "name": "Label ranges", "hasPart": [{"@type": "WebPage", "url": BASE + p['slug'] + '.html', "name": p['name']} for p in PRODUCTS]}])

def product_page(p):
    trail = [('Home', 'index.html'), ('Labels', 'products.html'), (p['name'], p['slug'] + '.html')]
    body = phero(trail, p['h1'], p['lead'], p['img'], p['alt'], product=p['slug'], extra=docket(p))
    if p['slug'] in STOCK_RANGES:
        body += stock_strip(STOCK_RANGES[p['slug']])
    kinds = ''.join(f'<li><h3>{t}</h3><p>{d}</p><a class="lnk" href="contact.html?product={p["slug"]}#quote" data-product="{p["slug"]}">Quote this label {I["arrow"]}</a></li>' for t, d in p['types'])
    uses = ''.join(f'<li>{u}</li>' for u in p['uses'])
    body += f'''<section class="sec cream" aria-labelledby="ty-h"><div class="wrap">
  {shead(f'{p["name"]} we print', 'Common jobs in this range. Choose one and the quote form opens with the range filled in.', 'ty-h')}
  <ul class="kinds">{kinds}</ul>
  <h3 class="sub">Who orders them</h3><ul class="chips">{uses}</ul>
</div></section>
<section class="sec" aria-labelledby="sk-h"><div class="wrap">
  {shead('Which face stock for this range', 'The face stock decides what the label can survive, and which ribbon prints it best. If paper is enough for your product, we will say so.', 'sk-h', ('All materials', 'products.html#materials'))}
  {stock_table(p['stocks'])}
</div></section>'''
    fr = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in p['fail'])
    body += f'''<section class="sec dark" aria-labelledby="fl-h"><div class="wrap">
  {shead('What goes wrong, and what we change', 'Each one is settled before printing, not after the complaint.', 'fl-h')}
  <div class="tscroll"><table class="ftab"><thead><tr><th scope="col">On the product</th><th scope="col">Why it happens</th><th scope="col">What we change</th></tr></thead><tbody>{fr}</tbody></table></div>
  <div class="fcta"><p>Send a photo of the label that failed and the product it was on. We will tell you what to change.</p>{wacard('Send the photo', 'Hello, I would like to send a photo of a label that failed.')}</div>
</div></section>'''
    gal = [(p['img'], p['alt'])] + [g for g in p['gallery'] if g[0] != p['img']]
    seen = set(); gal = [g for g in gal if not (g[0] in seen or seen.add(g[0]))][:6]
    if len(gal) < 4:
        gal += [x for x in PRESS if x[0] not in seen][:4 - len(gal)]
    dk = dict(p['docket'])
    rows = [('Supplied as', dk.get('Supplied as', 'Rolls or sheets, to your size')), ('Prints with', dk.get('Prints with', 'Your printer, or pre-printed by us')),
            ('Proof first', 'Nothing goes to print until you approve the artwork, size, colour and finish.'), ('Repeat orders', 'We keep your specifications on file so the next order matches the last.')]
    body += press_section('sec', gal, f'{p["name"]}, as they leave our unit', rows, ('See every range', 'products.html'))
    body += faq_block(p['faqs'], f'Before you order {p["nav"].lower()}', cls='sec paper')
    rel = [(f'{s}.html', PBY[s]['name'], PBY[s]['card']) for s in p['related']]
    rel += [('resources.html', 'Artwork guide', 'Files, bleed, barcodes and roll direction'), ('products.html#materials', 'Choosing a face stock', 'Paper, PP, polyester, foil and hologram'), ('printers-ribbons.html', 'Printers and ribbons', 'Matched to the labels you buy')]
    body += shelf(rel[:6], 'sec')
    page(p['slug'] + '.html', f"{p['title']} | Sri Karpaga Labels", p['desc'], p['slug'], body,
         [crumbs_ld(trail), {"@type": "Service", "name": p['name'], "serviceType": "Label printing", "description": p['desc'], "provider": {"@id": ORG_ID}, "areaServed": "IN", "url": BASE + p['slug'] + '.html', "image": BASE + 'assets/' + p['img']}, faq_ld(p['faqs'])])

def printers_page():
    trail = [('Home', 'index.html'), ('Printers & ribbons', 'printers-ribbons.html')]
    body = phero(trail, 'Barcode printers, scanners and ribbons', 'Labels are our main business, and we are also a dealer for barcode printers, scanners and thermal ribbons. Buy them together and we will match the label size, core and ribbon so your first roll prints right.', 'labels/ribbon-and-labels.jpg', 'Thermal transfer ribbon beside a roll of blank labels', product='printers')
    items = [
        ('Barcode printers', 'Thermal transfer and direct thermal printers for counters, stores, warehouses and production lines.'),
        ('Barcode scanners', 'Handheld scanners for billing counters, stock checks and dispatch.'),
        ('Thermal transfer ribbons', 'Wax, wax-resin and resin ribbons in the widths and lengths your printer takes.'),
        ('Thermal paper rolls', 'Billing and POS rolls for counters, weighing scales and handheld machines.'),
        ('Labels to match', 'Blank and pre-printed barcode labels wound to fit the printer you buy.'),
        ('Setup help', 'We help you match label size, ribbon and printer settings when you start.'),
    ]
    t = ''.join(f'<li><h3>{a}</h3><p>{b}</p><a class="lnk" href="contact.html?product=printers#quote" data-product="printers">Ask for a price {I["arrow"]}</a></li>' for a, b in items)
    body += f'''<section class="sec cream" aria-labelledby="pi-h"><div class="wrap">
  {shead('Everything to print labels in-house', 'Tell us what you want to print and how many labels a day, and we will suggest the kit.', 'pi-h')}
  <ul class="kinds">{t}</ul>
</div></section>
<section class="sec" aria-labelledby="rgd-h"><div class="wrap">
  {shead('Which ribbon goes with which label?', 'The right ribbon decides how long the print lasts. Use this as a starting point; we will confirm for your labels.', 'rgd-h')}
  <div class="tscroll"><table class="rtable"><thead><tr><th scope="col">Ribbon</th><th scope="col">Use it on</th><th scope="col">Good for</th></tr></thead><tbody>
    <tr><th scope="row">Wax</th><td>Paper labels (chromo, maplitho)</td><td>Shipping, retail price and short-life labels</td></tr>
    <tr><th scope="row">Wax-resin</th><td>Coated paper and PP film</td><td>Product labels, cartons, labels that get handled</td></tr>
    <tr><th scope="row">Resin</th><td>Polyester and synthetic tags</td><td>Jewellery tags, auto parts, chemicals, oil and heat exposure</td></tr>
  </tbody></table></div>
</div></section>'''
    body += printer_band()
    body += f'''<section class="sec" aria-labelledby="tg-h"><div class="wrap split">
  <div class="copy"><h2 id="tg-h">Why buy the printer, ribbon and labels together</h2>
    <ul class="ticks" style="margin-top:24px"><li>Labels wound to the right core and roll size for your printer</li><li>Ribbon matched to the label stock, so print does not smudge or fade</li><li>One number to call if something does not print right</li><li>Repeat orders of labels and ribbons from the same place</li></ul>
    <div class="ctas"><a class="btn p" href="barcode-labels.html">See our barcode labels {AR}</a></div></div>
  <figure class="photo"><i class="ol" data-speed="0.06" aria-hidden="true"></i>{img('labels/barcode-roll.jpg', 'Barcode label roll')}</figure>
</div></section>'''
    faqs = [
        ('Do you sell barcode printers and scanners?', 'Yes. We are a dealer for barcode printers, scanners and ribbons. Tell us what you want to print and how many labels a day, and we will suggest a model.'),
        ('Can you supply ribbons for the printer I already have?', 'Yes. Send us the printer model and the label you print on, and we will supply ribbons in the right width, length and type.'),
        ('Do you supply thermal paper rolls?', 'Yes. Billing and POS thermal rolls are available along with barcode labels.'),
    ]
    body += faq_block(faqs, 'Printers and ribbons: common questions', cls='sec paper')
    page('printers-ribbons.html', 'Barcode Printers, Scanners & Ribbons in Madurai | Sri Karpaga Labels',
         'Dealer for barcode printers, barcode scanners, wax, wax-resin and resin thermal transfer ribbons and thermal paper rolls in Madurai, with matching barcode labels.',
         'printers', body, [crumbs_ld(trail), faq_ld(faqs)])

UNWIND = [('Top edge first', 0), ('Bottom edge first', 180), ('Right edge first', 90), ('Left edge first', 270)]
def unwind_svg(rot):
    return f'''<svg viewBox="0 0 160 120" aria-hidden="true"><circle cx="40" cy="60" r="34" fill="#faf8f5" stroke="#1d1f24" stroke-width="2"/><circle cx="40" cy="60" r="10" fill="#fff" stroke="#1d1f24" stroke-width="2"/><path d="M40 26h112v68H40" fill="#fff" stroke="#1d1f24" stroke-width="2"/><g transform="translate(110 60) rotate({rot})"><rect x="-22" y="-26" width="44" height="52" rx="4" fill="#fff4ec" stroke="#ff6600" stroke-width="2"/><path d="M-10 6 0-10 10 6" fill="none" stroke="#b84800" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><text x="0" y="20" text-anchor="middle" font-family="Arial" font-weight="700" font-size="10" fill="#b84800">ABC</text></g><path d="M74 60h-8" stroke="#1d1f24" stroke-width="2"/></svg>'''

def resources_page():
    trail = [('Home', 'index.html'), ('Artwork guide & FAQs', 'resources.html')]
    body = phero(trail, 'Artwork guide and FAQs', 'Getting the artwork and roll details right the first time saves days. Use this checklist before you send a file, and look through the questions we are asked most.')
    guide = [
        ('Send print-ready files', 'PDF, AI, CDR or EPS with fonts converted to outlines. If you only have a JPG or PNG, send the largest version you have.'),
        ('Use 300 dpi images', 'Photos and logos should be at least 300 dpi at the printed size, or they will look soft.'),
        ('Add 2 mm bleed', 'Extend background colours and images 2 mm past the cut line so no white edge shows.'),
        ('Keep text inside the safe area', 'Keep text and logos at least 1.5 mm inside the cut line.'),
        ('Tell us the colours', 'Give Pantone or CMYK values for brand colours you need to match.'),
        ('Size the barcode properly', 'Keep the barcode at full size with a clear quiet zone on both sides, printed dark on a light background.'),
        ('Give the size, shape and quantity', 'Label width and height, corner shape or a die-line, and the quantity per design.'),
        ('Tell us how it will be applied', 'By hand, applicator or printer. For rolls, share the core size, labels across and unwind direction.'),
    ]
    g = ''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in guide)
    uw = ''.join(f'<figure>{unwind_svg(r)}<figcaption>{n}</figcaption></figure>' for n, r in UNWIND)
    body += f'''<section class="sec paper" aria-labelledby="ag-h"><div class="wrap">
  {shead('Before you send your artwork', 'Eight checks that save a round of proofs.', 'ag-h')}
  <ol class="guide">{g}</ol>
</div></section>
<section class="sec" aria-labelledby="uw-h"><div class="wrap">
  {shead('Which way should the labels come off the roll?', 'Applicators and some printers need labels to unwind in a set direction. Tell us which edge of the label should come off the roll first.', 'uw-h')}
  <div class="unwind">{uw}</div>
</div></section>'''
    body += faq_block(FAQS, 'Frequently asked questions', cls='sec paper')
    page('resources.html', 'Label Artwork Guide & FAQs | Sri Karpaga Labels',
         'How to prepare label artwork: file types, 300 dpi, 2 mm bleed, safe area, barcode size and roll unwind direction. Plus answers to common questions about our labels.',
         'resources', body, [crumbs_ld(trail), faq_ld(FAQS)])

def contact_page():
    trail = [('Home', 'index.html'), ('Contact', 'contact.html')]
    body = phero(trail, 'Contact us', 'Call, WhatsApp or send the form. Tell us the label size, quantity and what you are labelling, and we will come back with a price.', ctas=False)
    body += f'''<section class="sec tight" aria-labelledby="ct-h"><div class="wrap">
  <h2 id="ct-h" class="sr">Ways to reach us</h2>
  <div class="ccards">
    <a href="tel:{PHONE1_T}"><i>{I['phone']}</i><b>Call</b><span>{PHONE1}<br>{PHONE2}</span></a>
    <a class="wa" href="{wa_link()}" target="_blank" rel="noopener"><i>{I['wa']}</i><b>WhatsApp</b><span>{PHONE1}</span></a>
    <a href="mailto:{EMAIL}"><i>{I['mail']}</i><b>Email</b><span>{EMAIL}</span></a>
    <a href="{MAP_LINK}" target="_blank" rel="noopener"><i>{I['pin']}</i><b>Visit our office</b><span>Balarengapuram, Madurai 625009</span></a>
  </div>
</div></section>'''
    body += quote_location('sec paper', 'quote-sec')
    body += f'''<section class="sec tight" aria-labelledby="bz-h"><div class="wrap"><div class="biz"><h2 id="bz-h">Business details</h2><p>{NAME}<br>Contact: M.S. Rajan<br>GSTIN {GSTIN}</p></div></div></section>'''
    page('contact.html', 'Contact Us | Sri Karpaga Vinayagar Labels, Madurai',
         'Call 94433 26264 or 97897 13714, WhatsApp, or email karpagalabels@gmail.com. Office: 26/1A, GG Road, Balarengapuram, Madurai 625009. GSTIN 33BICPR7542H1Z6.',
         'contact', body, [crumbs_ld(trail), {"@type": "ContactPage", "url": BASE + "contact.html", "about": {"@id": ORG_ID}}])

def notfound():
    body = f'''<section class="phero slim"><div class="wrap"><div><h1>Page not found</h1><p class="lead">The page you were looking for has moved or no longer exists. Try our label ranges, or get in touch.</p><div class="ctas"><a class="btn p" href="products.html">See our labels {AR}</a><a class="btn o" href="contact.html">Contact us</a></div></div></div></section>'''
    page('404.html', 'Page not found | Sri Karpaga Vinayagar Labels', 'This page could not be found.', '', body)

# ---------- v8: label-web ticker, ready stock ----------
STOCK_SHEET = '1HH7yJ5TVw2F5rMbtMRLDDEv5MbvSG09yJPONN8w9ab4'
STOCK_CSV = f'https://docs.google.com/spreadsheets/d/{STOCK_SHEET}/gviz/tq?tqx=out:csv&sheet=Stock&headers=1'
STOCK_GROUPS = ['Paper labels', 'Thermal labels', 'Colour stickers', 'Polyester labels', 'Jewellery tags', 'Tags', 'Ribbons and rolls']
STOCK_RANGES = {'plain-printed-labels': 'Paper labels', 'barcode-labels': 'Thermal labels', 'jewellery-labels': 'Jewellery tags'}

def web_band():
    icon = {s: ic for s, ic, _ in MENU_TYPES + MENU_TRADES}
    shapes = ['pill', 'tag', 'soft', 'pill', 'rect', 'tag']
    tones = ['o', 'white', 'gold', 'ink', 'holo', 'white', 'teal', 'o', 'white', 'gold']
    def li(k, p, hidden=False):
        t = ' tabindex="-1"' if hidden else ''
        return f'<li><a class="tk s-{shapes[k % len(shapes)]} t-{tones[k % len(tones)]}" href="{p["slug"]}.html"{t}><i>{I[icon.get(p["slug"], "roll")]}</i>{p["nav"]}</a></li>'
    items = ''.join(li(k, p) for k, p in enumerate(PRODUCTS))
    stock = '<li><a class="tk s-soft t-live" href="ready-stock.html"{t}><i class="dot"></i>Ready stock sizes</a></li>'
    copy = ''.join(li(k, p, True) for k, p in enumerate(PRODUCTS))
    return f'''<section class="web" aria-label="Our label ranges"><div class="liner" aria-hidden="true"></div>
  <div class="track"><ul>{items}{stock.format(t='')}</ul><ul aria-hidden="true">{copy}{stock.format(t=' tabindex="-1"')}</ul></div>
</section>'''

def stock_strip(group):
    return f'''<section class="sec tight sstrip-sec" aria-label="Ready stock"><div class="wrap"><a class="sstrip" href="ready-stock.html#{quote(group)}" data-cursor="Open">
  <span class="pulse" aria-hidden="true"></span><span><b>Need them today? See {group.lower()} we keep in stock</b><small>Our staff update the ready stock list every day.</small></span><span class="go">{I['arrow']}</span></a></div></section>'''

def stock_page():
    trail = [('Home', 'index.html'), ('Labels', 'products.html'), ('Ready stock sizes', 'ready-stock.html')]
    snap = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stock', 'snapshot.json'), encoding='utf-8'))
    snap = [{k: r[k] for k in ('size', 'type', 'group')} for r in snap if r.get('show')]
    chips = '<button type="button" class="gchip" aria-pressed="true" data-g="">All</button>' + ''.join(f'<button type="button" class="gchip" aria-pressed="false" data-g="{g}">{g}</button>' for g in STOCK_GROUPS)
    body = phero(trail, 'Ready stock sizes', 'Plain labels, tags and ribbons we keep in stock at our Madurai unit. Our staff update this list every day. Find your size, then call or WhatsApp to confirm and collect.', ctas=False)
    body += f'''<section class="sec stock-sec" aria-labelledby="sk-list"><div class="wrap">
  <h2 id="sk-list" class="sr">Stock list</h2>
  <div class="sbar">
    <p class="live" data-state="loading"><i aria-hidden="true"></i><span>Loading today's stock</span></p>
    <p class="scount" aria-live="polite"></p>
  </div>
  <div class="sctl">
    <label class="ssearch"><span class="sr">Search sizes</span>{I['search']}<input type="search" id="sq" placeholder="Try 50 x 25, jewellery or ribbon" autocomplete="off" inputmode="search"></label>
    <label class="stog"><input type="checkbox" id="sin"><span class="tg"><i></i></span>Hide out of stock</label>
  </div>
  <div class="gchips" role="group" aria-label="Filter by group">{chips}</div>
  <div class="sgrid" id="sgrid" data-src="{STOCK_CSV}"><noscript><p>Turn on JavaScript to see the stock list, or call {PHONE1}.</p></noscript></div>
  <div class="sempty" hidden><h3>We don't keep that size in stock</h3><p>We print any size to order. Send the size and quantity and we will give you a date.</p>{wacard('Ask about a size', 'Hello, I need labels in this size:')}</div>
  <p class="snote">Stock moves through the day, so please confirm on a call or WhatsApp before you come to collect. Any size not listed here is made to order.</p>
  <script type="application/json" id="stock-snap">{json.dumps(snap, ensure_ascii=False)}</script>
</div></section>'''
    body += f'''<section class="sec paper" aria-labelledby="mo-h"><div class="wrap split">
  <div class="copy"><h2 id="mo-h">Not on the list? We print it to order</h2>
    <p style="margin-top:22px">Ready stock covers the sizes customers ask for most. Any other size, shape, stock or print is made to order at our unit, with a proof before printing.</p>
    <div class="ctas"><a class="btn p" href="contact.html#quote">Get a quote for my size {AR}</a>{wacard()}</div></div>
  <figure class="photo"><i class="ol" data-speed="0.06" aria-hidden="true"></i>{img('labels/plain-colour-rolls.jpg', 'Plain and colour label rolls')}</figure>
</div></section>'''
    page('ready-stock.html', 'Ready Stock Label Sizes in Madurai | Sri Karpaga Vinayagar Labels',
         'Plain, thermal, polyester and jewellery labels, tags and barcode ribbons we keep in ready stock in Madurai, updated every day by our staff.',
         'stock', body, [crumbs_ld(trail)])

def seo_files():
    pages = ['', 'about.html', 'why-us.html', 'products.html', 'industries.html'] + [p['slug'] + '.html' for p in PRODUCTS] + ['printers-ribbons.html', 'ready-stock.html', 'resources.html', 'contact.html']
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
        f'  <url><loc>{BASE}{u}</loc><lastmod>2026-12-04</lastmod><priority>{"1.0" if u == "" else "0.8"}</priority></url>\n' for u in pages) + '</urlset>\n'
    open(os.path.join(OUT, 'sitemap.xml'), 'w').write(sm)
    open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n')

def menu_thumbs():
    from PIL import Image
    d = os.path.join(A, 'menu'); os.makedirs(d, exist_ok=True)
    for name, src in (('labels', 'press-diecut'), ('industries', 'ind-retail'), ('company', 'press-web')):
        im = Image.open(os.path.join(A, 'labels', src + '-800.jpg')).convert('RGB')
        w, h = im.size; ch = int(w / 2)
        top = max(0, (h - ch) // 2)
        im.crop((0, top, w, top + ch)).resize((480, 240), Image.LANCZOS).save(os.path.join(d, name + '.jpg'), quality=80, optimize=True, progressive=True)

# ---------- v9: professional pass. Plain frames, spec-led hero, range explorer ----------
SPEC_KEYS = ('Goes on', 'Face stock', 'Adhesive', 'Finish')

def phero(trail, h1, lead, image=None, alt='', ctas=True, product=None, extra=''):
    c = ''
    if ctas:
        q = f'contact.html?product={product}#quote' if product else 'contact.html#quote'
        dp = f' data-product="{product}"' if product else ''
        c = f'<div class="ctas"><a class="btn p" href="{q}"{dp}>Get my quote {AR}</a>{wacard()}</div>'
    right = ''
    if image:
        right = f'<div class="pmedia{" has-docket" if extra else ""}"><figure class="pm">{img(image, alt, lazy=False, sizes="(max-width: 960px) 100vw, 46vw")}</figure>{extra}</div>'
    return f'''<section class="phero{'' if image else ' slim'}"><div class="wrap">
  <div class="pcopy">{crumbs(trail)}<h1>{h1}</h1><p class="lead">{lead}</p>{c}</div>{right}
</div></section>'''

def industry_grid(cls='sec'):
    cs = ''.join(f'<a class="ind" href="industries.html#{k}"><figure>{img(im, alt, sizes=("(max-width: 1000px) 100vw, 50vw" if j == 0 else "(max-width: 1000px) 50vw, 25vw"))}</figure><div class="b"><h3>{n}</h3><p>{IND_LINE[k]}</p></div><span class="go">{I["arrow"]}</span></a>' for j, (k, n, line, typ, rngs, im, alt) in enumerate(INDUSTRIES))
    return f'''<section class="{cls}" aria-labelledby="in-h"><div class="wrap">
  {shead('Every trade asks something different of a label', 'Pick yours. Each one shows the labels we make for it and the ranges to look at.', 'in-h')}
  <div class="inds bento">{cs}</div>
  <div class="after"><a class="opill" href="contact.html#quote">Not on the list? Describe the product {I['arrow']}</a></div>
</div></section>'''

def work(cls='sec', title='Labels we print again and again', sub='Hologram strips, metallic rolls, shaped stickers and showroom rolls, printed and finished at our unit in Madurai.'):
    cs = ''.join(f'<a class="wcard" href="{slug}.html"><figure>{img(im, alt, sizes="(max-width: 700px) 80vw, (max-width: 1000px) 50vw, 25vw")}</figure><div class="wb"><h3>{t}</h3><p>{d}</p><span class="lnk">{l} {I["arrow"]}</span></div></a>' for im, alt, t, d, slug, l in WORK)
    return f'''<section class="{cls}" aria-labelledby="wk-h"><div class="wrap">
  {shead(title, sub, 'wk-h')}
  <div class="works">{cs}</div>
</div></section>'''

def range_rows(cls='sec', title='Ten label ranges, one unit in Madurai', sub='Not sure which you need? Start with the closest. We will tell you if a simpler label will do the job.', hid='rg-h', link=('See ready stock sizes', 'ready-stock.html')):
    li, view = '', ''
    for k, p in enumerate(PRODUCTS):
        dk = dict(p['docket'])
        oncls = ' class="on"' if k == 0 else ''
        li += (f'<li><a href="{p["slug"]}.html" data-i="{k}"{oncls}><span class="th">{img(p["img"], "", sizes="72px")}</span>'
               f'<span class="rt"><b>{p["name"]}</b><span>{p["card"]}</span></span><span class="go">{I["arrow"]}</span></a></li>')
        rows = ''.join(f'<div><dt>{key}</dt><dd>{dk[key]}</dd></div>' for key in ('Face stock', 'Adhesive', 'Supplied as') if key in dk)
        view += f'<figure class="rx-p{" on" if k == 0 else ""}" data-i="{k}">{img(p["img"], p["alt"], sizes="(max-width: 960px) 1px, 42vw")}<figcaption><b>{p["name"]}</b><dl>{rows}</dl></figcaption></figure>'
    return f'''<section class="{cls}" id="ranges" aria-labelledby="{hid}"><div class="wrap">
  {shead(title, sub, hid, link)}
  <div class="rx"><ul class="rx-list">{li}</ul><div class="rx-view" aria-hidden="true">{view}</div></div>
</div></section>'''

def collage(items):
    def fig(s, c):
        return f'<figure><button type="button" data-full="assets/{s}" data-cap="{E(c)}" aria-label="Enlarge: {E(c)}">{img(s, c, sizes="(max-width: 900px) 50vw, 24vw")}</button><figcaption>{c}</figcaption></figure>'
    return '<div class="pgrid">' + ''.join(fig(s, c) for s, c in items[:4]) + '</div>'

def press_section(cls='sec', items=PRESS, h='Nothing prints until you approve the proof', rows=None, link=('Read the artwork guide', 'resources.html')):
    seq = rows is None
    rows = rows or [('You send', 'A photo of the product, the label size, the quantity and what the label goes through.'),
                    ('You approve', 'Artwork, size, colours and finish on a proof, with the face stock and adhesive named.'),
                    ('We print', 'Printing, foil, die-cutting and winding at our unit in Mela Anuppanadi, Madurai.'),
                    ('You label', 'Rolls wound to the core and direction your printer or applicator takes, or sheets for hand labelling.')]
    dl = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in rows)
    return f'''<section class="{cls}" aria-labelledby="pr-h"><div class="wrap press">
  {collage(items)}
  <div class="pcol"><h2 id="pr-h">{h}</h2><dl class="dlist{' seq' if seq else ''}">{dl}</dl><a class="opill" href="{link[1]}">{link[0]} {I['arrow']}</a></div>
</div></section>'''

def fails_cards(cls='sec'):
    pick = [('barcode-labels', 0), ('beauty-labels', 0), ('industrial-labels', 1)]
    cs = ''
    for slug, k in pick:
        prob, cause, fix = PBY[slug]['fail'][k]
        cs += (f'<article class="fx2"><p class="k">{PBY[slug]["nav"]}</p><h3>{prob}</h3>'
               f'<dl><div><dt>Why it happens</dt><dd>{cause.rstrip('.')}.</dd></div><div><dt>What we change</dt><dd>{fix.rstrip('.')}.</dd></div></dl>'
               f'<a class="lnk" href="{slug}.html">See {PBY[slug]["nav"].lower()} {I["arrow"]}</a></article>')
    return f'''<section class="{cls}" aria-labelledby="fl-h"><div class="wrap">
  {shead('What goes wrong with labels, and what we change', 'Most label problems come from the wrong stock, adhesive or ribbon. Here are three of the most common.', 'fl-h', ('All label ranges', 'products.html'))}
  <div class="fails2">{cs}</div>
</div></section>'''

SPEC_TITLES = {'textile-labels': 'Folded cloth and boxes', 'beauty-labels': 'Oil, cream and water',
               'barcode-labels': 'Scanning at the counter', 'industrial-labels': 'Heat, oil and handling'}
PLAY = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.5v13l10.5-6.5z"/></svg>'
PAUSE = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 5h3.5v14H7zM13.5 5H17v14h-3.5z"/></svg>'

def spec_section(cls='sec'):
    tabs, panels = '', ''
    for k, (t, c, line, slug, im, alt) in enumerate(HERO_CARDS):
        dk = dict(PBY[slug]['docket'])
        on = k == 0
        tabs += (f'<button role="tab" id="sp-t{k}" aria-controls="sp-p{k}" aria-selected="{"true" if on else "false"}" tabindex="{0 if on else -1}">'
                 f'<b>{SPEC_TITLES[slug]}</b><span>{line}</span><i aria-hidden="true"></i></button>')
        rows = ''.join(f'<div><dt>{key}</dt><dd>{dk[key]}</dd></div>' for key in SPEC_KEYS if key in dk)
        panels += (f'<div class="sp" role="tabpanel" id="sp-p{k}" aria-labelledby="sp-t{k}"{"" if on else " hidden"}>'
                   f'<figure>{img(im, alt, sizes="(max-width: 900px) 100vw, 56vw")}</figure>'
                   f'<div class="sheet"><p class="sl">{PBY[slug]["name"]}</p><dl>{rows}</dl><a class="lnk" href="{slug}.html">See {PBY[slug]["nav"].lower()} {I["arrow"]}</a></div></div>')
    return f'''<section class="{cls} spec-sec" aria-labelledby="sp-h"><div class="wrap">
  <div class="spec" data-spec>
    <div class="spcol"><h2 id="sp-h">What will your label go through?</h2><p class="sub">Pick the closest. The face stock, adhesive and finish follow from it, and we put them in writing before we print.</p>
      <div class="stabs" role="tablist" aria-labelledby="sp-h" aria-orientation="vertical" data-own>{tabs}</div></div>
    <div class="spanels">{panels}</div>
  </div>
</div></section>'''

def press_line(cls='sec'):
    """An animated diagram of the label press: unwind, print, foil, die-cut and waste, rewind."""
    P, Y0, H = 64, 174, 28                     # label pitch, top, height on the web
    xs = range(-P, 1200 + P, P)
    def art(x, foil=False, cut=False):
        s = ''
        if cut:
            s += f'<rect x="{x}" y="{Y0}" width="52" height="{H}" rx="4" fill="#fff" stroke="#c9c2b6" stroke-width="1"/>'
        s += (f'<rect x="{x + 6}" y="{Y0 + 6}" width="12" height="16" rx="2" fill="#ff6600"/>'
              f'<rect x="{x + 22}" y="{Y0 + 8}" width="24" height="3" rx="1.5" fill="#16181d"/>'
              f'<rect x="{x + 22}" y="{Y0 + 14}" width="17" height="3" rx="1.5" fill="#16181d" opacity=".55"/>'
              f'<rect x="{x + 22}" y="{Y0 + 20}" width="21" height="2" rx="1" fill="#16181d" opacity=".35"/>')
        if foil:
            s += f'<rect x="{x + 2.5}" y="{Y0 + 2.5}" width="47" height="{H - 5}" rx="3" fill="none" stroke="#c9a24b" stroke-width="1.6"/>'
        return s
    printed = ''.join(art(x) for x in xs)
    foiled = ''.join(art(x, foil=True) for x in xs)
    cut = ''.join(art(x, foil=True, cut=True) for x in xs)
    def roll(cx, cy, r, cls, fill='#fff', rings=3):
        g = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="#16181d" stroke-width="1.5"/>'
        for k in range(1, rings + 1):
            g += f'<circle cx="{cx}" cy="{cy}" r="{r - k * (r - 18) / (rings + 1):.1f}" fill="none" stroke="#d9d4cc" stroke-width="1"/>'
        g += f'<circle cx="{cx}" cy="{cy}" r="16" fill="#f5f5f3" stroke="#16181d" stroke-width="1.5"/>'
        g += f'<path d="M{cx} {cy - 16}v8M{cx} {cy + 16}v-8M{cx - 16} {cy}h8M{cx + 16} {cy}h-8" stroke="#16181d" stroke-width="1.5"/>'
        return f'<g class="rot {cls}">{g}</g>'
    def cyl(cx, cy, r=20, cls='', mark='#16181d'):
        return (f'<g class="rot {cls}"><circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="#16181d" stroke-width="1.5"/>'
                f'<path d="M{cx} {cy - r + 3}v9" stroke="{mark}" stroke-width="2.5" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="3" fill="#16181d"/></g>')
    def housing(x, n):
        return (f'<rect x="{x - 72}" y="58" width="144" height="88" rx="10" fill="#f5f5f3" stroke="#16181d" stroke-width="1.5"/>'
                f'<circle class="led" cx="{x + 56}" cy="72" r="3.5" fill="#16a05a"/>'
                f'<g class="num"><circle cx="{x}" cy="26" r="13" fill="#16181d"/><text x="{x}" y="30.5" text-anchor="middle">{n}</text></g>')
    st1 = (housing(300, 1) + '<rect x="240" y="72" width="40" height="18" rx="3" fill="#ff6600"/>' + cyl(262, 118, 12, 'ccw')
           + cyl(300, 150) + cyl(300, 226, 20, 'ccw'))
    st2 = (housing(540, 2) + '<path d="M500 104 L522 152 M558 152 L580 104" stroke="#c9a24b" stroke-width="3" fill="none"/>'
           + roll(500, 96, 18, 'slow', '#ecd08a', 1).replace('r="16"', 'r="7"') + roll(580, 96, 14, 'slow', '#ecd08a', 0).replace('r="16"', 'r="6"')
           + cyl(540, 150, 20, '', '#c9a24b') + cyl(540, 226, 20, 'ccw'))
    st3 = (housing(780, 3) + '<g class="rot"><circle cx="780" cy="150" r="20" fill="#fff" stroke="#16181d" stroke-width="1.5"/>'
           '<circle cx="780" cy="150" r="15" fill="none" stroke="#16181d" stroke-width="1.2" stroke-dasharray="7 5"/><circle cx="780" cy="150" r="3" fill="#16181d"/></g>'
           + cyl(780, 226, 20, 'ccw'))
    waste = ('<path d="M806 172 C 830 168, 852 120, 884 84" stroke="#16181d" stroke-width="12" fill="none" stroke-linecap="round"/>'
             '<path d="M806 172 C 830 168, 852 120, 884 84" stroke="#fff" stroke-width="9.5" fill="none" stroke-linecap="round"/>'
             + roll(900, 70, 28, 'slow', '#fff', 1))
    st4 = ('<g class="num"><circle cx="1124" cy="26" r="13" fill="#16181d"/><text x="1124" y="30.5" text-anchor="middle">4</text></g>'
           + roll(1124, 188, 54, 'slow', '#fff', 4))
    unwind = roll(72, 188, 62, 'slow rev', '#fff', 4)
    svg = f'''<svg class="plsvg" viewBox="0 0 1200 300" role="img" aria-labelledby="pl-t">
  <title id="pl-t">Diagram of our label press: a roll of face stock unwinds, is printed, foiled, die-cut with the waste lifted away, and rewound as finished labels</title>
  <defs>
    <clipPath id="pc1"><rect x="300" y="160" width="240" height="60"/></clipPath>
    <clipPath id="pc2"><rect x="540" y="160" width="240" height="60"/></clipPath>
    <clipPath id="pc3"><rect x="780" y="160" width="350" height="60"/></clipPath>
  </defs>
  <rect x="70" y="170" width="1060" height="36" fill="#fff" stroke="#16181d" stroke-width="1.5"/>
  <rect x="781" y="171" width="349" height="34" fill="#efe2c4"/>
  <g clip-path="url(#pc1)"><g class="mv">{printed}</g></g>
  <g clip-path="url(#pc2)"><g class="mv">{foiled}</g></g>
  <g clip-path="url(#pc3)"><g class="mv">{cut}</g></g>
  <g class="st" data-s="1">{st1}</g>
  <g class="st" data-s="2">{st2}</g>
  <g class="st" data-s="3">{st3}{waste}</g>
  <g class="st" data-s="4">{st4}</g>
  {unwind}
</svg>'''
    steps = [('Print', 'Your artwork, in one or more colours, on the face stock chosen for your surface.'),
             ('Foil and varnish', 'Hot foil, embossing, varnish or lamination, where the label needs it.'),
             ('Die-cut', 'Cut to the exact size and shape, and the waste around each label lifted away.'),
             ('Rewind', 'Wound to the core size and direction your printer or applicator takes.')]
    cap = ''.join(f'<li data-s="{k + 1}"><span class="n" aria-hidden="true">{k + 1}</span><h3>{t}</h3><p>{d}</p></li>' for k, (t, d) in enumerate(steps))
    return f'''<section class="{cls}" aria-labelledby="pl-h"><div class="wrap">
  {shead('Printed, finished and wound at our own unit', 'This is how a roll of labels comes together at our unit in Mela Anuppanadi, Madurai.', 'pl-h', ('Read the artwork guide', 'resources.html'))}
  <figure class="pl"><div class="plscroll">{svg}</div><p class="plhint" aria-hidden="true">Swipe to follow the roll through the press.</p><ol class="plcap">{cap}</ol></figure>
</div></section>'''

def home():
    hero = f'''<section class="hero hv" aria-labelledby="h1">
  <div class="hmedia" aria-hidden="true"><video class="hvid" muted loop playsinline preload="none" poster="assets/video/press-poster.jpg" data-src="assets/video/press-loop.mp4" width="1280" height="720"></video></div>
  <div class="wrap"><div class="copy"><h1 id="h1">Self-adhesive labels, made for what your product goes through</h1>
    <p class="lead">{NAME} has made labels in Madurai since 1992. We match the face stock and adhesive to the surface, print and finish at our own unit, and supply the barcode printers and ribbons that print them.</p>
    <div class="ctas"><a class="btn p" href="#get-quote">Get my quote {AR}</a>{wacard()}</div>
    <dl class="facts"><div><dt>Since 1992</dt><dd>Family-run, in Madurai</dd></div><div><dt>10 label ranges</dt><dd>Paper, film, foil and hologram</dd></div><div><dt>Printers and ribbons</dt><dd>Matched to your labels</dd></div></dl></div></div>
  <button class="vctl" type="button" aria-label="Pause the background video" hidden><span class="i-pa">{PAUSE}</span><span class="i-pl">{PLAY}</span></button>
</section>'''
    body = (hero + spec_section('sec') + industry_grid('sec paper') + work('sec') + range_rows('sec paper') + press_line('sec')
            + press_section('sec paper') + printer_band() + fails_cards('sec') + faq_block(FAQS[:6], cls='sec paper') + quote_location('sec'))
    page('index.html', 'Label Manufacturer in Madurai | Sri Karpaga Vinayagar Labels',
         'Self-adhesive label manufacturer in Madurai since 1992: barcode and thermal labels, textile and jewellery tags, food, pharma and beauty labels, hologram and security labels. Dealer for barcode printers and ribbons.',
         'index', body, [{"@type": "WebSite", "@id": BASE + "#site", "url": BASE, "name": NAME, "publisher": {"@id": ORG_ID}}, faq_ld(FAQS[:6])])


# ---------- v10: label pages show where each range is used, the build for each use and every option;
# ---------- the ready stock page becomes a list with pictures. Appended after the v9 code.

# Layer art keys (drawn by site10.js):
#   finish: none, varnish, matte, lam, foil, holo, emboss
#   face:   dt, chromo, pp, clear, silver, gold, holo, synthetic, petw, pets, void, colour, textured
#   glue:   perm, strong, remov
#   supply: roll, sheet, a4
# Each use: name, photo, alt, what it goes through, what to tell us, then (key, text) for finish, face, glue, supply.
BENCH = {
 'barcode-labels': [
  ('Courier and dispatch cartons', 'labels/ind-logistics.jpg', 'Shipping cartons with blank labels beside colour label rolls',
   'Printed at the packing table, stuck on corrugated board and handled all the way to the customer.',
   'Your printer model, the label size and how many labels across the roll.',
   ('none', 'None needed for labels used within weeks'), ('dt', 'Direct thermal paper, no ribbon needed'),
   ('perm', 'Permanent, for corrugated board'), ('roll', 'Rolls wound to your printer, 1-up or 2-up')),
  ('Retail price and billing', 'labels/ind-retail.jpg', 'A handheld barcode scanner beside a roll of barcode labels',
   'Scanned at the counter many times a day, and peeled off when a price changes.',
   'Whether the label has to come off cleanly later, and your printer model.',
   ('none', 'Plain, or pre-printed with your logo and colour band'), ('chromo', 'Chromo paper, printed with a wax ribbon'),
   ('remov', 'Removable, so it peels off cleanly'), ('roll', 'Rolls wound to your printer')),
  ('Parts on the shop floor', 'labels/ind-automotive.jpg', 'A brake pad, bolts and washers beside silver and hazard label rolls',
   'Oil, heat and rubbing on the line, and a scan at every stage.',
   'Whether the part is oily, hot or curved when it is labelled.',
   ('none', 'Resin print, which holds up without a varnish'), ('pets', 'White or silver polyester, non-tearable'),
   ('perm', 'Permanent'), ('roll', 'Rolls for your barcode printer, with a resin ribbon')),
  ('Serial numbers and warranty', 'labels/barcode-roll.jpg', 'Roll of white barcode labels with black barcodes',
   'Read months or years later at a service desk, so the number has to stay sharp.',
   'Where the numbering starts, and how many labels in each run.',
   ('none', 'Your logo and fixed text pre-printed'), ('pp', 'Chromo paper or PP, numbered in sequence'),
   ('perm', 'Permanent'), ('roll', 'Rolls in number order')),
 ],
 'textile-labels': [
  ('Dhoti and veshti folds', 'labels/hero-folded.jpg', 'A folded white dhoti with a gold-bordered label on the fold',
   'Stuck on folded cotton, stacked in bundles and handled at every counter.',
   'The width of the fold, and whether the label goes on the cloth or the poly pack.',
   ('foil', 'Hot foil in gold, with embossing if you want it'), ('silver', 'Metallic silver or gold paper'),
   ('perm', 'Permanent, chosen for cloth folds'), ('roll', 'Rolls or sheets')),
  ('Shirt and saree packs', 'labels/ind-textiles.jpg', 'Folded white cotton dhotis beside copper, gold and silver label rolls',
   'On poly packs and shirt boxes that are opened, closed and stacked in the showroom.',
   'Poly pack or carton, and the size of the pack.',
   ('varnish', 'Gloss varnish'), ('chromo', 'Chromo paper or PP, printed with your brand'),
   ('perm', 'Permanent, for poly packs and cartons'), ('roll', 'Rolls or sheets')),
  ('Showroom price and size tags', 'labels/brand-showroom-rolls.jpg', 'Rolls of printed showroom labels',
   'Printed in the showroom with price, size and barcode, then read at billing.',
   'Your barcode printer model and the details on each tag.',
   ('none', 'Your logo pre-printed, the rest printed by you'), ('chromo', 'Chromo paper for a wax or wax-resin ribbon'),
   ('perm', 'Permanent'), ('roll', 'Rolls wound to your printer')),
  ('Brand protection', 'labels/brand-hologram-strip.jpg', 'A strip of hologram brand labels',
   'Copied by others in the market, so the label has to be hard to fake.',
   'How many designs, and whether each label needs a serial number.',
   ('holo', 'Hologram'), ('holo', 'Holographic film'),
   ('perm', 'Permanent'), ('roll', 'Rolls or sheets')),
 ],
 'jewellery-labels': [
  ('Gold and silver counters', 'labels/ind-jewellery.jpg', 'Gold necklace and bangles on a tray beside rolls of jewellery tags',
   'Looped through rings and chains, handled by every customer and scanned at billing.',
   'Your printer model and what goes on each tag: weight, purity and code.',
   ('none', 'Plain colour'), ('synthetic', 'Tear-resistant synthetic film'),
   ('perm', 'Permanent; the tag folds back on itself'), ('roll', 'Rolls wound for your barcode printer')),
  ('Colour-coded counters', 'labels/jewellery-tag-rolls.jpg', 'Pink, yellow and green jewellery tag rolls',
   'A different colour for each counter or metal, so staff sort stock at a glance.',
   'How many colours, and which counter gets which.',
   ('none', 'Plain white, pink, yellow, green, blue and more'), ('synthetic', 'Synthetic film in your colour'),
   ('perm', 'Permanent'), ('roll', 'Rolls wound for your barcode printer')),
  ('Stock checks', 'labels/jewellery-green-roll.jpg', 'A roll of green-bordered jewellery tags',
   'Counted, scanned and tagged again at every stock check.',
   'Whether you print the barcode in the shop, or we print it.',
   ('none', 'Resin print that does not rub off'), ('synthetic', 'Synthetic film for a resin ribbon'),
   ('perm', 'Permanent'), ('roll', 'Rolls wound for your barcode printer')),
  ('Boxes and pouches', 'labels/round-gold-seals.jpg', 'A roll of round gold foil seals',
   'Seals a jewellery box or pouch at the counter and carries the shop name home.',
   'The box or pouch size, and the seal shape you want.',
   ('foil', 'Gold or silver foil, with embossing'), ('chromo', 'Coated paper'),
   ('perm', 'Permanent'), ('roll', 'Rolls')),
 ],
 'pharma-labels': [
  ('Bottles and jars', 'labels/pharma-roll.jpg', 'A roll of white pharma labels with blue bands',
   'Filled, capped and handled, with the batch and expiry added after printing.',
   'The bottle diameter, and how you print the batch and expiry.',
   ('varnish', 'Gloss or matte varnish'), ('pp', 'White PP or coated paper'),
   ('perm', 'Permanent'), ('roll', 'Rolls with blank panels for batch and expiry')),
  ('Cartons and boxes', 'labels/ind-pharma.jpg', 'Plain medicine cartons and a blister strip beside a roll of pharma labels',
   'Stacked, shipped and checked against the batch printed on the carton.',
   'The carton size and the details you print yourself.',
   ('matte', 'Matte varnish, so your coding takes'), ('chromo', 'Coated paper'),
   ('perm', 'Permanent'), ('roll', 'Rolls')),
  ('Tamper-evident seals', 'labels/hologram-roll.jpg', 'A roll of white labels with a hologram stripe',
   'Across a cap or carton flap, so anyone can see if the pack was opened.',
   'What the seal goes across: a cap, a flap or a box.',
   ('holo', 'Hologram, with serial numbers if you need them'), ('void', 'Void film that shows a pattern when lifted'),
   ('strong', 'Permanent, high-tack'), ('roll', 'Rolls')),
 ],
 'beauty-labels': [
  ('Cream jars and lids', 'labels/hero-oily.jpg', 'A white cream jar with a round label on the lid',
   'Opened with creamy fingers, kept in a steamy bathroom and wiped down.',
   'The jar diameter, and whether the label goes on the lid or the side.',
   ('lam', 'Gloss or matte lamination'), ('pp', 'White or silver PP'),
   ('perm', 'Permanent, for damp and oily surfaces'), ('roll', 'Rolls for hand or machine application')),
  ('Oil and shampoo bottles', 'labels/ind-beauty.jpg', 'Cream jars and a bar of soap beside pearl and silver label rolls',
   'Squeezed with wet, oily hands, with oil running down the side.',
   'The bottle material, and whether the bottle is squeezed.',
   ('lam', 'Lamination against water and oil'), ('clear', 'White or clear PP'),
   ('perm', 'Permanent, for damp and oily surfaces'), ('roll', 'Rolls for hand or machine application')),
  ('Front labels on the shelf', 'labels/beauty-rolls.jpg', 'Pearl-white and brushed-silver label rolls',
   'The label that sets the look of the range on a shelf.',
   'The bottle shape, and the colour of the bottle.',
   ('matte', 'Matte lamination'), ('silver', 'Silver PP or polyester'),
   ('perm', 'Permanent'), ('roll', 'Rolls')),
  ('Gift packs', 'labels/embossed-foil-sheets.jpg', 'Embossed gold and silver foil stickers on sheets',
   'Seen up close as a gift, so the finish has to look rich.',
   'Your artwork, and which parts should be foil or raised.',
   ('emboss', 'Hot foil and embossing'), ('textured', 'Textured paper or silver PP'),
   ('perm', 'Permanent'), ('sheet', 'Rolls or sheets')),
 ],
 'food-labels': [
  ('Sweet box seals', 'labels/ind-food.jpg', 'A sweet box and laddus beside a roll of round gold seals',
   'Seals a sweet box that is opened at home, often with oily fingers.',
   'The box size, and whether you want a foil seal.',
   ('foil', 'Hot foil in gold'), ('gold', 'Metallic or chromo paper'),
   ('perm', 'Permanent'), ('roll', 'Rolls or sheets')),
  ('Bakery and cake boxes', 'labels/round-gold-seals.jpg', 'A roll of round gold foil seals',
   'Stuck on card boxes at the counter, sometimes kept in a cold display.',
   'Whether the boxes go into a chiller.',
   ('varnish', 'Gloss or matte'), ('chromo', 'Chromo paper, or PP for chilled boxes'),
   ('perm', 'Permanent; tell us if the box is chilled'), ('roll', 'Rolls')),
  ('Price, MRP and dates', 'labels/size-sticker-sheets.jpg', 'Sheets of printed price stickers',
   'Price, dates and batch added at your end, and read by every shopper.',
   'Which details you print yourself, and with what printer or stamp.',
   ('none', 'Plain, with blank panels'), ('chromo', 'Chromo paper'),
   ('perm', 'Permanent'), ('sheet', 'Rolls or sheets with blank panels for dates and MRP')),
 ],
 'industrial-labels': [
  ('Engine and brake parts', 'labels/hero-handled.jpg', 'A grey metal part with a silver label',
   'Oil, heat and rubbing on the line, and a scan at each stage.',
   'Whether the part is oily, hot or curved when it is labelled.',
   ('none', 'Resin print for oil and rub resistance'), ('pets', 'White or silver polyester'),
   ('strong', 'High-tack permanent'), ('roll', 'Rolls for your barcode printer')),
  ('Screw and bulk packing', 'labels/ind-automotive.jpg', 'A brake pad, bolts and washers beside silver and hazard label rolls',
   'On bags and cartons of fasteners that are thrown, stacked and counted.',
   'Bag or carton, and the details on each label.',
   ('none', 'Plain or pre-printed'), ('chromo', 'PP, or chromo paper for packing'),
   ('strong', 'High-tack permanent'), ('sheet', 'Rolls or sheets')),
  ('Hazard and warning', 'labels/industrial-silver-hazard.jpg', 'Silver polyester and yellow hazard label rolls',
   'Has to stay readable on a machine for years.',
   'Indoor or outdoor, and how far away it has to be read.',
   ('none', 'Resin print'), ('petw', 'Polyester or PP, printed in yellow and black'),
   ('strong', 'High-tack permanent'), ('sheet', 'Rolls or sheets')),
  ('Serial and asset labels', 'labels/barcode-roll.jpg', 'Roll of white barcode labels with black barcodes',
   'Read years later at a service, so the number must not wear off.',
   'Where the numbering starts, and how many in each run.',
   ('none', 'Resin print'), ('pets', 'Silver polyester, numbered in sequence'),
   ('strong', 'High-tack permanent'), ('roll', 'Rolls')),
 ],
 'security-labels': [
  ('Brand holograms', 'labels/brand-hologram-strip.jpg', 'A strip of hologram brand labels',
   'Copied in the market, so the label has to be hard to fake and easy to check.',
   'How many designs, and whether each label needs a serial number.',
   ('holo', 'Hologram, with hot foil if you want it'), ('holo', 'Holographic film'),
   ('strong', 'Permanent, high-tack'), ('roll', 'Rolls or sheets')),
  ('Void seals', 'labels/hologram-roll.jpg', 'A roll of white labels with a hologram stripe',
   'Lifted by someone who should not, so it has to show it.',
   'What it seals: a carton flap, a cap or a screw.',
   ('none', 'Your printed message'), ('void', 'Void film that leaves a pattern when lifted'),
   ('strong', 'Permanent, high-tack'), ('roll', 'Rolls')),
  ('Shaped hologram stickers', 'labels/brand-shaped-stickers.jpg', 'Round and shaped hologram stickers on a sheet',
   'On packs where the seal is part of the brand look.',
   'Your shape, and its size on the pack.',
   ('holo', 'Hologram'), ('holo', 'Holographic film, cut to your shape'),
   ('strong', 'Permanent, high-tack'), ('sheet', 'Rolls or sheets')),
  ('Jar and cap seals', 'labels/hero-oily.jpg', 'A white jar with a round hologram seal on the lid',
   'Across a lid, so the pack cannot be opened without breaking the seal.',
   'The lid diameter, and how far the seal runs down the side.',
   ('holo', 'Hologram'), ('void', 'Holographic or void film'),
   ('strong', 'Permanent, high-tack'), ('roll', 'Rolls')),
 ],
 'foil-embossed-labels': [
  ('Sweet and gift boxes', 'labels/round-gold-seals.jpg', 'A roll of round gold foil seals',
   'A round seal that the customer sees first when the box is handed over.',
   'The box size and the foil colour.',
   ('foil', 'Hot foil in gold or silver'), ('chromo', 'Chromo or metallic paper'),
   ('perm', 'Permanent'), ('roll', 'Rolls or sheets')),
  ('Embossed logo stickers', 'labels/embossed-foil-sheets.jpg', 'Embossed gold and silver foil stickers on sheets',
   'A raised logo that people touch, on boxes, bags and packs.',
   'Your logo artwork, and which parts should be raised.',
   ('emboss', 'Embossing with hot foil'), ('gold', 'Metallic paper'),
   ('perm', 'Permanent'), ('sheet', 'Sheets or rolls')),
  ('Saree and textile packs', 'labels/brand-metallic-rolls.jpg', 'Copper, gold and white metallic label rolls',
   'Metallic labels on saree packs and dhoti folds that have to look premium.',
   'Gold, silver or copper, and the pack it goes on.',
   ('foil', 'Hot foil'), ('gold', 'Metallic paper or film'),
   ('perm', 'Permanent'), ('roll', 'Rolls')),
  ('Foil border labels', 'labels/foil-border-rolls.jpg', 'Gold and blue foil border label rolls',
   'A plain label with a foil frame, written on or printed later.',
   'The border colour, and whether you write or print inside.',
   ('foil', 'Foil border'), ('chromo', 'Chromo paper'),
   ('perm', 'Permanent'), ('roll', 'Rolls')),
 ],
 'plain-printed-labels': [
  ('Colour coding stock', 'labels/plain-colour-rolls.jpg', 'Plain colour label rolls',
   'One colour per batch, shelf or day, so staff can sort at a glance.',
   'How many colours, and the size.',
   ('none', 'Plain colour'), ('colour', 'Chromo paper in solid colours'),
   ('perm', 'Permanent or removable'), ('roll', 'Rolls')),
  ('Price and MRP stickers', 'labels/size-sticker-sheets.jpg', 'Sheets of printed price stickers',
   'Stuck by hand in the shop and read by every customer.',
   'Whether you write, stamp or print the price.',
   ('none', 'Plain, or printed in one colour'), ('chromo', 'Chromo paper, white or colour'),
   ('remov', 'Removable, so it peels off cleanly'), ('sheet', 'Rolls or sheets')),
  ('Logo stickers', 'labels/brand-logo-stickers.jpg', 'Sheets of printed logo stickers',
   'Your logo on bags, boxes and parcels.',
   'Your logo artwork and how many colours it has.',
   ('none', 'Printed in one or more colours'), ('chromo', 'Chromo paper'),
   ('perm', 'Permanent'), ('sheet', 'Rolls or sheets')),
  ('Address and courier labels', 'labels/ind-logistics.jpg', 'Shipping cartons with blank labels beside colour label rolls',
   'Addresses printed in the office and stuck on parcels.',
   'Office laser or inkjet printer, or a label printer.',
   ('none', 'Plain white'), ('chromo', 'Chromo or maplitho paper'),
   ('perm', 'Permanent'), ('a4', 'A4 sheets for laser and inkjet printers')),
 ],
}

# Options per range, all taken from the range's own docket and spec: (row label, field, [(key, name, hint)])
OPT_STOCK = {
 'dt': ('Direct thermal', 'No ribbon'), 'chromo': ('Chromo paper', 'Dry, indoor'), 'maplitho': ('Maplitho', 'Write or stamp'),
 'pp': ('White PP', 'Water and oil'), 'clear': ('Clear PP', 'No-label look'), 'silver': ('Silver film', 'Metallic'),
 'gold': ('Metallic gold', 'Premium'), 'holo': ('Holographic', 'Hard to copy'), 'void': ('Void film', 'Shows tampering'),
 'synthetic': ('Synthetic', 'Tear-resistant'), 'petw': ('White polyester', 'Non-tearable'), 'pets': ('Silver polyester', 'Non-tearable'),
 'colour': ('Colour paper', 'Solid colours'), 'textured': ('Textured paper', 'Feels premium'),
}
OPT_FINISH = {
 'none': ('Plain', 'No finish'), 'preprint': ('Pre-printed', 'Logo and colour band'), 'varnish': ('Gloss', 'Varnish'),
 'matte': ('Matte', 'Varnish or lamination'), 'lam': ('Lamination', 'Water and oil'), 'foil': ('Hot foil', 'Gold or silver'),
 'emboss': ('Embossed', 'Raised to the touch'), 'holo': ('Hologram', 'Shifts with light'), 'serial': ('Serial numbers', 'In sequence'),
 'colour1': ('One colour', 'Printed'), 'multi': ('Multi-colour', 'Printed'),
}
OPT_SHAPE = {
 'rect': ('Rectangle', ''), 'rounded': ('Rounded corners', ''), 'oval': ('Oval', ''), 'round': ('Round', ''),
 'dumbbell': ('Dumbbell tag', 'Folds back'), 'strip': ('Strip', ''), 'custom': ('Your own shape', 'Die-cut'),
}
OPT_GLUE = {'perm': ('Permanent', ''), 'remov': ('Removable', 'Peels clean'), 'strong': ('High-tack', 'Grips hard')}
OPT_SUPPLY = {'roll': ('Rolls', ''), 'sheet': ('Sheets', ''), 'a4': ('A4 sheets', 'Laser and inkjet')}
OPTS = {
 'barcode-labels': dict(stock=['dt', 'chromo', 'pp', 'petw', 'pets'], finish=['none', 'preprint', 'serial'], shape=['rect', 'rounded'], glue=['perm', 'remov'], supply=['roll']),
 'textile-labels': dict(stock=['chromo', 'silver', 'gold', 'holo', 'pp'], finish=['foil', 'emboss', 'holo', 'varnish'], shape=['rect', 'oval', 'round', 'custom'], glue=['perm'], supply=['roll', 'sheet']),
 'jewellery-labels': dict(stock=['synthetic', 'chromo'], finish=['none', 'foil', 'emboss'], shape=['dumbbell', 'rect'], glue=['perm'], supply=['roll']),
 'pharma-labels': dict(stock=['chromo', 'pp', 'clear', 'petw'], finish=['varnish', 'matte', 'lam', 'serial'], shape=['rect', 'custom'], glue=['perm'], supply=['roll']),
 'beauty-labels': dict(stock=['pp', 'clear', 'silver', 'petw', 'textured'], finish=['lam', 'matte', 'foil', 'emboss'], shape=['rounded', 'oval', 'custom'], glue=['perm'], supply=['roll']),
 'food-labels': dict(stock=['chromo', 'pp', 'clear', 'gold'], finish=['varnish', 'matte', 'foil'], shape=['round', 'rect', 'custom'], glue=['perm'], supply=['roll', 'sheet']),
 'industrial-labels': dict(stock=['petw', 'pets', 'pp', 'chromo', 'void'], finish=['none', 'serial'], shape=['rect', 'custom'], glue=['strong'], supply=['roll', 'sheet']),
 'security-labels': dict(stock=['holo', 'void', 'silver'], finish=['holo', 'foil', 'serial'], shape=['rect', 'round', 'strip', 'custom'], glue=['strong'], supply=['roll', 'sheet']),
 'foil-embossed-labels': dict(stock=['chromo', 'gold', 'silver', 'clear'], finish=['foil', 'emboss', 'varnish', 'matte'], shape=['custom', 'round', 'oval', 'rect'], glue=['perm'], supply=['roll', 'sheet']),
 'plain-printed-labels': dict(stock=['chromo', 'colour', 'maplitho', 'pp', 'synthetic'], finish=['none', 'colour1', 'multi'], shape=['rect', 'round', 'oval'], glue=['perm', 'remov'], supply=['roll', 'a4']),
}
OPT_ROWS = [('stock', 'Face stock', OPT_STOCK), ('finish', 'Finish', OPT_FINISH), ('shape', 'Shape', OPT_SHAPE), ('glue', 'Adhesive', OPT_GLUE), ('supply', 'Supplied as', OPT_SUPPLY)]

LAYER_NAMES = ('Finish', 'Face stock and print', 'Adhesive', 'Supplied as')

def _short(p):
    return p['nav'].lower()

def bench_section(p, cls='sec'):
    uses = BENCH.get(p['slug'])
    if not uses:
        return ''
    tabs, panels = '', ''
    for i, (name, src, alt, goes, ask, fin, face, glue, sup) in enumerate(uses):
        sel = i == 0
        small = 'assets/' + src[:-4] + '-800.jpg'
        tabs += (f'<button type="button" role="tab" id="bn-t{i}" aria-controls="bn-p{i}" aria-selected="{"true" if sel else "false"}" tabindex="{0 if sel else -1}">'
                 f'<span class="th"><img src="{small}" alt="" width="56" height="56" loading="lazy" decoding="async"></span><span class="tn">{name}</span></button>')
        layers = ''.join(f'<li style="--i:{k}"><span class="lay" data-l="{("finish", "face", "glue", "supply")[k]}" data-k="{kv[0]}" aria-hidden="true"></span><div><b>{LAYER_NAMES[k]}</b><span>{kv[1]}</span></div></li>'
                         for k, kv in enumerate((fin, face, glue, sup)))
        build = f'{name}: finish {fin[1].lower()}; face stock {face[1].lower()}; adhesive {glue[1].lower()}; supplied as {sup[1].lower()}.'
        wa = wa_link(f'Hello, I would like a quote for {p["name"].lower()} for {name.lower()}. Build: {build} My label size and quantity: ')
        panels += f'''<div class="bnp{' in' if sel else ''}" role="tabpanel" id="bn-p{i}" aria-labelledby="bn-t{i}"{'' if sel else ' hidden'}>
    <div class="bnl"><figure>{img(src, alt, sizes="(max-width: 760px) 100vw, 30vw")}</figure>
      <h3>{name}</h3><p><b>What it goes through.</b> {goes}</p><p class="ask"><b>Tell us before we quote.</b> {ask}</p></div>
    <div class="bnr"><p class="bnh">The label we would start with</p><ol class="stk">{layers}</ol>
      <div class="bnact"><a class="btn p" href="contact.html?product={p['slug']}#quote" data-product="{p['slug']}" data-build="{E(build)}">Quote this build {AR}</a><a class="walink" href="{wa}" target="_blank" rel="noopener">{I['wa']}Send this build on WhatsApp</a></div></div>
  </div>'''
    return f'''<section class="{cls} bench" aria-labelledby="bn-h"><div class="wrap">
  {shead(f'Where {_short(p)} are used', 'Pick the closest. Each one shows what the label goes through and the build we would start with.', 'bn-h')}
  <div class="bn" data-bench><div class="bntabs" role="tablist" aria-label="Where it is used" data-own>{tabs}</div><div class="bnpanels">{panels}</div></div>
  <p class="bnnote">A starting point, not a final specification. We confirm the stock and adhesive for your product in writing before anything is printed.</p>
</div></section>'''

def options_section(p, cls='sec paper'):
    o = OPTS.get(p['slug'])
    if not o:
        return ''
    rows = ''
    for field, label, table in OPT_ROWS:
        keys = o[field]
        chips = ''
        for j, k in enumerate(keys):
            nm, hint = table[k]
            chips += (f'<label class="opt"><input type="radio" name="{field}" value="{k}" data-name="{E(nm)}"{" checked" if j == 0 else ""}>'
                      f'<span class="osw" data-f="{field}" data-k="{k}" aria-hidden="true"></span><span class="on"><b>{nm}</b>{f"<small>{hint}</small>" if hint else ""}</span></label>')
        one = ' one' if len(keys) == 1 else ''
        rows += f'<fieldset class="orow{one}"><legend>{label}</legend><div class="ochips">{chips}</div></fieldset>'
    return f'''<section class="{cls} build" aria-labelledby="bd-h"><div class="wrap">
  {shead('Options for this range', 'Every face stock, finish, shape, adhesive and format we offer for these labels. Pick one in each row to see it, then send us the build.', 'bd-h')}
  <div class="bld" data-build-range="{p['slug']}" data-range-name="{E(p['name'])}">
    <form class="bopts" onsubmit="return false">{rows}</form>
    <aside class="bprev"><div class="pv" aria-hidden="true"></div><p class="psum" aria-live="polite"></p>
      <div class="pact"><a class="btn p" href="contact.html?product={p['slug']}#quote" data-product="{p['slug']}" data-build="">Quote this build {AR}</a><a class="walink" href="{wa_link()}" target="_blank" rel="noopener">{I['wa']}Send on WhatsApp</a></div>
      <p class="pnote">The picture shows the look, not your artwork. Size is up to you: tell us the width and height.</p></aside>
  </div>
</div></section>'''

def product_page(p):
    trail = [('Home', 'index.html'), ('Labels', 'products.html'), (p['name'], p['slug'] + '.html')]
    body = phero(trail, p['h1'], p['lead'], p['img'], p['alt'], product=p['slug'], extra=docket(p))
    if p['slug'] in STOCK_RANGES:
        body += stock_strip(STOCK_RANGES[p['slug']])
    body += bench_section(p, 'sec')
    body += options_section(p, 'sec paper')
    kinds = ''.join(f'<li><h3>{t}</h3><p>{d}</p><a class="lnk" href="contact.html?product={p["slug"]}#quote" data-product="{p["slug"]}" data-build="{E(t)}">Quote this label {I["arrow"]}</a></li>' for t, d in p['types'])
    uses = ''.join(f'<li>{u}</li>' for u in p['uses'])
    body += f'''<section class="sec" aria-labelledby="ty-h"><div class="wrap">
  {shead(f'{p["name"]} we print', 'Common jobs in this range. Choose one and the quote form opens with it filled in.', 'ty-h')}
  <ul class="kinds">{kinds}</ul>
  <h3 class="sub">Who orders them</h3><ul class="chips">{uses}</ul>
</div></section>
<section class="sec paper" aria-labelledby="sk-h"><div class="wrap">
  {shead('Which face stock for this range', 'The face stock decides what the label can survive, and which ribbon prints it best. If paper is enough for your product, we will say so.', 'sk-h', ('All materials', 'products.html#materials'))}
  {stock_table(p['stocks'])}
</div></section>'''
    fr = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in p['fail'])
    body += f'''<section class="sec dark" aria-labelledby="fl-h"><div class="wrap">
  {shead('What goes wrong, and what we change', 'Each one is settled before printing, not after the complaint.', 'fl-h')}
  <div class="tscroll"><table class="ftab"><thead><tr><th scope="col">On the product</th><th scope="col">Why it happens</th><th scope="col">What we change</th></tr></thead><tbody>{fr}</tbody></table></div>
  <div class="fcta"><p>Send a photo of the label that failed and the product it was on. We will tell you what to change.</p>{wacard('Send the photo', 'Hello, I would like to send a photo of a label that failed.')}</div>
</div></section>'''
    gal = [(p['img'], p['alt'])] + [g for g in p['gallery'] if g[0] != p['img']]
    seen = set(); gal = [g for g in gal if not (g[0] in seen or seen.add(g[0]))][:6]
    if len(gal) < 4:
        gal += [x for x in PRESS if x[0] not in seen][:4 - len(gal)]
    dk = dict(p['docket'])
    rows = [('Supplied as', dk.get('Supplied as', 'Rolls or sheets, to your size')), ('Prints with', dk.get('Prints with', 'Your printer, or pre-printed by us')),
            ('Proof first', 'Nothing goes to print until you approve the artwork, size, colour and finish.'), ('Repeat orders', 'We keep your specifications on file so the next order matches the last.')]
    body += press_section('sec', gal, f'{p["name"]}, as they leave our unit', rows, ('See every range', 'products.html'))
    body += faq_block(p['faqs'], f'Before you order {p["nav"].lower()}', cls='sec paper')
    rel = [(f'{s}.html', PBY[s]['name'], PBY[s]['card']) for s in p['related']]
    rel += [('resources.html', 'Artwork guide', 'Files, bleed, barcodes and roll direction'), ('products.html#materials', 'Choosing a face stock', 'Paper, PP, polyester, foil and hologram'), ('printers-ribbons.html', 'Printers and ribbons', 'Matched to the labels you buy')]
    body += shelf(rel[:6], 'sec')
    page(p['slug'] + '.html', f"{p['title']} | Sri Karpaga Labels", p['desc'], p['slug'], body,
         [crumbs_ld(trail), {"@type": "Service", "name": p['name'], "serviceType": "Label printing", "description": p['desc'], "provider": {"@id": ORG_ID}, "areaServed": "IN", "url": BASE + p['slug'] + '.html', "image": BASE + 'assets/' + p['img']}, faq_ld(p['faqs'])])

# ---- ready stock as a list with pictures ----
# group -> (picture key, source image, crop box as fractions (l, t, r, b), alt, one line)
STOCK_GROUP_INFO = [
 ('Paper labels', 'paper', 'labels/ribbon-and-labels-800.jpg', (0.50, 0.12, 0.98, 0.88), 'A roll of plain white paper labels', 'Plain white paper labels on rolls, for barcode printers and hand use.'),
 ('Thermal labels', 'thermal', 'labels/barcode-roll-800.jpg', (0.05, 0.05, 0.95, 0.95), 'A roll of thermal barcode labels', 'Direct thermal labels for printers that need no ribbon.'),
 ('Colour stickers', 'colour', 'labels/plain-colour-rolls-800.jpg', (0.10, 0.08, 0.90, 0.92), 'Pink, orange and blue colour label rolls', 'Plain colour labels for colour coding and price marking.'),
 ('Polyester labels', 'polyester', 'labels/foil-border-rolls-800.jpg', (0.05, 0.06, 0.95, 0.94), 'Rolls of white labels with coloured borders', 'Non-tearable polyester labels, plain or with a border.'),
 ('Jewellery tags', 'jewellery', 'labels/jewellery-tag-rolls-800.jpg', (0.05, 0.06, 0.95, 0.94), 'Pink, yellow and green jewellery tag rolls', 'Fold-over jewellery tags for barcode printers, plain or with a colour or foil border.'),
 ('Tags', 'tags', None, None, '', 'Plain synthetic tags, with or without a hole for a string.'),
 ('Ribbons and rolls', 'ribbons', 'labels/ribbon-and-labels-800.jpg', (0.02, 0.06, 0.98, 0.94), 'A black barcode ribbon beside a roll of labels', 'Barcode ribbons in wax, wax-resin and resin, and thermal paper rolls.'),
]

def stock_pictures():
    d = os.path.join(A, 'stock'); os.makedirs(d, exist_ok=True)
    for g, key, src, box, alt, line in STOCK_GROUP_INFO:
        if not src:
            continue
        im = Image.open(os.path.join(A, src)).convert('RGB')
        w, h = im.size
        l, t, r, b = int(box[0] * w), int(box[1] * h), int(box[2] * w), int(box[3] * h)
        c = im.crop((l, t, r, b))
        cw, ch = c.size
        tw = min(cw, int(ch * 4 / 3)); th = int(tw * 3 / 4)
        c = c.crop(((cw - tw) // 2, (ch - th) // 2, (cw - tw) // 2 + tw, (ch - th) // 2 + th)).resize((360, 270), Image.LANCZOS)
        c.save(os.path.join(d, key + '.jpg'), quality=82, optimize=True, progressive=True)

def stock_page():
    trail = [('Home', 'index.html'), ('Labels', 'products.html'), ('Ready stock sizes', 'ready-stock.html')]
    snap = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stock', 'snapshot.json'), encoding='utf-8'))
    snap = [{k: r[k] for k in ('size', 'type', 'group')} for r in snap if r.get('show')]
    groups = [{'name': g, 'key': key, 'img': f'assets/stock/{key}.jpg' if src else '', 'alt': alt, 'line': line} for g, key, src, box, alt, line in STOCK_GROUP_INFO]
    chips = '<button type="button" class="gchip" aria-pressed="true" data-g="">All</button>' + ''.join(f'<button type="button" class="gchip" aria-pressed="false" data-g="{g}">{g}</button>' for g in STOCK_GROUPS)
    body = phero(trail, 'Ready stock sizes', 'Plain labels, tags and ribbons we keep in stock at our Madurai unit. Our staff update this list every day. Find your size, then call or WhatsApp to confirm and collect.', ctas=False)
    body += f'''<section class="sec stock-sec" aria-labelledby="sk-list"><div class="wrap">
  <h2 id="sk-list" class="sr">Stock list</h2>
  <div class="sbar">
    <p class="live" data-state="loading"><i aria-hidden="true"></i><span>Loading today's stock</span></p>
    <p class="scount" aria-live="polite"></p>
  </div>
  <div class="sctl">
    <label class="ssearch"><span class="sr">Search sizes</span>{I['search']}<input type="search" id="sq" placeholder="Try 50 x 25, jewellery or ribbon" autocomplete="off" inputmode="search"></label>
    <label class="stog"><input type="checkbox" id="sin"><span class="tg"><i></i></span>Hide out of stock</label>
  </div>
  <div class="gchips" role="group" aria-label="Filter by group">{chips}</div>
  <div class="slist" id="slist" data-src="{STOCK_CSV}"><noscript><p>Turn on JavaScript to see the stock list, or call {PHONE1}.</p></noscript></div>
  <div class="sempty" hidden><h3>We don't keep that size in stock</h3><p>We print any size to order. Send the size and quantity and we will give you a date.</p>{wacard('Ask about a size', 'Hello, I need labels in this size:')}</div>
  <p class="snote">Stock moves through the day, so please confirm on a call or WhatsApp before you come to collect. Any size not listed here is made to order. Group photos show the kind of label; the small drawing on each row shows its shape and colour.</p>
  <script type="application/json" id="stock-snap">{json.dumps(snap, ensure_ascii=False)}</script>
  <script type="application/json" id="stock-groups">{json.dumps(groups, ensure_ascii=False)}</script>
</div></section>'''
    body += f'''<section class="sec paper" aria-labelledby="mo-h"><div class="wrap split">
  <div class="copy"><h2 id="mo-h">Not on the list? We print it to order</h2>
    <p style="margin-top:22px">Ready stock covers the sizes customers ask for most. Any other size, shape, stock or print is made to order at our unit, with a proof before printing.</p>
    <div class="ctas"><a class="btn p" href="contact.html#quote">Get a quote for my size {AR}</a>{wacard()}</div></div>
  <figure class="photo"><i class="ol" data-speed="0.06" aria-hidden="true"></i>{img('labels/plain-colour-rolls.jpg', 'Plain and colour label rolls')}</figure>
</div></section>'''
    page('ready-stock.html', 'Ready Stock Label Sizes in Madurai | Sri Karpaga Vinayagar Labels',
         'Plain, thermal, polyester and jewellery labels, tags and barcode ribbons we keep in ready stock in Madurai, updated every day by our staff.',
         'stock', body, [crumbs_ld(trail)])

if __name__ == '__main__':
    import shutil
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(A, 'site.css'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(open(os.path.join(here, n), encoding='utf-8').read() for n in ('site7.css', 'site8.css', 'site9.css', 'site10.css')))
    with open(os.path.join(A, 'site.js'), 'w', encoding='utf-8') as f:
        js7 = open(os.path.join(here, 'site7.js'), encoding='utf-8').read().replace("$$('[role=\"tablist\"]')", "$$('[role=\"tablist\"]:not([data-own])')")
        assert ':not([data-own])' in js7
        f.write('\n'.join([js7] + [open(os.path.join(here, n), encoding='utf-8').read() for n in ('site8b.js', 'site9.js', 'site10.js')]))
    fd = os.path.join(A, 'fonts')
    for n in ('archivo-var.woff2', 'OFL.txt', 'comic-neue-400.woff2', 'comic-neue-700.woff2', 'OFL-comic-neue.txt'):
        shutil.copy(os.path.join(here, 'fonts', n), os.path.join(fd, n))
    vd = os.path.join(A, 'video'); os.makedirs(vd, exist_ok=True)
    for n in ('press-loop.mp4', 'press-poster.jpg'):
        shutil.copy(os.path.join(here, 'video', n), os.path.join(vd, n))
    home(); industries_page(); about(); why_page(); products_page()
    for p in PRODUCTS:
        product_page(p)
    printers_page(); stock_page(); resources_page(); contact_page(); notfound(); seo_files(); menu_thumbs()
    stock_pictures()
    # stamp the CSS and JS links with a content hash so browsers fetch the new files after each deploy
    import hashlib
    root = os.path.dirname(A)
    tag = {n: hashlib.md5(open(os.path.join(A, n), 'rb').read()).hexdigest()[:8] for n in ('site.css', 'site.js')}
    for fn in os.listdir(root):
        if fn.endswith('.html'):
            p = os.path.join(root, fn)
            s = open(p, encoding='utf-8').read()
            s = s.replace('href="assets/site.css"', 'href="assets/site.css?v=%s"' % tag['site.css']).replace('src="assets/site.js"', 'src="assets/site.js?v=%s"' % tag['site.js'])
            open(p, 'w', encoding='utf-8').write(s)
