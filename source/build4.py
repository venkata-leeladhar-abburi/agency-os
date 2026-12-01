#!/usr/bin/env python3
"""Assemble the One Stop Solutions agency website into <repo>/index.html (images live in <repo>/img/)."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, 'src2'))
import content as CT  # noqa: E402
from build3 import read, css_blocks, SCRIPTS  # noqa: E402

FONTS = ('https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600'
         '&family=Geist+Mono:wght@400;500&family=Caveat:wght@500;600&display=swap')
FAV = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' "
       "fill='%23111'/%3E%3Ccircle cx='32' cy='32' r='14' fill='none' stroke='%23ff5a1f' stroke-width='7'/%3E%3C/svg%3E")
TITLE = 'Website, App & ERP Development in India | One Stop Solutions'
DESC = ('Websites, ERPs, dashboards and mobile apps for growing businesses, designed and built by '
        'One Stop Solutions in Andhra Pradesh, India.')
SITE = 'https://www.onestop-solutions.in/'
# Self-hosted fonts (assets/fonts/), inlined so no font stylesheet blocks the first paint
FONT_CSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'fonts', 'fonts.css'), encoding='utf-8').read()
OG_IMG = SITE + 'img/og-image.png'
PHONE = '+91-90149-52056'
EMAIL = 'workwithonestop@gmail.com'

def make_ld(data):
    """Business, website, services, featured work and FAQ as JSON-LD.
    Only facts the site itself states: no street address or hours until they are confirmed.
    Keep name, phone, email and links the same as on Google Business Profile, LinkedIn and every listing."""
    org = SITE + '#org'
    services = [{'@type': 'Service', 'name': c['name'], 'description': c['line'],
                 'serviceType': c['name'], 'provider': {'@id': org}, 'areaServed': ['IN', 'Worldwide']}
                for c in data.get('CORE', [])]
    byid = {p['id']: p for p in data.get('P', [])}
    work = [byid[i] for i in data.get('FEATURED', []) if i in byid]
    graph = [
        {'@type': 'ProfessionalService', '@id': org, 'name': 'One Stop Solutions',
         'alternateName': ['Onestop', 'OneStop Solutions', 'Onestop Solutions Studio'],
         'url': SITE, 'logo': SITE + 'icon-512.png', 'image': OG_IMG,
         'email': EMAIL, 'telephone': PHONE, 'description': DESC,
         'slogan': 'Websites, ERPs and mobile apps for growing businesses.',
         'founder': {'@type': 'Person', 'name': 'Venkata Leeladhar Abburi', 'jobTitle': 'Founder and Product Designer',
                     'sameAs': 'https://www.linkedin.com/in/venkata-leeladhar-abburi'},
         'address': {'@type': 'PostalAddress', 'addressRegion': 'Andhra Pradesh', 'addressCountry': 'IN'},
         'areaServed': ['IN', 'Worldwide'],
         'contactPoint': {'@type': 'ContactPoint', 'telephone': PHONE, 'email': EMAIL,
                          'contactType': 'sales', 'availableLanguage': ['English', 'Telugu', 'Hindi']},
         'knowsAbout': ['Website design', 'Web development', 'Mobile app development', 'Flutter',
                        'ERP software', 'SaaS dashboards', 'UI/UX design', 'Branding'],
         'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'Services',
                             'itemListElement': [{'@type': 'Offer', 'itemOffered': x} for x in services]},
         'sameAs': ['https://www.linkedin.com/company/onestop-solutions-studio']},
        {'@type': 'WebSite', '@id': SITE + '#site', 'url': SITE, 'name': 'One Stop Solutions',
         'alternateName': 'Onestop', 'publisher': {'@id': org}, 'inLanguage': 'en-IN'},
        {'@type': 'WebPage', '@id': SITE + '#home', 'url': SITE, 'name': TITLE, 'description': DESC,
         'isPartOf': {'@id': SITE + '#site'}, 'about': {'@id': org}, 'inLanguage': 'en-IN',
         'primaryImageOfPage': OG_IMG},
    ]
    if work:
        graph.append({'@type': 'ItemList', '@id': SITE + '#work', 'name': 'Selected work by One Stop Solutions',
                      'itemListElement': [{'@type': 'ListItem', 'position': i + 1,
                                           'item': {'@type': 'CreativeWork', 'name': p['name'], 'description': p['what'],
                                                    'creator': {'@id': org},
                                                    **({'url': p['live']} if p.get('live') else {})}}
                                          for i, p in enumerate(work)]})
    if data.get('FAQ'):
        graph.append({'@type': 'FAQPage', '@id': SITE + '#faq', 'isPartOf': {'@id': SITE + '#home'},
                      'mainEntity': [{'@type': 'Question', 'name': q,
                                      'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in data['FAQ']]})
    return {'@context': 'https://schema.org', '@graph': graph}

# Sections the script builds. Their HTML is also written into the page so crawlers that skip
# JavaScript (GPTBot, PerplexityBot, link previews) read the work, services, team and FAQ.
# The script still renders them on load, with the same markup.
PRERENDER = ['#hero-reel', '#brands', '#cases', '#allband-thumbs', '#core', '#also', '#res', '#prods',
             '#stages', '#phase-cards', '#phase-detail', '#quote-text', '#quote-name', '#quote-role',
             '[data-face]', '#crew', '#faq-list', '#ap-cats', '#ap-grid']

def prerender(body, js):
    """Run the page's render code in Node with a stub DOM and fill the empty containers."""
    import html as H, shutil, subprocess, tempfile
    if not shutil.which('node'):
        print('  ! node not found: sections stay script-only'); return body, {}
    with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False, encoding='utf-8') as f:
        f.write(js[:js.rstrip().rindex('})();')] + 'globalThis.__SEO = { FAQ, CORE, P, FEATURED };\n})();'); path = f.name
    try:
        out = json.loads(subprocess.run(['node', os.path.join(HERE, 'tools', 'prerender.js'), path],
                                        capture_output=True, text=True, check=True).stdout)
    finally:
        os.unlink(path)
    filled = 0
    for sel in PRERENDER:
        w = out.get(sel) or {}
        if sel.startswith('#'):
            inner = w.get('innerHTML')
            if inner is None and 'textContent' in w:
                inner = H.escape(w['textContent'], quote=False)
            if not inner: continue
            pat = re.compile(r'(<([a-z0-9]+)\b[^>]*\bid="' + re.escape(sel[1:]) + r'"[^>]*>)(</\2>)')
            body, n = pat.subn(lambda m: m.group(1) + inner + m.group(3), body, count=1)
        else:
            outer = w.get('outerHTML')
            if not outer: continue
            attr = re.escape(sel[1:-1])
            body, n = re.subn(r'<([a-z0-9]+)\b[^>]*\b' + attr + r'\b[^>]*></\1>', lambda m: outer, body, count=1)
        assert n == 1, 'prerender: no empty container for ' + sel
        filled += n
    print(f'  prerendered {filled} sections')
    return body, out.get('__data') or {}

