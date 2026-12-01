"""Service and case-study pages for the agency website.

Each page is plain, server-rendered HTML: a real address, its own title, description, canonical link,
JSON-LD and internal links back to the home page. build4.py calls build_pages() with the project data
the home page uses (P, CORE, FAQ from site.js), so the pages never drift from the home page.
"""
import html, json, os

SITE = 'https://www.onestop-solutions.in'
PHONE_TXT, PHONE_TEL, WA = '+91 90149 52056', '+919014952056', '919014952056'
EMAIL = 'workwithonestop@gmail.com'
ORG = SITE + '/#org'
# Self-hosted fonts (assets/fonts/), inlined so no font stylesheet blocks the first paint
FONT_CSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'assets', 'fonts', 'fonts.css'), encoding='utf-8').read()
FONTS = ('https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600'
         '&family=Geist+Mono:wght@400;500&display=swap')
GA = '''<script async src="https://www.googletagmanager.com/gtag/js?id=G-HW0ZNGX66F"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-HW0ZNGX66F');
</script>'''
e = lambda s: html.escape(str(s), quote=True)

# ---------- Services: what each page says. Facts only from what the studio states on its site. ----------
SERVICES = [
    {'slug': 'website-development', 'core': 'Websites', 'nav': 'Websites',
     'title': 'Website Design & Development Company in India | One Stop Solutions',
     'desc': 'Fast, story-led business websites designed and built in India. Simple sites in 4–7 days, SEO-ready, with real projects to show. Book a free call.',
     'h1': 'Website design and development for growing businesses',
     'lead': ('One Stop Solutions designs and builds business websites in India. We write the story, design every page, '
              'build it in Framer or custom code, and launch it SEO-ready. A simple website takes 4–7 days.'),
     'who': ['Businesses that need a site that wins leads, not a brochure', 'New brands that must earn trust before the first sale',
             'Startups and institutions that need a fast, modern site', 'Teams outside India that want a remote studio'],
     'get': [('Brand and story', 'We find what makes you different and turn it into clear headlines and sections.'),
             ('Design for every screen', 'Each page is designed for phones first, then tablets and desktops.'),
             ('Framer or custom code', 'Framer when you want to edit it yourself; React or Next.js when you need more.'),
             ('SEO-ready pages', 'Titles, descriptions, schema, sitemap and fast loading are built in from day one.'),
             ('Lead capture', 'Contact forms, WhatsApp and booking flows that send leads to you.'),
             ('Hosting and care', 'Domain, hosting, backups and fixes after launch, if you want them.')],
     'work': ['ornate', 'aaravi', 'ngb', 'sapience', 'lumora', 'timelly', 'biglogic', 'bookaholic'],
     'faq': [('How long does a website take?', 'A simple business website takes 4–7 days. A larger site with many pages, a CMS or custom features takes longer; we give you a timeline after the first call.'),
             ('Will my website rank on Google?', 'Every site ships with the basics Google looks for: fast pages, clean headings, titles, descriptions, schema and a sitemap. Ranking also needs good content and time, and we can help with SEO after launch.'),
             ('Can I edit the website myself?', 'Yes. If you want to edit text and images yourself, we build in Framer or add a simple CMS, and show you how to use it.'),
             ('Who owns the website?', 'You do. The code, designs, domain and accounts are in your name.')]},
    {'slug': 'erp-software-development', 'core': 'ERPs, SaaS & dashboards', 'nav': 'ERP & dashboards',
     'title': 'Custom ERP Software Development in India | One Stop Solutions',
     'desc': 'Custom ERP, SaaS and dashboards built around how your business works: role-based portals, approvals, reports, WhatsApp and payments.',
     'h1': 'Custom ERP software and dashboards, built around your business',
     'lead': ('One Stop Solutions builds custom ERP software, SaaS products and dashboards in India. Instead of bending your '
              'business to an off-the-shelf tool, we map how you really work and build one portal for it, with a login for each role.'),
     'who': ['Manufacturers and traders still running on notebooks and spreadsheets', 'Colleges and schools with many departments and roles',
             'Founders building a SaaS product', 'Teams that need one dashboard instead of five tools'],
     'get': [('Role-based portals', 'Each role sees only what it needs: owner, admin, accountant, staff, partners.'),
             ('Your real workflow', 'Purchase, production, stock, sales, finance, or whatever steps your business runs on.'),
             ('Reports and approvals', 'Big numbers first, details one tap away, and approvals with an audit trail.'),
             ('WhatsApp and payments', 'Invoices, reminders and reports sent on WhatsApp; online payments where you need them.'),
             ('Tested before launch', 'Automated tests and role-by-role testing before anyone relies on it.'),
             ('Scale later', 'New modules and features as the business grows, on the same codebase.')],
     'work': ['bk', 'scampus', 'core', 'agencyos', 'tapp'],
     'faq': [('Why build a custom ERP instead of buying one?', 'Off-the-shelf ERPs track accounts well but rarely fit how a specific business runs. A custom ERP follows your exact steps and roles, so people actually use it.'),
             ('How long does a custom ERP take?', 'A full product, design and development, takes 2–8 weeks depending on how many modules and roles it has. We share a phase-by-phase plan after discovery.'),
             ('What technology do you use?', 'For Beere Kesava ERP we used React, NestJS, PostgreSQL, Prisma and the WhatsApp API. We pick the stack that fits your project.'),
             ('Who owns the software?', 'You do. The code, designs, servers and accounts are in your name.')]},
    {'slug': 'mobile-app-development', 'core': 'Mobile apps', 'nav': 'Mobile apps',
     'title': 'Flutter Mobile App Development in India | One Stop Solutions',
     'desc': 'Android and iOS apps from one Flutter codebase, designed and built in India: payments, logins and app store launch. See LimitX. Book a free call.',
     'h1': 'Mobile app development for Android and iOS, in Flutter',
     'lead': ('One Stop Solutions designs and builds mobile apps in Flutter, so one codebase runs on both Android and iOS. '
              'We handle the design system, payments, logins and the app store launch.'),
     'who': ['Startups launching their first app', 'Businesses that want customers to order, pay or book from their phone',
             'Teams with a web product that need a companion app', 'Founders who need one team for design and build'],
     'get': [('One Flutter codebase', 'Android and iOS from the same code, so you pay for one build, not two.'),
             ('A real design system', 'Colours, type, components and themes, so every screen feels like one app.'),
             ('Payments and logins', 'Phone sign-in, OTP verification and safe payment flows.'),
             ('Built for one hand', 'Bottom navigation and large tap targets for everyday use.'),
             ('App store launch', 'Store listings, screenshots and submission to Google Play and the App Store.'),
             ('Updates after launch', 'New features and fixes as your users ask for them.')],
     'work': ['limitx', 'billing'],
     'faq': [('Why Flutter?', 'Flutter lets one codebase run on Android and iOS with native-feeling performance, which saves time and cost compared with building two separate apps.'),
             ('How long does an app take?', 'A full product, design and development, takes 2–8 weeks depending on the screens and features. We share a plan after discovery.'),
             ('Do you publish the app to the stores?', 'Yes. We prepare the store listings and submit the app to Google Play and the App Store under your accounts.'),
             ('Who owns the app?', 'You do. The code, designs and store accounts are in your name.')]},
    {'slug': 'ui-ux-design', 'core': 'UI/UX & product design', 'nav': 'UI/UX design',
     'title': 'UI/UX & Product Design Agency in India | One Stop Solutions',
     'desc': 'UI/UX and product design in India, research first: user flows, wireframes, clickable prototypes and design systems for apps, SaaS and dashboards.',
     'h1': 'UI/UX and product design that users understand',
     'lead': ('One Stop Solutions designs apps, SaaS products and dashboards, research first. We talk to your users, map their '
              'flows, sketch wireframes and turn them into clickable prototypes and a design system your developers can build from.'),
     'who': ['Founders who need a product designed before it is built', 'Teams whose current app confuses users',
             'Institutions with complex portals and many roles', 'Developers who need a clean design system to follow'],
     'get': [('User research', 'Interviews and competitor reviews before a single screen is drawn.'),
             ('User journeys and flows', 'Who uses it, what they need, and the shortest path to get it done.'),
             ('Wireframes', 'Layouts agreed early, when changes are cheap.'),
             ('Clickable prototypes', 'Click through the real product in Figma before it is built.'),
             ('Design systems', 'Colours, type and components documented for your developers.'),
             ('Handoff and support', 'Specs and answers for your team while they build, or we build it ourselves.')],
     'work': ['scampus', 'core', 'deck', 'ums', 'police'],
     'faq': [('What is the difference between UI and UX design?', 'UX design decides how the product works: the flows, structure and steps. UI design decides how it looks: layout, colour, type and components. We do both, research first.'),
             ('Do you only design, or also build?', 'Both. We can hand the design to your developers, or build it ourselves as one team.'),
             ('What tools do you use?', 'We design in Figma and share clickable prototypes you can open in a browser.'),
             ('Who owns the designs?', 'You do. The Figma files and all assets are yours.')]},
]
PHASES = [('Connect', 'A free call to understand your business and goals.'), ('Discover', 'Research your market, competitors and users.'),
          ('Define', 'Agree the users, flows and scope, with your sign-off.'), ('Design', 'Wireframes, then the final screens and prototype.'),
          ('Build', 'Development with weekly updates: done, next, needed.'), ('Launch', 'Testing, then go-live on your domain and accounts.'),
          ('Grow', 'Fixes, new features and growth after launch.')]
