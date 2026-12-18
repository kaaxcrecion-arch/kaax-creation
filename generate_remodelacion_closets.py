#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Génère /remodelacion-de-closets/ (+ 6 langues) à partir des pages « closets-y-vestidores » déjà en ligne,
pour garder exactement le même menu, pied de page et styles. N'écrase aucune autre page.
Usage : python3 generate_remodelacion.py
"""
import json, re, sys
sys.path.insert(0, '/home/claude/kaax-creation')
from remodelacion_closets_content import C, SLUG

BASE = '/home/claude/kaax-creation'
DOMAIN = 'https://kaaxcreacion.com'
LANGS = ['es', 'fr', 'en', 'it', 'de', 'ru', 'pt']
LOCALE = {'es': 'es_MX', 'fr': 'fr_FR', 'en': 'en_US', 'it': 'it_IT', 'de': 'de_DE', 'ru': 'ru_RU', 'pt': 'pt_BR'}


def url(lang):
    return f"{DOMAIN}/{SLUG}/" if lang == 'es' else f"{DOMAIN}/{SLUG}/{lang}/"


def hreflangs():
    out = ''.join(f'<link rel="alternate" hreflang="{l}" href="{url(l)}">\n' for l in LANGS)
    out += f'<link rel="alternate" hreflang="x-default" href="{url("es")}">\n'
    return out


def esc(s):
    return s.replace('&', '&amp;').replace('"', '&quot;') if '&amp;' not in s else s.replace('"', '&quot;')


def plain(s):
    return re.sub(r'<[^>]+>', ' ', s).replace('&amp;', '&').replace('  ', ' ').strip()


def schema(lang, c):
    svc = {
        "@context": "https://schema.org", "@type": "Service",
        "@id": url(lang) + "#service", "name": c['schema_name'], "description": c['schema_desc'],
        "provider": {
            "@type": "HomeAndConstructionBusiness", "@id": DOMAIN + "/#business", "name": "Ka'ax Creación",
            "url": DOMAIN, "telephone": "+529841361214",
            "address": {"@type": "PostalAddress", "addressLocality": "Playa del Carmen",
                        "addressRegion": "Quintana Roo", "addressCountry": "MX"}},
        "areaServed": {"@type": "GeoCircle", "geoMidpoint": {"@type": "GeoCoordinates", "latitude": 20.6296, "longitude": -87.0739}, "geoRadius": "250000"},
        "serviceType": c['service_type'], "url": url(lang)}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c['faq']]}
    return ('<script type="application/ld+json">' + json.dumps(svc, ensure_ascii=False, indent=2) + '</script>\n'
            '<script type="application/ld+json">' + json.dumps(faq, ensure_ascii=False, indent=2) + '</script>\n')


def build_content(lang, c, tpl):
    # boutons réutilisés tels quels depuis la page « cocinas » de la même langue (WhatsApp + formulaire)
    cta = tpl[tpl.find('<div class="cta-section">'):tpl.find('<footer')]
    wa = re.search(r'<a href="[^"]*"[^>]*class="btn-wa"[^>]*>[^<]*</a>', cta)
    sec = re.search(r'<a href="[^"]*" class="btn-secondary">[^<]*</a>', cta)
    wa_html = wa.group(0) if wa else ''
    sec_html = sec.group(0) if sec else ''
    ticker = re.search(r'<div class="ticker-wrap".*?</div>\s*</div>', tpl, re.S)
    ticker_html = ticker.group(0) if ticker else ''
    root = '../' if lang == 'es' else '../../'
    more = f'<a href="{root}closets-y-vestidores/{"" if lang == "es" else lang + "/"}" class="btn-secondary">{c["more_link"]}</a>'

    items = ''.join(f'<li><strong>{t}</strong> — {d}</li>\n        ' for t, d in c['s2_items'])
    steps = ''.join(
        f'''    <div class="process-step">
      <div class="step-num">0{i}</div>
      <div class="step-content">
        <h3>{t}</h3>
        <p>{d}</p>
      </div>
    </div>
''' for i, (t, d) in enumerate(c['steps'], 1))
    faq = c['faq']
    faq_l = ''.join(f'<h3>{q}</h3>\n      <p>{a}</p>\n      ' for q, a in faq[:2])
    faq_r = ''.join(f'<h3>{q}</h3>\n      <p>{a}</p>\n      ' for q, a in faq[2:])
    p = c['s1_p']
    return f'''
<div class="page-hero reveal">
  <p class="page-eyebrow">{c['eyebrow']}</p>
  <h1>{c['h1a']}<br><em>{c['h1b']}</em></h1>
  <p class="lead">{c['lead']}</p>
  <div style="display:flex;gap:16px;flex-wrap:wrap">
    {wa_html}
    {more}
  </div>
</div>
{ticker_html}

<div class="content-section reveal">
  <div class="gold-divider"></div>
  <div class="content-grid">
    <div>
      <h2>{c['s1_h2']}</h2>
      <p>{p[0]}</p>
      <p>{p[1]}</p>
      <p>{p[2]}</p>
      <h3>{c['s1_h3']}</h3>
      <p>{c['s1_p4']}</p>
    </div>
    <div>
      <h2>{c['s2_h2']}</h2>
      <ul>
        {items}</ul>
      <h3>{c['s2_h3']}</h3>
      <p>{c['s2_p']}</p>
    </div>
  </div>
</div>

<div style="background:var(--gris-clair);padding:80px 60px">
  <div style="max-width:1300px;margin:0 auto">
    <div class="gold-divider"></div>
    <h2 style="font-family:'Cormorant Garamond',serif;font-size:clamp(28px,3.5vw,42px);font-weight:300;margin-bottom:48px">{c['steps_h2'].replace('<em>', '<em style="font-style:italic;color:#E8C97A">')}</h2>
{steps}  </div>
</div>

<div class="content-section reveal">
  <div class="gold-divider"></div>
  <h2>{c['faq_h2']}</h2>
  <div class="content-grid">
    <div>
      {faq_l.rstrip()}
    </div>
    <div>
      {faq_r.rstrip()}
    </div>
  </div>
</div>

<div class="cta-section">
  <div class="cta-section-content">
    <h2>{c['cta_h2']}</h2>
    <p>{c['cta_p']}</p>
    <div class="cta-buttons">
      {wa_html}
      {sec_html}
    </div>
  </div>
</div>

'''


def build(lang):
    c = C[lang]
    src = f"{BASE}/closets-y-vestidores/index.html" if lang == 'es' else f"{BASE}/closets-y-vestidores/{lang}/index.html"
    tpl = open(src, encoding='utf-8').read()
    s = tpl
    s = re.sub(r'<title>.*?</title>', lambda m: f"<title>{c['title']}</title>", s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*">', lambda m: f'<meta name="description" content="{c["desc"]}">', s, count=1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', lambda m: f'<meta property="og:title" content="{c["title"]}">', s, count=1)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', lambda m: f'<meta property="og:description" content="{c["desc"]}">', s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*">', lambda m: f'<meta property="og:url" content="{url(lang)}">', s, count=1)
    # canonical + hreflang
    s = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\s*', '', s)
    s = re.sub(r'<link rel="canonical" href="[^"]*">', lambda m: f'<link rel="canonical" href="{url(lang)}">\n' + hreflangs().rstrip('\n'), s, count=1)
    # JSON-LD : remplacer tout ce qui existe
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', '', s, flags=re.S)
    s = s.replace('<style>', schema(lang, c) + '<style>', 1)
    # sélecteur de langue : lien vers la version ES de CETTE page
    s = s.replace(f'href="{DOMAIN}/closets-y-vestidores/" class="lang-dropdown-item"', f'href="{url("es")}" class="lang-dropdown-item"')
    # fil d'Ariane + contenu
    i = s.find('<nav class="breadcrumb"')
    e = s.find('</nav>', i) + len('</nav>')
    root = '../' if lang == 'es' else '../../'
    bc = f'<nav class="breadcrumb" aria-label="{c["bc_aria"]}"><a href="{root}">{c["crumb_home"]}</a><span>›</span><span>{c["crumb"]}</span></nav>'
    f = s.find('<footer')
    body = build_content(lang, c, tpl)
    s = s[:i] + bc + '\n' + body + s[f:]
    # pas d'élément de menu « actif » erroné : on laisse tel quel (la page parente reste surlignée)
    out = f"{BASE}/{SLUG}/index.html" if lang == 'es' else f"{BASE}/{SLUG}/{lang}/index.html"
    import os
    os.makedirs(os.path.dirname(out), exist_ok=True)
    _t = list(re.finditer(r'<div class="ticker-wrap".*?</div>\s*</div>', s, re.S))
    for _m in reversed(_t[1:]):
        s = s[:_m.start()] + s[_m.end():]
    open(out, 'w', encoding='utf-8').write(s)
    return out


if __name__ == '__main__':
    for l in LANGS:
        print('OK', build(l))