def write_sitemap(paths):
    """Every indexable page, with today's date as lastmod. Decks and the playbook stay out (noindex)."""
    import datetime
    today = datetime.date.today().isoformat()
    urls = ''.join(f'  <url>\n    <loc>{SITE.rstrip("/")}{p}</loc>\n    <lastmod>{today}</lastmod>\n  </url>\n' for p in paths)
    open(os.path.join(REPO, 'sitemap.xml'), 'w').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + '</urlset>\n')
    print(f'  sitemap: {len(paths)} urls')

def image_sizes():
    """{'img/x.webp': [w, h]} for every site image, read with macOS sips (empty if sips is missing)."""
    import glob, shutil, subprocess
    files = sorted(f for f in glob.glob(os.path.join(REPO, 'img', '*')) if f.rsplit('.', 1)[-1] in ('webp', 'jpg', 'png'))
    if not files or not shutil.which('sips'):
        print('  ! sips not found: images get no width/height'); return {}
    out = subprocess.run(['sips', '-g', 'pixelWidth', '-g', 'pixelHeight', *files], capture_output=True, text=True).stdout
    dims, cur, w = {}, None, None
    for line in out.splitlines():
        if not line.startswith(' '): cur = 'img/' + os.path.basename(line.strip()); continue
        k, v = line.split(':'); v = int(v)
        if k.strip() == 'pixelWidth': w = v
        else: dims[cur] = [w, v]
    return dims