CASE_SLUG = {'bk': 'beere-kesava-erp', 'ornate': 'ornate-fest-website', 'aaravi': 'aaravi-collectives',
             'ngb': 'ngb-fitness-website', 'limitx': 'limitx-app'}


def img_of(p, n):
    return f'/img/{n}.webp' if isinstance(n, str) else f'/img/{p["key"]}-{n}.webp'


def head(title, desc, path, ld, image='/img/og-image.png'):
    url = SITE + path
    return f'''<!doctype html>
<html lang="en">
<head>
{GA}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#0b0b0b">
<meta property="og:type" content="website">
<meta property="og:site_name" content="One Stop Solutions">
<meta property="og:locale" content="en_IN">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}{image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{SITE}{image}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="preload" href="/assets/fonts/geist-latin.woff2" as="font" type="font/woff2" crossorigin>
<style>{FONT_CSS}</style>
<link rel="stylesheet" href="/assets/page.css">
</head>
<body>
'''


def nav(logo):
    links = ''.join(f'<a href="/services/{s["slug"]}/">{e(s["nav"])}</a>' for s in SERVICES)
    return f'''<header class="pg-nav"><div class="pg-wrap pg-nav__in">
  <a class="pg-nav__logo" href="/" aria-label="One Stop Solutions home"><svg viewBox="0 0 1573 365" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="{logo}"/></svg></a>
  <nav class="pg-nav__links" aria-label="Services">{links}<a href="/#work">Work</a></nav>
  <a class="pg-btn is--volt" href="/#contact">Let’s talk</a>
</div></header>
<main id="main">
'''


def crumbs(items):
    """items: [(name, path or None)]. Returns visible breadcrumb HTML and BreadcrumbList JSON-LD."""
    vis = ' <span aria-hidden="true">/</span> '.join(f'<a href="{p}">{e(n)}</a>' if p else f'<span aria-current="page">{e(n)}</span>' for n, p in items)
    ld = {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, **({'item': SITE + p} if p else {})} for i, (n, p) in enumerate(items)]}
    return f'<nav class="pg-crumbs" aria-label="Breadcrumb">{vis}</nav>', ld


def cta(title='Have a project in mind?', line='Tell us about it on a free call. You get a clear plan, timeline and next steps.'):
    return f'''<section class="pg-cta"><div class="pg-wrap pg-cta__in">
  <div><h2>{e(title)}</h2><p>{e(line)}</p></div>
  <div class="pg-cta__acts">
    <a class="pg-btn is--volt" href="/#contact">Start a project</a>
    <a class="pg-btn is--glass" href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp us</a>
  </div>
  <p class="pg-cta__contact">Call <a href="tel:{PHONE_TEL}">{PHONE_TXT}</a> · Email <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div></section>
'''


def foot():
    svc = ''.join(f'<li><a href="/services/{s["slug"]}/">{e(s["nav"])}</a></li>' for s in SERVICES)
    work = ''.join(f'<li><a href="/work/{v}/">{e(n)}</a></li>' for v, n in
                   [('beere-kesava-erp', 'Beere Kesava ERP'), ('ornate-fest-website', 'Ornate ’26'), ('aaravi-collectives', 'Aaravi Collectives'),
                    ('ngb-fitness-website', 'NGB'), ('limitx-app', 'LimitX')])
    return f'''</main>
<footer class="pg-foot"><div class="pg-wrap pg-foot__in">
  <div class="pg-foot__brand"><b>One Stop Solutions</b><p>Design and development studio in Andhra Pradesh, India. Websites, ERPs, dashboards and mobile apps.</p></div>
  <div><h2>Services</h2><ul>{svc}</ul></div>
  <div><h2>Work</h2><ul>{work}</ul></div>
  <div><h2>Studio</h2><ul><li><a href="/">Home</a></li><li><a href="/process/">Our process</a></li><li><a href="/#team">Team</a></li><li><a href="/#faq">Questions</a></li><li><a href="https://www.linkedin.com/company/onestop-solutions-studio" target="_blank" rel="noopener">LinkedIn</a></li></ul></div>
</div><p class="pg-wrap pg-foot__legal">© 2026 One Stop Solutions · <a href="tel:{PHONE_TEL}">{PHONE_TXT}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="/privacy/">Privacy</a> · <a href="/terms/">Terms</a></p></footer>
<script>
/* GA4: contact taps on service and case pages */
document.addEventListener('click', function (e) {{
  var a = e.target.closest && e.target.closest('a[href]'); if (!a || typeof gtag !== 'function') return;
  var h = a.getAttribute('href'), page = location.pathname;
  if (h.indexOf('https://wa.me/') === 0) gtag('event', 'contact_whatsapp', {{ place: page }});
  else if (h.indexOf('tel:') === 0) gtag('event', 'contact_call', {{ place: page }});
  else if (h.indexOf('mailto:') === 0) gtag('event', 'contact_email', {{ place: page }});
  else if (h.indexOf('/#contact') === 0) gtag('event', 'start_project', {{ place: page }});
}}, true);
</script>
</body>
</html>
'''