def build():
    logo = read(HERE, 'logo_path.txt').strip()
    sprite = read(HERE, 'src2', 'sprite.html').replace('__LOGO_PATH__', logo).strip()
    css = '[hidden]{display:none!important}\n' + '\n'.join([
        read(HERE, 'src', 'base.css').strip(), css_blocks(['JOURNEY', 'INVEST', 'FOOTER', 'MODAL CONTENT']),
        read(HERE, 'src4', 'site.css').strip()])
    body = read(HERE, 'src4', 'site.html').replace('__SPRITE__', sprite).strip()
    data = {'phases': [{k: v for k, v in p.items() if k != 'team'} for p in CT.PHASES]}
    js = ("(() => {\n'use strict';\nconst C = " + json.dumps(data, ensure_ascii=False) + ';\n'
          + 'const IMGDIM = ' + json.dumps(image_sizes(), separators=(',', ':')) + ';\n'
          + read(HERE, 'src2', 'core.js').strip() + '\n\n' + read(HERE, 'src4', 'site.js').strip() + '\n})();')
    body, data_js = prerender(body, js)
    for label, chunk in (('css', css), ('body', body), ('js', js)):
        assert '__LOGO_PATH__' not in chunk and '__SPRITE__' not in chunk, label
        assert not re.search(r'clienter|password', chunk, re.I), 'forbidden word in ' + label
        assert not re.search(r'\b(claude-[a-z0-9-]+|opus|sonnet)\b', chunk, re.I), 'model name in ' + label
    assert '</script' not in js.lower()
    # defer: the libraries download without blocking the first paint, then run in order before our code
    tags = '\n'.join(f'<script src="{u}" defer></script>' for u in SCRIPTS)
    html = f'''<!doctype html>
<html lang="en">
<head>
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-HW0ZNGX66F"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-HW0ZNGX66F');
</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{TITLE}</title>
<meta name="description" content="{DESC}">
<meta name="theme-color" content="#0b0b0b">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESC}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{SITE}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="One Stop Solutions">
<meta property="og:url" content="{SITE}">
<meta property="og:locale" content="en_IN">
<meta property="og:image" content="{OG_IMG}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="One Stop Solutions: websites, ERPs, dashboards and apps">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{TITLE}">
<meta name="twitter:description" content="{DESC}">
<meta name="twitter:image" content="{OG_IMG}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<script type="application/ld+json">{json.dumps(make_ld(data_js), ensure_ascii=False)}</script>
<link rel="preload" href="/assets/fonts/geist-latin.woff2" as="font" type="font/woff2" crossorigin>
<style>{FONT_CSS}</style>
<style>
{css}
</style>
</head>
<body>
{body}

{tags}
<script>
document.addEventListener('DOMContentLoaded', function () {{
{js}
}});
</script>
</body>
</html>
'''
    out = os.path.join(REPO, 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(html)
    print(f'site: {len(html.encode()):,} bytes')
    sys.path.insert(0, os.path.join(HERE, 'src4'))
    import pages
    paths = pages.build_pages(REPO, data_js, logo)
    write_sitemap(['/', '/process'] + paths)  # /process matches that page's canonical

if __name__ == '__main__':
    build()