def project_card(p):
    slug = CASE_SLUG.get(p['id'])
    href = f'/work/{slug}/' if slug else (p.get('live') or (p['links'][0][1] if p.get('links') else ''))
    ext = '' if slug or not href else ' target="_blank" rel="noopener"'
    if p.get('key'):
        kind = next((k for n, k in p['imgs'] if n == p['cover']), p['imgs'][0][1])
        pic = f'<img src="{img_of(p, p["cover"])}" alt="{e(p["name"])}: {e(p["what"])}" loading="lazy"{" class=is--phone" if kind == "phone" else ""}>'
    elif p.get('logo'):
        pic = f'<img src="/img/logo-{p["logo"]}.webp" alt="{e(p["name"])} logo" loading="lazy" class="is--logo">'
    else:
        pic = f'<span class="pg-card__mark">{e(p.get("mark") or p["name"])}</span>'
    label = 'Read the case study' if slug else ('View live' if href else 'Design · on request')
    inner = f'<span class="pg-card__img">{pic}</span><span class="pg-card__body"><b>{e(p["name"])}</b><span>{e(p["what"])}</span><em>{label} {"→" if href else ""}</em></span>'
    return f'<a class="pg-card" href="{href}"{ext}>{inner}</a>' if href else f'<div class="pg-card">{inner}</div>'


def service_page(s, P, logo):
    byid = {p['id']: p for p in P}
    path = f'/services/{s["slug"]}/'
    bc_html, bc_ld = crumbs([('Home', '/'), ('Services', '/#services'), (s['nav'], None)])
    work = [byid[i] for i in s['work'] if i in byid]
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Service', '@id': SITE + path + '#service', 'name': s['h1'], 'serviceType': s['core'],
         'description': s['lead'], 'url': SITE + path, 'provider': {'@id': ORG}, 'areaServed': ['IN', 'Worldwide']},
        {'@type': 'WebPage', '@id': SITE + path, 'url': SITE + path, 'name': s['title'], 'description': s['desc'],
         'isPartOf': {'@id': SITE + '/#site'}, 'about': {'@id': SITE + path + '#service'}, 'inLanguage': 'en-IN', 'breadcrumb': bc_ld},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in s['faq']]},
    ]}
    others = ''.join(f'<li><a href="/services/{o["slug"]}/">{e(o["nav"])}</a></li>' for o in SERVICES if o is not s)
    body = f'''<section class="pg-hero"><div class="pg-wrap">
  {bc_html}
  <p class="pg-eyebrow">Service · {e(s["nav"])}</p>
  <h1>{e(s["h1"])}</h1>
  <p class="pg-lead">{e(s["lead"])}</p>
  <div class="pg-acts"><a class="pg-btn is--volt" href="/#contact">Get a free plan</a><a class="pg-btn is--line" href="#work">See the work</a></div>
</div></section>

<section class="pg-sec"><div class="pg-wrap pg-two">
  <div><h2>Who is this for?</h2></div>
  <ul class="pg-ticks">{''.join(f'<li>{e(w)}</li>' for w in s["who"])}</ul>
</div></section>

<section class="pg-sec"><div class="pg-wrap">
  <h2>What do you get?</h2>
  <div class="pg-grid3">{''.join(f'<div class="pg-feat"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in s["get"])}</div>
</div></section>

<section class="pg-sec" id="work"><div class="pg-wrap">
  <h2>{e(s["nav"])} we have built</h2>
  <p class="pg-sub">Real projects for real businesses. Open a case study or try it live.</p>
  <div class="pg-cards">{''.join(project_card(p) for p in work)}</div>
</div></section>

<section class="pg-sec is--dark"><div class="pg-wrap">
  <h2>How does a project with us work?</h2>
  <p class="pg-sub">Seven phases, with your sign-off at every gate. You get weekly updates: what is done, what is next, what we need from you.</p>
  <ol class="pg-steps">{''.join(f'<li><b>{e(n)}</b><span>{e(d)}</span></li>' for n, d in PHASES)}</ol>
  <p class="pg-note"><a href="/process/">See the full process →</a></p>
</div></section>

<section class="pg-sec"><div class="pg-wrap pg-two">
  <div><h2>Questions about {e(s["nav"].lower() if s["nav"] != "UI/UX design" else "UI/UX design")}</h2><p class="pg-sub">More answers on the <a href="/#faq">home page</a>.</p></div>
  <div class="pg-faq">{''.join(f'<details{" open" if i == 0 else ""}><summary>{e(q)}</summary><p>{e(a)}</p></details>' for i, (q, a) in enumerate(s["faq"]))}</div>
</div></section>

<section class="pg-sec"><div class="pg-wrap pg-two">
  <div><h2>Other services</h2></div>
  <ul class="pg-links">{others}</ul>
</div></section>
'''
    return head(s['title'], s['desc'], path, ld) + nav(logo) + body + cta() + foot()


def case_page(p, P, featured, logo):
    c, slug = p['cs'], CASE_SLUG[p['id']]
    path = f'/work/{slug}/'
    title = f'{p["name"]}: {p["what"].rstrip(".")} | Case study'
    if len(title) > 65:
        title = f'{p["name"]} case study | One Stop Solutions'
    desc = f'{p["what"]} {c["challenge"]} How One Stop Solutions researched, designed, built and launched it.'
    if len(desc) > 150:
        desc = f'{p["what"]} How One Stop Solutions researched, designed, built and launched it.'
    bc_html, bc_ld = crumbs([('Home', '/'), ('Work', '/#work'), (p['name'], None)])
    phone = any(k == 'phone' for _, k in p['imgs'])
    cover = img_of(p, p['cover'])
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Article', '@id': SITE + path + '#article', 'headline': f'{p["name"]}: case study', 'description': desc,
         'image': SITE + cover, 'author': {'@id': ORG}, 'publisher': {'@id': ORG}, 'inLanguage': 'en-IN',
         'about': {'@type': 'CreativeWork', 'name': p['name'], 'description': p['what'], 'creator': {'@id': ORG},
                   **({'url': p['live']} if p.get('live') else {})},
         'mainEntityOfPage': SITE + path},
        {'@type': 'WebPage', '@id': SITE + path, 'url': SITE + path, 'name': title, 'isPartOf': {'@id': SITE + '/#site'},
         'inLanguage': 'en-IN', 'breadcrumb': bc_ld},
    ]}
    ul = lambda a: '<ul class="pg-ticks">' + ''.join(f'<li>{e(x)}</li>' for x in a) + '</ul>'
    shots = [n for n, k in p['imgs']][:4]
    if phone:
        gallery = ''  # the phones already lead the page
    else:
        gallery = '<div class="pg-shots">' + ''.join(f'<img src="{img_of(p, n)}" alt="{e(p["name"])} screen {i + 1}" loading="lazy">' for i, n in enumerate(shots)) + '</div>'
    fi = featured.index(p['id'])
    nxt = next(x for x in P if x['id'] == featured[(fi + 1) % len(featured)])
    live = f'<a class="pg-btn is--volt" href="{e(p["live"])}" target="_blank" rel="noopener">Visit the live {"app" if phone else "site"}</a>' if p.get('live') else ''
    svc = {'web': 'website-development', 'product': 'erp-software-development', 'app': 'mobile-app-development'}.get(p['cat'], 'ui-ux-design')
    svc_name = next(s['nav'] for s in SERVICES if s['slug'] == svc)
    body = f'''<section class="pg-hero"><div class="pg-wrap">
  {bc_html}
  <p class="pg-eyebrow">Case study · {e(" · ".join(p["tags"]))}</p>
  <h1>{e(p["name"])}</h1>
  <p class="pg-lead">{e(p["what"])} {e(p.get("desc", ""))}</p>
  <div class="pg-acts">{live}<a class="pg-btn is--line" href="/#contact">Build something like this</a></div>
  <dl class="pg-facts"><div><dt>Client</dt><dd>{e(p["client"])}</dd></div><div><dt>Platform</dt><dd>{e(p["platform"])}</dd></div><div><dt>What we did</dt><dd>{e(p["scope"])}</dd></div><div><dt>Stack</dt><dd>{e(", ".join(c["stack"]))}</dd></div></dl>
</div></section>

<section class="pg-show{" is--phone" if phone else ""}"><div class="pg-wrap">{'<div class="pg-phones">' + ''.join(f'<img src="{img_of(p, n)}" alt="{e(p["name"])} app screen {i + 1}">' for i, n in enumerate(shots[:3])) + '</div>' if phone else f'<img class="pg-show__img" src="{cover}" alt="{e(p["name"])}: {e(p["what"])}" fetchpriority="high">'}</div></section>

<section class="pg-sec"><div class="pg-wrap pg-two">
  <div><p class="pg-eyebrow">The challenge</p><h2>What problem did {e(p["client"])} have?</h2></div>
  <p class="pg-big">{e(c["challenge"])}</p>
</div></section>

<section class="pg-sec"><div class="pg-wrap">
  <p class="pg-eyebrow">01 · Discover</p><h2>Research</h2>
  <div class="pg-grid2"><div class="pg-feat"><h3>What others offered</h3>{ul(c["competitor"])}</div><div class="pg-feat"><h3>What users told us</h3>{ul(c["research"])}</div></div>
</div></section>

<section class="pg-sec"><div class="pg-wrap">
  <p class="pg-eyebrow">02 · Define</p><h2>Who uses it, and how</h2>
  <p class="pg-sub">{len(c["users"])} types of users: {e(", ".join(c["users"]))}.</p>
  <ol class="pg-flow">{''.join(f'<li><span>{i + 1:02d}</span>{e(f)}</li>' for i, f in enumerate(c["flow"]))}</ol>
</div></section>

<section class="pg-sec"><div class="pg-wrap pg-grid3">
  <div class="pg-feat"><p class="pg-eyebrow">03 · Design</p><h3>Design</h3>{ul(c["design"])}</div>
  <div class="pg-feat"><p class="pg-eyebrow">04 · Build</p><h3>Build</h3>{ul(c["build"])}</div>
  <div class="pg-feat"><p class="pg-eyebrow">05 · Launch</p><h3>Test and launch</h3>{ul(c["launch"])}</div>
</div></section>

{f'<section class="pg-sec"><div class="pg-wrap">{gallery}</div></section>' if gallery else ''}

<section class="pg-sec is--dark"><div class="pg-wrap pg-two">
  <div><p class="pg-eyebrow">The result</p><h2>What changed</h2></div>
  <div>{''.join(f'<p class="pg-big">{e(r)}</p>' for r in c["result"])}</div>
</div></section>

<section class="pg-sec"><div class="pg-wrap pg-next">
  <a href="/services/{svc}/"><span class="pg-eyebrow">Service</span><b>{e(svc_name)} →</b></a>
  <a href="/work/{CASE_SLUG[nxt["id"]]}/"><span class="pg-eyebrow">Next case study</span><b>{e(nxt["name"])} →</b></a>
</div></section>
'''
    return head(title, desc, path, ld, cover if not phone else '/img/og-image.png') + nav(logo) + body + cta('Want something like this?') + foot()


# ---------- Privacy and terms: plain words, matching what the site really collects ----------
UPDATED = '1 December 2026'
PRIVACY = [
    ('Who we are', ['One Stop Solutions ("we", "us") is a design and development studio in Andhra Pradesh, India. '
                    f'This policy covers onestop-solutions.in. Questions go to {EMAIL} or {PHONE_TXT}.']),
    ('What we collect', ['<b>When you send a project brief</b>: your name, email or phone, company, the kind of project, '
                         'its stage, when you want to launch and your message. You type all of this yourself.',
                         '<b>When you browse</b>: Google Analytics (GA4) records pages viewed, device type, rough location '
                         'and how you arrived. It uses cookies. We do not see who you are from this.',
                         '<b>To stop spam</b>: your network address is used for up to one hour to limit how many briefs '
                         'one network can send. It is not stored with your brief.']),
    ('How we use it', ['To reply to your brief, prepare a plan or quote, and run the project if you hire us.',
                       'To understand which pages help visitors, so we can improve the site.',
                       'We do not sell your information, and we do not add you to a mailing list without asking.']),
    ('Where it is kept', ['Briefs are stored in a database run by Upstash, through our host Vercel. Analytics data is '
                          'kept by Google. These services may store data outside India. Only our team can read the briefs.']),
    ('How long we keep it', ['Briefs are kept for as long as we need them to talk with you or deliver your project, '
                             'and you can ask us to delete yours at any time.']),
    ('Your choices', ['Ask to see, correct or delete the information you sent us: email ' + EMAIL + '.',
                      'Block or delete cookies in your browser, or use Google’s opt-out add-on to stop Analytics.',
                      'We will answer within 30 days.']),
    ('Other sites', ['Live previews, WhatsApp and links to client sites open services run by others, '
                     'with their own privacy policies.']),
    ('Changes', ['If we change this policy, we will update the date at the top of this page.']),
]
TERMS = [
    ('About these terms', ['These terms cover your use of onestop-solutions.in. Work we do for you is covered by a '
                           'separate proposal or agreement, which wins if the two ever differ.']),
    ('Using the site', ['You may browse, share links to and read this site. Please do not copy its design, code or '
                        'content to use as your own, or try to break or overload it.']),
    ('Our work and client work', ['Projects shown here are shown with permission or are publicly live. Each client owns '
                                  'their brand, product and content. Our own text, design and code on this site belong to One Stop Solutions.']),
    ('Quotes and timelines', ['Timelines on this site, such as "4–7 days for a website" and "2–8 weeks for a full product", '
                              'are typical ranges, not promises. Your proposal sets the real scope, price and dates.']),
    ('Ownership after a project', ['When a project is paid in full, the code, designs and accounts we made for it are yours, '
                                   'as your agreement sets out.']),
    ('Links and previews', ['Live previews and links open other websites. We are not responsible for their content.']),
    ('No guarantees', ['We keep this site accurate and running, but it is provided as it is. We are not liable for losses '
                       'from using it, as far as the law allows.']),
    ('Law', ['These terms follow the laws of India. Courts in Andhra Pradesh handle any dispute.']),
    ('Contact', [f'Email {EMAIL} or call {PHONE_TXT}.']),
]


def legal_page(kind, logo):
    is_p = kind == 'privacy'
    path = '/privacy/' if is_p else '/terms/'
    name = 'Privacy policy' if is_p else 'Terms of use'
    title = f'{name} | One Stop Solutions'
    desc = ('How One Stop Solutions collects, uses and protects the information you share on onestop-solutions.in.' if is_p
            else 'The terms for using onestop-solutions.in, the website of One Stop Solutions.')
    bc_html, bc_ld = crumbs([('Home', '/'), (name, None)])
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebPage', '@id': SITE + path, 'url': SITE + path, 'name': title, 'description': desc,
         'isPartOf': {'@id': SITE + '/#site'}, 'publisher': {'@id': ORG}, 'inLanguage': 'en-IN', 'breadcrumb': bc_ld}]}
    secs = ''.join(f'<section class="pg-legal__sec"><h2>{e(h)}</h2>' + ''.join(f'<p>{t}</p>' for t in ps) + '</section>'
                   for h, ps in (PRIVACY if is_p else TERMS))
    body = f'''<section class="pg-hero"><div class="pg-wrap">
  {bc_html}
  <h1>{name}</h1>
  <p class="pg-sub">Last updated {UPDATED}</p>
</div></section>
<section class="pg-sec"><div class="pg-wrap pg-legal">{secs}</div></section>
'''
    return head(title, desc, path, ld) + nav(logo) + body + foot()


def build_pages(repo, data, logo):
    P, featured = data.get('P', []), data.get('FEATURED', [])
    if not P:
        print('  ! no project data: service and case pages skipped'); return []
    out = []
    for s in SERVICES:
        out.append((f'services/{s["slug"]}/index.html', service_page(s, P, logo)))
    for pid in featured:
        p = next(x for x in P if x['id'] == pid)
        if p.get('cs') and pid in CASE_SLUG:
            out.append((f'work/{CASE_SLUG[pid]}/index.html', case_page(p, P, featured, logo)))
    out.append(('privacy/index.html', legal_page('privacy', logo)))
    out.append(('terms/index.html', legal_page('terms', logo)))
    for rel, page in out:
        dst = os.path.join(repo, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        open(dst, 'w', encoding='utf-8').write(page)
    print(f'  pages: {len(out)} ({", ".join("/" + r.rsplit("/", 1)[0] + "/" for r, _ in out)})')
    return ['/' + r.rsplit('/', 1)[0] + '/' for r, _ in out]
