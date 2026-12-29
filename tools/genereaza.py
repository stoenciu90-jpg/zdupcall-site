#!/usr/bin/env python3
"""Genereaza paginile statice ale zdupcall.ro: penitenciare, pagini legale, recenzii, sitemap, robots, llms.txt.

Rulare:  python3 tools/genereaza.py
Date:    date/penitenciare-tarife.json (tarife ANP), date/penitenciare-info.json (contacte ANP), tools/firma.json
Firma se schimba din tools/firma.json (ex. din ianuarie 2027) si se ruleaza din nou scriptul.
"""
import html
import sys
import json
import os
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://zdupcall.ro'
AZI = date.today().isoformat()
ZADARMA_VERIFICAT = '29.11.2026'
LEGAL_DATA = '29.11.2026'  # schimba cand modifici textele legale

F = json.load(open(os.path.join(ROOT, 'tools/firma.json'), encoding='utf-8'))
T = json.load(open(os.path.join(ROOT, 'date/penitenciare-tarife.json'), encoding='utf-8'))
I = json.load(open(os.path.join(ROOT, 'date/penitenciare-info.json'), encoding='utf-8'))
L = json.load(open(os.path.join(ROOT, 'date/penitenciare-anp-linkuri.json'), encoding='utf-8'))['unitati']
SURSA_TARIFE = 'ANP, răspunsul nr. 500322/SC/18.11.2026, Anexa 1'
INDEXNOW_KEY = 'a7cb80c7c2d542dba9c0691ae018df16'  # cheia din Bing Webmaster

# denumirile oficiale, cu diacritice
NUME = {
    'centrul-de-detentie-braila-tichilesti': 'Centrul de Detenție Brăila-Tichilești',
    'centrul-de-detentie-craiova': 'Centrul de Detenție Craiova',
    'centrul-educativ-buzias': 'Centrul Educativ Buziaș',
    'centrul-educativ-targu-ocna': 'Centrul Educativ Târgu Ocna',
    'arad': 'Penitenciarul Arad', 'aiud': 'Penitenciarul Aiud', 'bacau': 'Penitenciarul Bacău', 'bistrita': 'Penitenciarul Bistrița',
    'botosani': 'Penitenciarul Botoșani', 'bucuresti-rahova': 'Penitenciarul București-Rahova',
    'codlea': 'Penitenciarul Codlea', 'craiova': 'Penitenciarul Craiova', 'deva': 'Penitenciarul Deva',
    'drobeta-turnu-severin': 'Penitenciarul Drobeta-Turnu Severin', 'braila': 'Penitenciarul Brăila',
    'bucuresti-jilava': 'Penitenciarul București-Jilava', 'focsani': 'Penitenciarul Focșani',
    'galati': 'Penitenciarul Galați', 'gaesti': 'Penitenciarul Găești', 'gherla': 'Penitenciarul Gherla',
    'giurgiu': 'Penitenciarul Giurgiu', 'mioveni': 'Penitenciarul Mioveni', 'oradea': 'Penitenciarul Oradea',
    'ploiesti': 'Penitenciarul Ploiești', 'satu-mare': 'Penitenciarul Satu Mare', 'slobozia': 'Penitenciarul Slobozia',
    'spital-bucuresti-jilava': 'Penitenciarul-Spital București-Jilava',
    'spital-bucuresti-rahova': 'Penitenciarul-Spital București-Rahova',
    'spital-mioveni': 'Penitenciarul-Spital Mioveni',
    'spital-constanta-poarta-alba': 'Penitenciarul-Spital Constanța-Poarta Albă',
    'spital-targu-ocna': 'Penitenciarul-Spital Târgu Ocna',
    'de-femei-ploiesti-targsorul-nou': 'Penitenciarul de Femei Ploiești-Târgșorul Nou',
    'targu-jiu': 'Penitenciarul Târgu Jiu', 'targu-mures': 'Penitenciarul Târgu Mureș',
    'timisoara': 'Penitenciarul Timișoara', 'tulcea': 'Penitenciarul Tulcea', 'vaslui': 'Penitenciarul Vaslui',
    'miercurea-ciuc': 'Penitenciarul Miercurea Ciuc', 'margineni': 'Penitenciarul Mărgineni',
    'iasi': 'Penitenciarul Iași', 'baia-mare': 'Penitenciarul Baia Mare',
    'constanta-poarta-alba': 'Penitenciarul Constanța-Poarta Albă', 'spital-dej': 'Penitenciarul-Spital Dej',
}
# adresele paginilor pilot raman neschimbate
SLUG_FIX = {
    'aiud': 'penitenciar-aiud', 'bucuresti-rahova': 'penitenciar-rahova',
    'bucuresti-jilava': 'penitenciar-jilava', 'constanta-poarta-alba': 'penitenciar-poarta-alba',
}


def slug(uid):
    if uid in SLUG_FIX:
        return SLUG_FIX[uid]
    return uid if uid.startswith('centrul-') else f'penitenciar-{uid}'


def lei(x):
    return f'{x:.2f}'.replace('.', ',')


def e(s):
    return html.escape(str(s), quote=True)


def tel_link(t):
    num = ''.join(ch for ch in t.split('(')[0] if ch.isdigit())
    return f'<a href="tel:+4{num}">{e(t.strip())}</a>' if len(num) >= 9 else e(t)


def tels(s):
    return ', '.join(tel_link(x) for x in s.split(';') if x.strip())


# ---------- schelet comun ----------
NAV = [('/', 'Acasă'), ('/telefonia-in-penitenciare/', 'Tarife pe penitenciare'), ('/ghid-instalare/', 'Ghid de instalare'),
       ('/recenzii/', 'Recenzii'), ('/descarca/', 'Descarcă aplicația')]

MENU_LINKS = [('/', 'Acasă'), ('/#cum', 'Cum funcționează'), ('/#preturi', 'Prețuri'), ('/telefonia-in-penitenciare/', 'Tarife pe penitenciare'),
              ('/ghiduri/', 'Ghiduri pentru familii'), ('/recenzii/', 'Recenzii'), ('/ghid-instalare/', 'Ghid de instalare'), ('/zdupcall-vs-zadarma/', 'ZdupCall vs Zadarma'),
              ('/#intrebari', 'Întrebări'), ('/descarca/', 'Descarcă aplicația')]


def menu(current=None, skip_home=False):
    items = ''.join(
        f'<li><a href="{h}"' + (' aria-current="page"' if h == current else '') + (' class="zmenu-dl"' if h == '/descarca/' else '') + f'>{t}</a></li>'
        for h, t in MENU_LINKS if not (skip_home and h == '/'))
    keys = [('/#preturi', 'Prețuri'), ('/telefonia-in-penitenciare/', 'Tarife pe penitenciare'), ('/descarca/', 'Descarcă aplicația')]
    inline = '<ul class="zm-inline">' + ''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in keys) + '</ul>'
    return ('<!-- menu:start --><nav class="zmenu" aria-label="Meniu principal">' + inline + '<button class="zmenu-btn" type="button" aria-expanded="false" aria-controls="zmenu-list" hidden>'
            '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>Meniu</button>'
            f'<ul id="zmenu-list">{items}' + (f'<li><a class="zmenu-wa" href="{F["whatsapp_link"][0]}">Vreau numărul meu (WhatsApp)</a></li>' if skip_home else '') + '</ul></nav><!-- menu:end -->')



def head(title, desc, path, schema=None, extra_css=(), extra_js=(), og_type='website', robots='index, follow'):
    url = SITE + path
    ld = ''
    if schema:
        ld = '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': schema}, ensure_ascii=False) + '</script>\n'
    css = ''.join(f'<link rel="stylesheet" href="{c}">\n' for c in ('/assets/fonts.css', '/assets/ghiduri.css', '/assets/site.css', '/assets/menu.css', *extra_css))
    js = ''.join(f'<script src="{j}" defer></script>\n' for j in ('/assets/menu.js', *extra_js))
    return f'''<!doctype html>
<html lang="ro">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="ro_RO">
<meta property="og:site_name" content="ZdupCall">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="#0B3D26">
{css}{js}{ld}</head>
<body>
<header class="zhead"><a href="/">ZdupCall</a>{menu(path)}</header>
'''


def footer():
    wa = ' · '.join(f'<a href="{l}">{n}</a>' for n, l in zip(F['whatsapp'], F['whatsapp_link']))
    mail = f' · E-mail: <a href="mailto:{F["email"]}">{F["email"]}</a>' if F.get('email') else ''
    return f'''<footer>
<p><strong>ZdupCall</strong> — număr fix pentru apelurile din penitenciar, pe mobil. WhatsApp: {wa}{mail}</p>
<p>Furnizor: {e(F['denumire'])} · CUI {e(F['cui'])} · {e(F['registru'])} · {e(F['sediu'])}</p>
<p><a href="/termeni-si-conditii/">Termeni și condiții</a> · <a href="/confidentialitate/">Politica de confidențialitate</a> · <a href="/cookies/">Politica de cookie-uri</a> · <a href="/retragere/">Dreptul de retragere</a> · <a href="/telefonia-in-penitenciare/">Tarife pe penitenciare</a> · <a href="/ghiduri/">Ghiduri</a> · <a href="/zdupcall-vs-zadarma/">ZdupCall vs Zadarma</a></p>
<p class="anpc"><a href="https://reclamatiisal.anpc.ro/" rel="nofollow noopener" target="_blank"><img src="/assets/img/anpc-sal.png" width="250" height="50" alt="ANPC — Soluționarea alternativă a litigiilor (SAL)"></a> <a href="https://anpc.ro/" rel="nofollow noopener" target="_blank">ANPC — Autoritatea Națională pentru Protecția Consumatorilor</a></p>
<p>ZdupCall nu este afiliat Administrației Naționale a Penitenciarelor (ANP) sau vreunei unități penitenciare. Informațiile despre unități provin din surse publice ANP și pot fi modificate de acestea.</p>
</footer>
'''


def page(path, body):
    out = os.path.join(ROOT, path.strip('/'), 'index.html') if path != '/' else os.path.join(ROOT, 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(body)
    return path


def crumbs(items):
    vis = ' › '.join(f'<a href="{h}">{e(t)}</a>' if h else e(t) for h, t in items)
    sch = {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': t, **({'item': SITE + h} if h else {})} for i, (h, t) in enumerate(items)]}
    return f'<nav class="crumbs" aria-label="Fir de navigare">{vis}</nav>', sch


ORG = {'@type': 'Organization', '@id': SITE + '/#org', 'name': 'ZdupCall', 'description': 'Primul serviciu din România creat special pentru familiile persoanelor private de libertate: număr fix 021, 031 sau 0376 pe care primești apelurile din penitenciar pe mobil.', 'url': SITE + '/', 'logo': SITE + '/icon-512.png',
       'legalName': F['denumire'], 'taxID': F['cui'],
       'contactPoint': [{'@type': 'ContactPoint', 'telephone': '+4' + ''.join(c for c in n if c.isdigit()), 'contactType': 'customer service',
                         'availableLanguage': 'ro'} for n in F['whatsapp']]}


def faq_block(qas):
    vis = '\n'.join(f'<details><summary>{e(q)}</summary><p>{a}</p></details>' for q, a in qas)
    import re
    sch = {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('<[^>]+>', '', a)}} for q, a in qas]}
    return f'<section class="card"><h2>Întrebări frecvente</h2>\n{vis}</section>', sch


CTA = f'''<section class="card cta"><h2>Primești apelurile pe mobil, pe un număr fix</h2>
<p><strong>Primul serviciu din România creat special pentru familiile persoanelor private de libertate.</strong> Familia primește un număr fix 021, 031 sau 0376, pe care persoana dragă îl poate apela din penitenciar la tariful pentru fix. Apelurile sună în aplicația ZdupCall de pe telefonul tău, oriunde ai internet, în România sau în străinătate. Soneria merge și pe silențios dacă îi dai aplicației acces la „Nu deranja”.</p>
<p>Cu contract pe 12 luni: <strong>{F['pret_luna']} lei/lună</strong> sau <strong>{F['pret_an']} lei/an</strong> ({F['pret_an_pe_luna']} lei/lună). Fără contract: <strong>{F['pret_prepaid']} lei/lună</strong>, prepaid, renunți oricând.</p>
<p><a class="button" href="/descarca/">Descarcă aplicația</a> <a class="button ghost" href="{F['whatsapp_link'][0]}">Scrie-ne pe WhatsApp</a></p>
</section>'''

CALC = '''<section id="calculator" class="zdup-calculator" data-calculator data-penitenciar="{uid}">
  <h2>Calculează economia la apeluri</h2>
  <p>Alege timpul aproximativ în care vorbiți ca să compari costul lunar către fix și către mobil.</p>
  <div class="calc-grid">
    <div class="calc-inputs">
      <label for="calc-unit">Penitenciarul sau centrul</label>
      <select id="calc-unit" disabled><option value="">Alege unitatea</option></select>
      <label for="calc-min">Minute pe zi <output id="calc-min-out" for="calc-min">30 min</output></label>
      <input id="calc-min" type="range" min="0" max="90" value="30" disabled>
      <label for="calc-days">Zile pe săptămână <output id="calc-days-out" for="calc-days">7</output></label>
      <input id="calc-days" type="range" min="1" max="7" value="7" disabled>
      <label for="calc-plan-select">Abonamentul familiei</label>
      <select id="calc-plan-select" disabled><option value="luna">Contract 12 luni, plată lunară · {pl} lei/lună</option><option value="an">Contract 12 luni, plată anuală · {pa} lei/an</option><option value="prepaid">Fără contract, prepaid · {pp} lei/lună</option></select>
      <p id="calc-status" role="status">Se încarcă tarifele…</p>
      <noscript><p>Activează JavaScript pentru a folosi calculatorul.</p></noscript>
      <ul id="calc-operators" hidden></ul>
    </div>
    <div class="calc-result">
      <dl aria-live="polite">
        <div><dt>Apeluri către mobil</dt><dd id="calc-mobile">—</dd></div>
        <div><dt>Apeluri către fix cu ZdupCall</dt><dd id="calc-fixed">—</dd></div>
        <div><dt>Economie estimată la cartelă, pe lună</dt><dd id="calc-saved">—</dd></div>
        <div><dt>Rămâne după abonament, pe lună</dt><dd id="calc-net">—</dd></div>
      </dl>
      <p id="calc-net-note" aria-live="polite" hidden>La atât de puține minute abonamentul nu se scoate încă.</p>
      <p class="calc-plan"><strong>Abonament ZdupCall</strong><br>Cu contract pe 12 luni: {pl} lei/lună sau {pa} lei/an. Fără contract: {pp} lei/lună, prepaid.</p>
    </div>
  </div>
  <p class="calc-note">Tarife: {src}. Calculul folosește 4,33 săptămâni pe lună; factura efectivă poate diferi de estimare.</p>
</section>'''


# ---------- paginile de penitenciare ----------
def tip_articulat(tip):
    return {'Penitenciar': 'un penitenciar', 'Penitenciar-spital': 'un penitenciar-spital', 'Centru de detenție': 'un centru de detenție',
            'Centru educativ': 'un centru educativ', 'Penitenciar de femei': 'un penitenciar pentru femei'}.get(tip, 'o unitate a ANP')


def unit_pages():
    units = T['penitenciare']
    by_county = {}
    for u in units:
        by_county.setdefault(I['unitati'][u['id']]['judet'], []).append(u['id'])
    paths = []
    for u in units:
        uid, info = u['id'], I['unitati'][u['id']]
        nume = NUME[uid]
        c = u['calcul']
        fix, mob = c['fix'], c['mobil']
        src_u = u.get('sursa') or SURSA_TARIFE
        op_nec = 'nespecificat' in c['operator']
        prin_op = '' if op_nec else f' prin operatorul {e(c["operator"])}'
        la_tarif = 'la tariful comunicat' if op_nec else f'la tariful {e(c["operator"])}'
        ops = u['operatori']
        path = f'/{slug(uid)}/'
        anp_home = f'https://anp.gov.ro/{info["anp"]}/'
        anp_contact = info.get('contactUrl') or f'https://anp.gov.ro/{info["anp"]}/ro/contact/'
        ratio = mob / fix if fix else 0
        lk = L.get(info['anp'], {})
        vizita_link = f'; reguli și program pe <a href="{lk["vizita"]}" rel="noopener">pagina de vizită a unității</a>' if lk.get('vizita') else ''
        pl_ = [f'<a href="{lk[k]}" rel="noopener">{t}</a>' for k, t in (('permis', 'ce ai voie să introduci'), ('interzis', 'ce nu ai voie să introduci')) if lk.get(k)]
        pachet_link = ('; regulile unității: ' + ' și '.join(pl_)) if pl_ else ''
        rows = ''.join(f'<tr><th scope="row">{e(o["operator"])}</th><td>{lei(o["fix"])}</td><td>{lei(o["mobil"])}</td><td>{lei(o["mobil"] - o["fix"])}</td></tr>' for o in ops)
        multi = len(ops) > 1
        ops_txt = ' și '.join(e(o['operator']) for o in ops)
        lunar = ''
        for m in (10, 20, 30, 60):
            luna = m * 30
            sm = luna * mob
            sf = luna * fix
            net = sm - sf - float(F['pret_luna'].replace(',', '.'))
            lunar += f'<tr><th scope="row">{m} min/zi</th><td>{lei(sm)} lei</td><td>{lei(sf)} lei</td><td>{lei(sm - sf)} lei</td><td>{lei(net) + " lei" if net > 0 else "—"}</td></tr>'
        contact = []
        if info.get('adresa'):
            contact.append(f'<dt>Adresă</dt><dd>{e(info["adresa"])}</dd>')
        if info.get('telefon'):
            contact.append(f'<dt>Telefon</dt><dd>{tels(info["telefon"])}</dd>')
        if info.get('vizite'):
            contact.append(f'<dt>Programare vizite</dt><dd>{tels(info["vizite"])}</dd>')
        if info.get('email'):
            contact.append(f'<dt>E-mail</dt><dd><a href="mailto:{e(info["email"])}">{e(info["email"])}</a></dd>')
        contact.append(f'<dt>Pagina oficială</dt><dd><a href="{anp_contact}" rel="noopener">Contact {e(nume)} pe anp.gov.ro</a> · <a href="{anp_home}" rel="noopener">site-ul unității</a></dd>')
        contact.append('<dt>Programare online</dt><dd><a href="https://programare-vizita.anp.gov.ro/login" rel="noopener">Platforma ANP de programare a vizitelor și a comunicărilor online</a></dd>')
        lipsa = '' if info.get('telefon') else '<p class="note">Datele complete de contact sunt pe pagina oficială ANP a unității (linkul de mai sus).</p>'
        vecini = [x for x in by_county[info['judet']] if x != uid]
        if len(vecini) < 4:
            idx = [x['id'] for x in units]
            k = idx.index(uid)
            vecini += [idx[(k + d) % len(idx)] for d in (1, 2, 3, 4, 5, 6) if idx[(k + d) % len(idx)] not in vecini and idx[(k + d) % len(idx)] != uid]
        vecini = vecini[:6]
        alte = ''.join(f'<li><a href="/{slug(v)}/">{e(NUME[v])}</a> <span>fix {lei(next(x for x in units if x["id"] == v)["calcul"]["fix"])} · mobil {lei(next(x for x in units if x["id"] == v)["calcul"]["mobil"])} lei/min</span></li>' for v in vecini)
        title = f'{nume}: tarife apeluri, telefon și număr fix | ZdupCall'
        desc = f'{nume} ({info["oras"]}, jud. {info["judet"]}): un minut către fix costă {lei(fix)} lei, către mobil {lei(mob)} lei. Telefon, programare vizite și cum primești apelurile pe mobil.'
        crumb_html, crumb_s = crumbs([('/', 'Acasă'), ('/telefonia-in-penitenciare/', 'Tarife pe penitenciare'), (None, nume)])
        faq_html, faq_s = faq_block([
            (f'Cât costă un minut de la {nume} către un număr fix?', f'{lei(fix)} lei pe minut, cu TVA{prin_op}' + (f'. La această unitate lucrează mai mulți operatori: {ops_txt}' if multi else '') + f'. Sursa: {src_u}.'),
            (f'Cât costă un minut de la {nume} către mobil?', f'{lei(mob)} lei pe minut, adică de {ratio:.1f} ori mai mult decât către fix.'.replace('.', ',', 1) if False else f'{lei(mob)} lei pe minut — de aproximativ {str(round(ratio, 1)).replace(".", ",")} ori mai mult decât către fix.'),
            ('Cât costă pe lună 30 de minute pe zi?', f'Către mobil: {lei(900 * mob)} lei; către fix: {lei(900 * fix)} lei (30 de zile). Diferența rămâne în familie; abonamentul ZdupCall costă de la {F["pret_an_pe_luna"]} lei/lună.'),
            (f'Care este telefonul pentru programarea vizitelor la {nume}?', (f'{e(info["vizite"])}, potrivit paginii oficiale ANP. ' if info.get('vizite') else '') + f'Vizitele și comunicările online se pot programa și pe platforma ANP: programare-vizita.anp.gov.ro. Verifică mereu datele pe <a href="{anp_contact}">pagina oficială a unității</a>.'),
            ('Cum primesc pe mobil apelurile de la penitenciar?', f'Cu ZdupCall primești un număr fix 021, 031 sau 0376. Persoana dragă îl trece pe lista numerelor pe care le apelează, după regulile unității, iar apelurile sună în aplicația ZdupCall de pe telefonul tău, oriunde ai internet. Pentru sonerie pe silențios, aplicația are nevoie de acces la „Nu deranja”.'),
            ('ZdupCall are legătură cu ANP sau cu penitenciarul?', 'Nu. ZdupCall este un serviciu privat de telefonie pentru familii. Tarifele apelurilor din penitenciar sunt stabilite de operatorii din unitate; noi îți oferim un număr fix pe care le primești mai ieftin.'),
        ])
        schema = [ORG, crumb_s, faq_s, {
            '@type': ['GovernmentBuilding', 'Place'], 'name': nume,
            **({'address': {'@type': 'PostalAddress', 'streetAddress': info['adresa'], 'addressLocality': info['oras'], 'addressRegion': info['judet'], 'addressCountry': 'RO'}} if info.get('adresa') else {}),
            **({'telephone': info['telefon'].split(';')[0].strip()} if info.get('telefon') else {}),
            'url': anp_home}]
        body = head(title, desc, path, schema, extra_css=('/assets/calculator.css',), extra_js=('/assets/calculator.js',)) + f'''<main>
{crumb_html}
<div class="hero"><h1>{e(nume)}: tarife pentru apeluri, contact și număr fix</h1>
<p>{e(nume)} este {tip_articulat(info['tip'])} din {e(info['oras'])}, județul {e(info['judet'])}. {'Operatorul de telefonie al unității nu ne-a fost încă confirmat.' if op_nec else 'Persoanele private de libertate sună la familie prin ' + (('operatorii ' + ops_txt) if multi else ('operatorul ' + ops_txt)) + '.'} Un minut către un număr <strong>fix costă {lei(fix)} lei</strong>, iar către <strong>mobil {lei(mob)} lei</strong> — de aproximativ {str(round(ratio, 1)).replace('.', ',')} ori mai mult.</p>
<p><a class="button" href="#calculator">Calculează cât economisești</a></p></div>

<section class="card"><h2>Tarife pentru apeluri la {e(nume)}</h2>
<div class="table-wrap" role="region" tabindex="0" aria-label="Lei/minut cu TVA, apeluri către rețele din România"><table><caption>Lei/minut cu TVA, apeluri către rețele din România. Sursă: {src_u}.</caption>
<thead><tr><th scope="col">Operator</th><th scope="col">Către fix</th><th scope="col">Către mobil</th><th scope="col">Diferența</th></tr></thead><tbody>{rows}</tbody></table></div>
{'<p class="note">La unitățile cu mai mulți operatori, calculul folosește varianta cu cea mai mică economie, ca estimarea să nu fie umflată.</p>' if multi else ''}
</section>

<section class="card"><h2>Cât costă o lună de apeluri</h2>
<div class="table-wrap" role="region" tabindex="0" aria-label="Estimare pentru 30 de zile {la_tarif}"><table><caption>Estimare pentru 30 de zile {la_tarif}. Ultima coloană scade abonamentul ZdupCall de {F['pret_luna']} lei/lună (contract 12 luni).</caption>
<thead><tr><th scope="col">Cât vorbiți</th><th scope="col">Către mobil</th><th scope="col">Către fix</th><th scope="col">Diferența</th><th scope="col">Rămâne după abonament</th></tr></thead><tbody>{lunar}</tbody></table></div>
</section>

<section class="card"><h2>Date de contact {e(nume)}</h2>
<dl class="contact">{''.join(contact)}</dl>
{lipsa}<p class="note">{e(info['nota']) if info.get('nota') else 'Date preluate de pe pagina oficială ANP a unității, verificate la ' + e(I['verificat']) + '.'} Programul și numerele se pot schimba; verifică pe anp.gov.ro înainte de vizită.</p>
</section>

{CALC.format(uid=uid, pl=F['pret_luna'], pa=F['pret_an'], pp=F['pret_prepaid'], src=src_u)}

<section class="card"><h2>Cum primești apelurile pe mobil</h2>
<ol><li><strong>Primești un număr fix 021, 031 sau 0376</strong> de la ZdupCall și instalezi aplicația pe Android (<a href="/ghid-instalare/">ghid pas cu pas</a>).</li>
<li><strong>Persoana dragă trece numărul pe lista ei de apeluri</strong>, printr-o cerere scrisă aprobată de directorul unității. Vezi <a href="/ghiduri/lista-numerelor-de-telefon-penitenciar/">cum se pune un număr pe listă</a>.</li>
<li><strong>Apelurile sună în aplicație</strong>, oriunde ai internet mobil sau Wi-Fi. Vezi în <a href="/ghid-instalare/#permisiuni">ghid</a> setările pentru sonerie și ecran blocat.</li></ol>
</section>

<section class="card"><h2>Telefon, vizită și pachet la {e(nume)}</h2>
<ul><li><strong>Telefon:</strong> deținutul poate suna cel mult 10 persoane aprobate de director, de regulă 10 apeluri pe zi, cu cel mult 60 de minute în total (3 apeluri și 30 de minute în regimul de maximă siguranță). Detalii în <a href="/ghiduri/cum-vorbesti-la-telefon-cu-un-detinut/">ghidul despre telefon</a>.</li>
<li><strong>Programarea vizitei:</strong> pe <a href="https://programare-vizita.anp.gov.ro/login" rel="noopener">platforma ANP de programare</a>, telefonic sau prin e-mail{vizita_link}. Vezi <a href="/ghiduri/vizita-si-comunicare-online-penitenciar/">ghidul despre vizită și comunicarea online</a>.</li>
<li><strong>Pachetul:</strong> cel mult 10 kg de alimente pe lună, plus 6 kg de fructe și legume, primite la vizită{pachet_link}. Vezi <a href="/ghiduri/pachet-penitenciar-ce-ai-voie/">ghidul despre pachet</a>.</li>
<li>Pentru orice informație oficială, sursa corectă este <a href="{anp_home}" rel="noopener">site-ul {e(nume)}</a> sau <a href="https://anp.gov.ro/" rel="noopener">anp.gov.ro</a>.</li></ul>
</section>

{faq_html}

<section class="card"><h2>Alte unități</h2><ul class="unit-list small">{alte}</ul>
<p><a href="/telefonia-in-penitenciare/">Vezi cele {len(units)} unități cu tarife verificate</a></p></section>

{CTA}
</main>
{footer()}</body>
</html>
'''
        paths.append(page(path, body))
    return paths


def index_page():
    units = sorted(T['penitenciare'], key=lambda u: (I['unitati'][u['id']]['judet'], NUME[u['id']]))
    rows = ''.join(
        f'<tr><th scope="row"><a href="/{slug(u["id"])}/">{e(NUME[u["id"]])}</a>{"*" if u.get("sursa") else ""}</th><td>{e(I["unitati"][u["id"]]["judet"])}</td>'
        f'<td>{lei(u["calcul"]["fix"])}</td><td>{lei(u["calcul"]["mobil"])}</td></tr>' for u in units)
    path = '/telefonia-in-penitenciare/'
    crumb_html, crumb_s = crumbs([('/', 'Acasă'), (None, 'Tarife pe penitenciare')])
    item_list = {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': f'{SITE}/{slug(u["id"])}/', 'name': NUME[u['id']]} for i, u in enumerate(units)]}
    faq_html, faq_s = faq_block([
        ('De ce costă mai puțin apelul către un număr fix?', 'Operatorii din penitenciare au tarife diferite pentru fix și pentru mobil. Către mobil, minutul costă de obicei de 2–5 ori mai mult. Tarifele exacte pe fiecare unitate sunt în tabelul de mai sus.'),
        ('De unde sunt tarifele?', f'Din {SURSA_TARIFE} (tarife cu TVA, către rețele din România). Le actualizăm când ANP comunică modificări. Excepție: Penitenciarul Arad, care lipsește din anexa ANP; tariful lui ne-a fost comunicat de o familie.'),
        ('Pot primi apelurile pe mobil dacă am număr fix?', 'Da. Cu ZdupCall numărul este fix, dar apelurile sună în aplicația de pe telefonul tău, oriunde ai fi.'),
    ])
    body = head('Tarife apeluri din penitenciare 2026: fix vs mobil, toate unitățile | ZdupCall',
                f'Tarifele pentru apeluri din {len(units)} de penitenciare și centre din România: cât costă minutul către fix și către mobil, cu date de contact pentru fiecare unitate.',
                path, [ORG, crumb_s, item_list, faq_s]) + f'''<main>
{crumb_html}
<div class="hero"><h1>Tarife pentru apeluri din penitenciare</h1><p>Cât costă un minut de la fiecare penitenciar, centru de detenție și centru educativ din România, către fix și către mobil. Alege unitatea ca să vezi și datele de contact, programarea vizitelor și cât poți economisi.</p><a class="button" href="/#calculator">Deschide calculatorul</a></div>
<section class="card"><h2>{len(units)} unități cu tarife verificate</h2>
<p class="note">Lista cuprinde unitățile din Anexa 1 a răspunsului ANP pentru care tarifele sunt confirmate. Nu sunt incluse deocamdată Centrul de Detenție Craiova-Pelendava (tarif neconfirmat) și Școala din Târgu Ocna. Le adăugăm când avem tarifele oficiale. Penitenciarul Arad lipsește din anexa ANP; tariful lui (marcat *) ne-a fost comunicat de o familie și îl confirmăm cu ANP.</p>
<div class="table-wrap" role="region" tabindex="0" aria-label="Lei/minut cu TVA"><table><caption>Lei/minut cu TVA. Sursă: {SURSA_TARIFE} (* Arad: tarif comunicat de o familie). La unitățile cu mai mulți operatori este afișat operatorul folosit în calcul.</caption>
<thead><tr><th scope="col">Unitate</th><th scope="col">Județ</th><th scope="col">Fix</th><th scope="col">Mobil</th></tr></thead><tbody>{rows}</tbody></table></div></section>
{faq_html}
{CTA}
</main>
{footer()}</body>
</html>
'''
    return page(path, body)


# ---------- pagini legale ----------
def legal(path, title, desc, h1, content):
    crumb_html, crumb_s = crumbs([('/', 'Acasă'), (None, h1)])
    body = head(title, desc, path, [ORG, crumb_s]) + f'''<main>
{crumb_html}
<div class="hero"><h1>{h1}</h1><p>Ultima actualizare: {LEGAL_DATA}</p></div>
<section class="card legal">{content}</section>
</main>
{footer()}</body>
</html>
'''
    return page(path, body)


def contact_line():
    wa = ', '.join(f'<a href="{l}">{n}</a> (WhatsApp)' for n, l in zip(F['whatsapp'], F['whatsapp_link']))
    mail = f', e-mail <a href="mailto:{F["email"]}">{F["email"]}</a>' if F.get('email') else ''
    return wa + mail


def legal_pages():
    furn = f'{e(F["denumire"])}, CUI {e(F["cui"])}, {e(F["registru"])}, cu sediul în {e(F["sediu"])}'
    c = contact_line()
    out = []
    out.append(legal('/termeni-si-conditii/', 'Termeni și condiții | ZdupCall', 'Termenii și condițiile serviciului ZdupCall: ce oferim, prețuri, plată, durată, încetare, răspundere și soluționarea reclamațiilor.', 'Termeni și condiții', f'''
<h2>1. Cine suntem</h2><p>Serviciul ZdupCall („Serviciul”) este furnizat de {furn} („Furnizorul”). Contact: {c}.</p>
<h2>2. Ce este Serviciul</h2><p>ZdupCall îți pune la dispoziție un număr de telefon fix (021, 031 sau 0376) și aplicația ZdupCall, prin care primești pe telefonul mobil apelurile făcute către acest număr, inclusiv apelurile persoanelor private de libertate efectuate prin operatorii din unitățile penitenciare. ZdupCall primește apeluri; nu permite apeluri de ieșire.</p>
<p>ZdupCall nu este afiliat Administrației Naționale a Penitenciarelor (ANP) sau vreunei unități. Aprobarea numărului, durata și programul convorbirilor, precum și tarifele plătite de persoana privată de libertate țin exclusiv de unitate și de operatorul acesteia.</p>
<h2>3. Variante, prețuri și plată</h2><ul><li><strong>Fără contract (prepaid)</strong>: {F['pret_prepaid']} lei/lună, plătit în avans pentru fiecare lună. Renunți oricând, pur și simplu nu mai plătești luna următoare.</li><li><strong>Contract pe 12 luni, plată lunară</strong>: {F['pret_luna']} lei/lună.</li><li><strong>Contract pe 12 luni, plată anuală</strong>: {F['pret_an']} lei/an.</li></ul><p>Prețurile includ toate taxele aplicabile. Plata se face în avans, pentru perioada aleasă, prin transfer bancar sau în numerar, cu document de plată. Vom adăuga și alte modalități de plată, care vor fi afișate pe această pagină. Serviciul este activ până la data până la care a fost plătit.</p>
<h2>4. Activare și perioada de test</h2><p>Primele 7 zile sunt de test gratuit, ca să verifici cum funcționează serviciul pe telefonul tău. Activarea este instant: primești numărul fix și un cod QR de activare pentru aplicație. Activarea poate necesita reinstalarea aplicației și scanarea unui cod nou la actualizările majore; te ajutăm pe WhatsApp.</p>
<h2>5. Durată și încetare</h2><p>Varianta prepaid nu are perioadă minimă și nici zile de grație: serviciul durează cât ai plătit. Variantele cu contract au durata de 12 luni. La contractul cu plată lunară poți rezilia oricând, fără penalități: nu mai plătești lunile următoare, iar serviciul rămâne activ până la sfârșitul perioadei deja plătite. La contractul cu plată anuală, serviciul rămâne activ până la sfârșitul anului plătit. Sumele plătite nu se returnează, cu excepția dreptului de retragere de 14 zile (punctul 6). La variantele cu contract ai 7 zile de grație pentru fiecare plată; dacă plata nu se face nici atunci, serviciul se suspendă și se reactivează după plată, pe același număr. Înainte de finalul contractului te anunțăm, iar contractul nu se prelungește fără acordul tău. La încetare, numărul poate fi atribuit altui client după o perioadă de eliberare, iar istoricul tău nu va fi vizibil noului client.</p>
<h2>6. Dreptul de retragere</h2><p>Dacă ai încheiat contractul la distanță, ai dreptul să te retragi în 14 zile, fără motiv. Dacă ai cerut pornirea imediată a serviciului, plătești doar zilele folosite până la retragere. Detalii și formular: <a href="/retragere/">Dreptul de retragere</a>.</p>
<h2>7. Funcționare și limite</h2><p>Serviciul depinde de conexiunea la internet a telefonului tău, de setările telefonului (notificări, economisirea bateriei) și de rețeaua operatorilor. Depunem toate eforturile pentru ca apelurile să sune și să se reconecteze automat, dar nu putem garanta funcționarea în lipsa conexiunii sau în cazul întreruperilor operatorilor terți.</p>
<h2>8. Folosirea corectă</h2><p>Serviciul se folosește doar în scopuri legale și cu respectarea regulilor unităților penitenciare. Ne rezervăm dreptul de a suspenda contul în caz de folosire abuzivă.</p>
<h2>9. Date personale</h2><p>Prelucrăm datele conform <a href="/confidentialitate/">Politicii de confidențialitate</a>.</p>
<h2>10. Reclamații și litigii</h2><p>Ne poți scrie oricând la {c}; răspundem în cel mai scurt timp. Dacă nu ești mulțumit de răspuns, te poți adresa Autorității Naționale pentru Protecția Consumatorilor (<a href="https://anpc.ro/" rel="noopener">anpc.ro</a>) sau poți folosi procedura de soluționare alternativă a litigiilor (SAL) pe <a href="https://reclamatiisal.anpc.ro/" rel="noopener">reclamatiisal.anpc.ro</a>.</p>
<h2>11. Modificări</h2><p>Putem actualiza acești termeni; versiunea în vigoare este cea publicată pe această pagină, cu data ultimei actualizări.</p>'''))
    out.append(legal('/confidentialitate/', 'Politica de confidențialitate (GDPR) | ZdupCall', 'Cum prelucrează ZdupCall datele personale: ce date, de ce, cât timp, cui le transmitem și ce drepturi ai conform GDPR.', 'Politica de confidențialitate', f'''
<h2>Operatorul datelor</h2><p>{furn}. Contact pentru protecția datelor: {c}.</p>
<h2>Ce date prelucrăm</h2><ul>
<li><strong>Date de identificare și contract</strong>: nume, telefon, adresă, datele actului de identitate (doar cât sunt necesare pentru contract și pentru obligațiile legale ale furnizorilor de comunicații), e-mail, istoricul plăților.</li>
<li><strong>Date de trafic</strong>: data, ora, durata și numărul apelant pentru apelurile primite pe numărul tău, necesare pentru furnizarea serviciului, facturare, reclamații și obligații legale.</li>
<li><strong>Date tehnice ale aplicației</strong>: identificatorul pentru notificări (Firebase), modelul telefonului și jurnale tehnice ale apelurilor (fără conținutul convorbirilor), pentru funcționare și depanare.</li>
<li><strong>Conținutul convorbirilor nu este înregistrat</strong> de ZdupCall.</li></ul>
<h2>De ce (temeiuri legale)</h2><ul>
<li>executarea contractului (art. 6 alin. 1 lit. b GDPR): activare, rutarea apelurilor, notificări, suport;</li>
<li>obligații legale (art. 6 alin. 1 lit. c): evidențe contabile, obligațiile furnizorilor de comunicații electronice, răspunsuri către autorități;</li>
<li>interes legitim (art. 6 alin. 1 lit. f): securitatea serviciului, prevenirea fraudei, îmbunătățirea funcționării.</li></ul>
<h2>Cât timp</h2><ul>
<li><strong>Date de contract și plăți</strong>: pe durata contractului, apoi documentele contabile cât cere legea contabilității (în prezent 5 ani pentru majoritatea documentelor).</li>
<li><strong>Date de trafic (istoricul apelurilor)</strong>: pe durata contractului și cel mult 12 luni după încetarea lui, pentru reclamații, dovada serviciului și raportările către ANCOM. Apoi se șterg sau se anonimizează.</li>
<li><strong>Jurnale tehnice ale aplicației</strong>: cel mult 90 de zile.</li>
<li><strong>Cereri de retragere, reclamații și mesaje de suport</strong>: cât durează soluționarea și cel mult 3 ani după, pentru apărarea în caz de litigiu.</li></ul>
<p>După eliberarea numărului, istoricul tău nu mai este afișat noului client.</p>
<h2>Cui transmitem</h2><ul>
<li><strong>Furnizorul numerelor și al rutării apelurilor</strong> (Voxbee), care primește datele de trafic necesare pentru a livra apelurile;</li>
<li><strong>furnizorul serverului</strong> pe care rulează centrala ZdupCall, în Uniunea Europeană;</li>
<li><strong>Google Firebase Cloud Messaging</strong> (Google Ireland), pentru notificările de apel;</li>
<li><strong>WhatsApp</strong> (Meta), când ne scrii pe WhatsApp, inclusiv cererile de retragere trimise așa;</li>
<li><strong>GitHub Pages</strong> (GitHub, Inc.), care găzduiește site-ul și poate păstra adresa IP în jurnalele tehnice;</li>
<li>contabilul și autoritățile, doar când legea o cere.</li></ul>
<p>Furnizorii prelucrează datele în numele nostru sau ca operatori independenți pentru serviciile lor. Nu vindem datele și nu le folosim pentru reclamă.</p>
<h2>Transferuri în afara UE</h2><p>Firebase, WhatsApp și GitHub pot transfera date în SUA. Transferurile se bazează pe cadrul UE–SUA privind confidențialitatea datelor (Data Privacy Framework), la care aceste companii au aderat, și pe clauzele contractuale standard ale Comisiei Europene. Ne poți cere informații despre aceste garanții la {c}.</p>
<h2>Drepturile tale</h2><p>Ai dreptul de acces, rectificare, ștergere (în limitele legii), restricționare, portabilitate și opoziție, precum și dreptul de a-ți retrage consimțământul acolo unde prelucrarea se bazează pe el. Scrie-ne la {c}. Ai dreptul să depui plângere la Autoritatea Națională de Supraveghere a Prelucrării Datelor cu Caracter Personal (<a href="https://www.dataprotection.ro/" rel="noopener">dataprotection.ro</a>).</p>
<h2>Site-ul</h2><p>Site-ul zdupcall.ro nu folosește cookie-uri de urmărire, reclamă sau analiză și nu încarcă resurse de la terți (fonturile sunt găzduite local). Detalii: <a href="/cookies/">Politica de cookie-uri</a>.</p>'''))
    out.append(legal('/cookies/', 'Politica de cookie-uri | ZdupCall', 'zdupcall.ro nu folosește cookie-uri de urmărire, reclamă sau analiză. Află ce se stochează în browser și de ce nu ai nevoie de un banner de consimțământ.', 'Politica de cookie-uri', f'''
<p><strong>Pe scurt: zdupcall.ro nu folosește cookie-uri.</strong> Nu avem Google Analytics, pixeli Facebook, reclame sau alte instrumente de urmărire, iar fonturile și imaginile sunt găzduite pe propriul domeniu, fără cereri către terți.</p>
<h2>Ce se poate stoca în browser</h2><p>Calculatorul de economii rulează doar în pagina ta; nu salvează date și nu trimite nimic către noi. Găzduirea site-ului (GitHub Pages) poate păstra temporar adresa IP în jurnalele tehnice, pentru securitate, fără cookie-uri.</p>
<h2>Linkuri externe</h2><p>Când apeși un link către WhatsApp, ANP, ANPC sau alte site-uri, acestea au propriile politici de cookie-uri.</p>
<h2>Dacă se schimbă ceva</h2><p>Dacă vom adăuga vreodată cookie-uri care nu sunt strict necesare, îți vom cere acordul înainte, printr-un banner cu opțiunile „Accept” și „Refuz” la fel de vizibile, și vom actualiza această pagină.</p>
<p>Întrebări: {c}.</p>'''))
    out.append(legal('/retragere/', 'Dreptul de retragere și formular | ZdupCall', 'Cum te retragi din contractul ZdupCall în 14 zile: pașii, formularul de retragere și cum primești confirmarea.', 'Dreptul de retragere', f'''
<p>Dacă ai încheiat contractul ZdupCall la distanță (online, telefonic sau pe WhatsApp), ai dreptul să te retragi în <strong>14 zile</strong> de la încheierea contractului, fără să explici motivul (OUG nr. 34/2014).</p>
<h2>Cum te retragi</h2><ol>
<li>Trimite-ne cererea: pe WhatsApp (formularul de mai jos), pe e-mail sau prin poștă. Poți folosi și modelul de la finalul paginii.</li>
<li>Îți confirmăm în scris primirea cererii, pe același canal (WhatsApp sau e-mail), cu data și ora la care am primit-o.</li>
<li>Îți returnăm banii în cel mult 14 zile de la primirea cererii, prin transfer bancar în contul indicat de tine sau, dacă ai plătit în numerar, în numerar ori prin transfer, cum preferi.</li></ol>
<h2>Pornirea imediată a serviciului</h2><p>Numărul și aplicația se activează imediat, la cererea ta expresă. La activare îți cerem confirmarea scrisă (pe WhatsApp sau pe contract) că vrei pornirea imediată și că știi că, dacă te retragi în cele 14 zile, plătești contravaloarea zilelor deja folosite, proporțional cu prețul variantei alese. Restul sumei îți este returnat.</p>
<p>După expirarea celor 14 zile nu se mai returnează sume plătite.</p>
<form class="retragere" id="retragere" action="{F['whatsapp_link'][0]}" method="get">
<label for="r-text">Cererea de retragere (completează datele tale în text)</label>
<textarea id="r-text" name="text" rows="8" required>Cerere de retragere din contractul ZdupCall (art. 9 din OUG nr. 34/2014).
Nume și prenume: 
Telefon de contact: 
Numărul ZdupCall (021... sau 031...): 
Data încheierii contractului: </textarea>
<button class="button" type="submit">Trimite cererea pe WhatsApp</button>
<p class="note">Butonul deschide WhatsApp cu textul de mai sus; apasă „Trimite” în WhatsApp. Nu salvăm nimic pe site.</p>
</form>
<p>Poți trimite aceeași cerere și pe e-mail: <a href="mailto:{F['email']}?subject=Cerere%20de%20retragere%20ZdupCall">{F['email']}</a>, sau prin poștă la adresa: {e(F['sediu'])}.</p>
<h2>Model de formular (pe hârtie sau e-mail)</h2>
<p>Către {furn}: Vă informez prin prezenta cu privire la retragerea mea din contractul de prestare a serviciului ZdupCall, încheiat la data de ………, numărul ZdupCall ………. Nume: ………. Telefon: ………. Data: ………. Semnătura (doar pe hârtie).</p>
<p>Ne poți trimite cererea și direct la {c}.</p>'''))
    return out


def reviews_page():
    path = '/recenzii/'
    crumb_html, crumb_s = crumbs([('/', 'Acasă'), (None, 'Recenzii')])
    body = head('Recenzii ZdupCall de la familii reale', 'Ce spun familiile care folosesc ZdupCall pentru apelurile din penitenciar. Doar recenzii reale, publicate cu acordul lor.',
                path, [ORG, crumb_s]) + f'''<main>
{crumb_html}
<div class="hero"><h1>Recenzii de la familii</h1><p>Aici publicăm doar recenzii reale, de la familii care folosesc ZdupCall, cu acordul lor. Nu inventăm și nu cumpărăm recenzii.</p></div>
<section class="card"><h2>Lasă o recenzie</h2>
<p>Folosești ZdupCall? Spune-ne în două-trei propoziții cum te-a ajutat: dacă suni mai des, cât economisești, cum merge aplicația. Îți publicăm recenzia doar cu acordul tău, cu prenumele și inițiala, sau anonim.</p>
<p><a class="button" href="{F['whatsapp_link'][0]}?text={'Recenzie%20ZdupCall%3A%20'}">Trimite recenzia pe WhatsApp</a></p></section>
<section class="card"><h2>Recenziile publicate</h2><p>Primele recenzii vor apărea aici în curând.</p></section>
{CTA}
</main>
{footer()}</body>
</html>
'''
    return page(path, body)


def vs_page():
    path = '/zdupcall-vs-zadarma/'
    crumb_html, crumb_s = crumbs([('/', 'Acasă'), (None, 'ZdupCall vs Zadarma')])
    rows = [
        ('Pentru cine este', 'Familiile persoanelor private de libertate', 'Firme și persoane care vor un număr virtual general (call center, PBX, redirecționare)'),
        ('Număr fix românesc', 'Da, 021, 031 sau 0376 (București)', 'Da, numere din mai multe județe; de la circa 2 USD/lună pentru unele zone (ex. Mehedinți)'),
        ('Preț', f'{F["pret_prepaid"]} lei/lună fără contract sau de la {F["pret_an_pe_luna"]} lei/lună cu contract pe 12 luni, totul inclus', 'Abonament lunar pe număr, afișat în USD cu taxe incluse'),
        ('Apeluri primite', 'Incluse', 'Gratuite pentru numerele virtuale, potrivit Zadarma'),
        ('Activare', 'Te ajutăm noi, pe WhatsApp, în limba română; primești cod QR', 'Cont online, adresă în zona numărului, verificare a datelor, configurare SIP/PBX făcută de tine'),
        ('Aplicație', 'ZdupCall, făcută pentru apelurile de la penitenciar; poate suna și pe silențios, cu acces la „Nu deranja”', 'Aplicații Zadarma pentru iOS, Android, macOS și Windows, cu multe funcții de business'),
        ('Din străinătate', 'Da, apelurile sună în aplicație oriunde în lume, prin internet', 'Da, prin aplicație sau redirecționare, cu configurarea făcută de tine'),
        ('Dacă pică internetul', 'Aplicația încearcă reconectarea apelului; o conferință în curs se închide', 'Depinde de configurarea ta (redirecționare, PBX)'),
        ('Mai multe apeluri deodată', 'Apel în așteptare și conferință, în versiunea aplicației din 30 noiembrie 2026', '2 canale de intrare pe număr, potrivit Zadarma'),
        ('Suport', 'Om real, pe WhatsApp, care cunoaște regulile apelurilor din penitenciar', 'Suportul general al Zadarma, pentru clienți business'),
    ]
    tbl = ''.join(f'<tr><th scope="row">{e(a)}</th><td class="zd" data-label="ZdupCall">{e(b)}</td><td data-label="Zadarma">{e(c)}</td></tr>' for a, b, c in rows)
    faq_html, faq_s = faq_block([
        ('Pot folosi Zadarma pentru apelurile din penitenciar?', 'Tehnic, da: orice număr fix românesc poate primi apeluri. Diferența este că la Zadarma configurezi totul singur, iar aplicația nu este gândită pentru apelurile din penitenciar (reconectare, sunat pe silențios, ajutor la trecerea numărului pe listă).'),
        ('Care este mai ieftin?', 'Numărul Zadarma poate costa mai puțin pe lună, dar trebuie să-l configurezi și să-l întreții singur. ZdupCall costă de la ' + F['pret_an_pe_luna'] + ' lei/lună (contract anual) sau ' + F['pret_prepaid'] + ' lei/lună fără contract, cu tot cu activare, aplicație și suport. Economia mare vine oricum din tariful penitenciarului către fix, nu din abonament.'),
        ('Prețurile Zadarma sunt actuale?', f'Le-am preluat de pe zadarma.com la {ZADARMA_VERIFICAT}. Verifică prețul curent pe site-ul lor înainte să decizi.'),
    ])
    body = head('ZdupCall vs Zadarma: ce număr fix alegi pentru apelurile din penitenciar',
                'Comparație ZdupCall și Zadarma pentru familiile care primesc apeluri din penitenciar: preț, activare, aplicație, reconectare, suport în limba română.',
                path, [ORG, crumb_s, faq_s]) + f"""<main>
{crumb_html}
<div class="hero"><h1>ZdupCall vs Zadarma</h1><p>Ambele îți dau un număr fix românesc. Zadarma este un furnizor internațional de numere virtuale pentru firme; ZdupCall este primul serviciu din România creat special pentru familiile persoanelor private de libertate. Iată diferențele, cinstit.</p></div>
<section class="card"><h2>Comparație</h2>
<div class="table-wrap cmp-wrap" role="region" tabindex="0" aria-label="Comparație ZdupCall și Zadarma"><table class="cmp"><caption>Informații Zadarma preluate de pe zadarma.com la {ZADARMA_VERIFICAT}; pot fi modificate de furnizor.</caption>
<thead><tr><th scope="col">Criteriu</th><th scope="col">ZdupCall</th><th scope="col">Zadarma</th></tr></thead><tbody>{tbl}</tbody></table></div></section>
<section class="card"><h2>Când e mai bună fiecare variantă</h2>
<ul><li><strong>Alege Zadarma</strong> dacă te pricepi la telefonie VoIP, vrei un număr pentru firmă, PBX sau mai multe linii, și nu ai nevoie de ajutor la configurare.</li>
<li><strong>Alege ZdupCall</strong> dacă vrei un serviciu gata configurat pentru apelurile de la persoana dragă, cu cineva care îți răspunde pe WhatsApp în română.</li></ul>
<p>Oricare ai alege, economia vine din diferența de tarif a penitenciarului: vezi <a href="/telefonia-in-penitenciare/">tarifele pe fiecare unitate</a>.</p></section>
{faq_html}
{CTA}
<p class="note">Zadarma este marcă a proprietarului ei. ZdupCall nu este afiliat Zadarma. Surse: <a href="https://zadarma.com/en/tariffs/numbers/romania/mehedinti" rel="nofollow noopener">zadarma.com — numere România</a>, <a href="https://zadarma.com/en/services/numbers/" rel="nofollow noopener">zadarma.com — avantaje numere virtuale</a>.</p>
</main>
{footer()}</body>
</html>
"""
    return page(path, body)


def legal_strip():
    return f"""<!-- legal:start -->
<aside class="legal-strip" aria-label="Informații legale" style="max-width:1160px;margin:0 auto;padding:0 24px 40px;font-size:14px;color:#4E5F56">
<p><a href="/termeni-si-conditii/">Termeni și condiții</a> · <a href="/confidentialitate/">Confidențialitate</a> · <a href="/cookies/">Cookie-uri</a> · <a href="/retragere/">Dreptul de retragere</a> · <a href="/recenzii/">Recenzii</a> · <a href="/zdupcall-vs-zadarma/">ZdupCall vs Zadarma</a> · <a href="/ghid-instalare/">Ghid de instalare</a></p>
<p style="display:flex;align-items:center;gap:16px;flex-wrap:wrap"><a href="https://reclamatiisal.anpc.ro/" rel="nofollow noopener" target="_blank"><img src="/assets/img/anpc-sal.png" width="250" height="50" style="object-fit:contain;object-position:left center;max-width:100%" alt="ANPC — Soluționarea alternativă a litigiilor (SAL)"></a> <a href="https://anpc.ro/" rel="nofollow noopener" target="_blank">ANPC</a></p>
<p>Furnizor: {e(F['denumire'])} · CUI {e(F['cui'])} · {e(F['registru'])} · {e(F['sediu'])} · E-mail: <a href="mailto:{F['email']}">{F['email']}</a>. ZdupCall nu este afiliat Administrației Naționale a Penitenciarelor (ANP) sau vreunei unități penitenciare.</p>
</aside>
<!-- legal:end -->"""


def patch_manual():
    import re
    gf = re.compile(r'<link rel="preconnect" href="https://fonts\.googleapis\.com">\s*<link rel="stylesheet" href="https://fonts\.googleapis\.com/[^"]*">')
    for f in ('index.html', 'descarca/index.html', 'ghid-instalare/index.html'):
        fp = os.path.join(ROOT, f)
        s = open(fp, encoding='utf-8').read()
        s = gf.sub('<link rel="stylesheet" href="/assets/fonts.css">', s)
        s = re.sub(r'\n?<!-- legal:start -->.*?<!-- legal:end -->', '', s, flags=re.S)
        s = s.replace('</body>', legal_strip() + '\n</body>', 1)
        s = re.sub(r'\n?<!-- menu:start -->.*?<!-- menu:end -->', '', s, flags=re.S)
        if '/assets/menu.css' not in s:
            s = s.replace('</head>', '<link rel="stylesheet" href="/assets/menu.css">\n<script src="/assets/menu.js"></script>\n</head>', 1)
        if f == 'index.html':
            s = s.replace('<a class="hdr-btn"', menu('/', skip_home=True) + '\n<a class="hdr-btn"', 1)
        else:
            cur = '/' + f.split('/')[0] + '/'
            s = re.sub(r'(<header[^>]*>.*?</a>)\s*(<nav aria-label="Navigare">.*?</nav>)?\s*</header>', lambda m: m.group(1) + menu(cur) + '</header>', s, count=1, flags=re.S)
        open(fp, 'w', encoding='utf-8').write(s)


SITE_CSS = '''/* elemente comune pentru paginile generate */
.cmp th,.cmp td{white-space:normal;vertical-align:top}.cmp td.zd{background:#eef6f1}
@media(max-width:700px){.cmp-wrap{overflow:visible}.cmp thead{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.cmp,.cmp tbody,.cmp tr,.cmp th,.cmp td,.cmp caption{display:block;width:auto}
.cmp caption{margin-bottom:.75rem;text-align:left}
.cmp tr{background:#fff;border:1px solid #e3ddcf;border-radius:16px;padding:14px 16px;margin-bottom:12px}
.cmp th[scope=row]{font-family:'Fraunces',Georgia,serif;font-size:1.15rem;color:#0b3d26;padding:0 0 10px;border:0}
.cmp td{padding:10px 12px;border:0;border-radius:10px;line-height:1.45}
.cmp td::before{content:attr(data-label);display:block;font-weight:800;font-size:.78rem;letter-spacing:.05em;text-transform:uppercase;margin-bottom:2px;color:#0f6b3e}
.cmp td+td{margin-top:6px;background:#f6f3ec}.cmp td+td::before{color:#5b4a26}}

header.zhead{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap}
.crumbs{font-size:.9rem;color:#40584b;margin-bottom:.5rem}.crumbs a{color:#40584b}
.note{font-size:.92rem;color:#40584b}
.contact{display:grid;grid-template-columns:max-content 1fr;gap:.35rem 1rem;margin:0}.contact dt{font-weight:800;color:#0b3d26}.contact dd{margin:0}
@media(max-width:560px){.contact{grid-template-columns:1fr}.contact dd{margin-bottom:.4rem}}
.button.ghost{background:#fff;color:#0f6b3e;border:2px solid #0f6b3e;margin-left:.5rem}
.cta{background:#0b3d26;color:#f4efe2;border:0}.cta h2{color:#f2b544}.cta a.button{background:#f2b544;color:#2a1a02}.cta a.button.ghost{background:transparent;color:#f4efe2;border-color:#f4efe2}
.unit-list.small a{font-weight:700}.unit-list span{display:block;font-weight:500;font-size:.9rem;color:#40584b}
.legal h2{font-size:1.35rem;margin-top:1.5rem}.retragere button{font:inherit;font-weight:800;cursor:pointer}.retragere{display:grid;gap:.4rem;max-width:30rem;margin:1rem 0}.retragere textarea,.retragere input{padding:.6rem;border:1px solid #c9c9bd;border-radius:.6rem;font:inherit}
.anpc{display:flex;align-items:center;gap:1rem;flex-wrap:wrap}.anpc img{width:250px;height:50px;max-width:100%;object-fit:contain;object-position:left center}
.table-wrap{overflow-x:auto;max-width:100%}.table-wrap:focus-visible{outline:3px solid #0f6b3e;outline-offset:2px}td,thead th{white-space:nowrap}
'''


def write_static(paths):
    open(os.path.join(ROOT, 'assets/site.css'), 'w', encoding='utf-8').write(SITE_CSS)
    allp = ['/', '/descarca/', '/ghid-instalare/', '/zdupcall-vs-zadarma/'] + paths
    seen = []
    for p in allp:
        if p not in seen and os.path.exists(os.path.join(ROOT, p.strip('/'), 'index.html') if p != '/' else os.path.join(ROOT, 'index.html')):
            seen.append(p)
    import hashlib
    lm_path = os.path.join(ROOT, 'tools/lastmod.json')
    lm = json.load(open(lm_path)) if os.path.exists(lm_path) else {}
    def lastmod(p):
        f = os.path.join(ROOT, p.strip('/'), 'index.html') if p != '/' else os.path.join(ROOT, 'index.html')
        h = hashlib.sha256(open(f, 'rb').read()).hexdigest()[:16]
        if lm.get(p, {}).get('hash') != h:
            lm[p] = {'hash': h, 'data': AZI}
        return lm[p]['data']
    pri = {'/': '1.0', '/telefonia-in-penitenciare/': '0.9', '/descarca/': '0.8', '/zdupcall-vs-zadarma/': '0.8'}
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
        f'  <url><loc>{SITE}{p}</loc><lastmod>{lastmod(p)}</lastmod><priority>{pri.get(p, "0.5" if p in ("/termeni-si-conditii/", "/confidentialitate/", "/cookies/", "/retragere/") else "0.7")}</priority></url>\n' for p in seen) + '</urlset>\n'
    open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(sm)
    json.dump(lm, open(lm_path, 'w'), indent=1, sort_keys=True)
    bots = ['Googlebot', 'Bingbot', 'GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-User', 'Claude-SearchBot', 'PerplexityBot', 'Perplexity-User', 'Google-Extended', 'Applebot', 'Applebot-Extended', 'DuckDuckBot', 'YandexBot', 'CCBot']
    rb = '# zdupcall.ro — motoarele de cautare si asistentii AI sunt bineveniti\n' + ''.join(f'User-agent: {b}\nAllow: /\n\n' for b in bots) + 'User-agent: *\nAllow: /\n\n' + f'Sitemap: {SITE}/sitemap.xml\n'
    open(os.path.join(ROOT, 'robots.txt'), 'w', encoding='utf-8').write(rb)
    units = sorted(T['penitenciare'], key=lambda u: NUME[u['id']])
    llms = f'''# ZdupCall

> ZdupCall este primul serviciu din România creat special pentru familiile persoanelor private de libertate: un număr fix 021, 031 sau 0376 pe care primești apelurile din penitenciar direct pe mobil. Serviciul oferă familiilor un număr de telefon fix (021, 031 sau 0376) pe care primesc, pe telefonul mobil, apelurile din penitenciar. Apelurile către fix costă mult mai puțin decât cele către mobil (tarife ANP 2026). Apelurile se primesc în aplicație oriunde în lume, prin internet. Abonament: {F['pret_prepaid']} lei/lună fără contract (prepaid), sau cu contract pe 12 luni {F['pret_luna']} lei/lună ori {F['pret_an']} lei/an. Furnizor: {F['denumire']}, CUI {F['cui']}. ZdupCall nu este afiliat ANP.

## Pagini principale
- [Acasă]({SITE}/): ce este ZdupCall, prețuri, calculator de economii, întrebări frecvente
- [Tarife pe penitenciare]({SITE}/telefonia-in-penitenciare/): tariful pe minut către fix și mobil pentru {len(units)} unități (tarife ANP; Arad comunicat de o familie)
- [Ghid de instalare]({SITE}/ghid-instalare/): instalarea aplicației Android, activarea cu cod QR, setări
- [Descarcă aplicația]({SITE}/descarca/)
- [ZdupCall vs Zadarma]({SITE}/zdupcall-vs-zadarma/): comparație cu un serviciu general de numere virtuale
- [Ghiduri pentru familii]({SITE}/ghiduri/): telefon, tarife, vizite, pachet, comunicare online, apeluri din străinătate
- [Recenzii]({SITE}/recenzii/)
- [Termeni]({SITE}/termeni-si-conditii/), [Confidențialitate]({SITE}/confidentialitate/), [Retragere]({SITE}/retragere/)

## Ghiduri
''' + ''.join(f'- [{t}]({SITE}/ghiduri/{s}/)\n' for s, t in __import__('ghiduri').GHIDURI) + f'''
## Tarife și contact pe unități
''' + ''.join(f'- [{NUME[u["id"]]}]({SITE}/{slug(u["id"])}/): fix {lei(u["calcul"]["fix"])} lei/min, mobil {lei(u["calcul"]["mobil"])} lei/min\n' for u in units) + f'''
## Sursa tarifelor
{SURSA_TARIFE}. Datele de contact ale unităților provin de pe paginile oficiale anp.gov.ro (verificate {I['verificat']}).
'''
    open(os.path.join(ROOT, 'llms.txt'), 'w', encoding='utf-8').write(llms)
    open(os.path.join(ROOT, f'{INDEXNOW_KEY}.txt'), 'w').write(INDEXNOW_KEY)
    return seen


if __name__ == '__main__':
    ps = unit_pages()
    ps.append(index_page())
    ps += legal_pages()
    ps.append(reviews_page())
    ps.append(vs_page())
    import ghiduri
    ps += ghiduri.build(sys.modules[__name__])
    patch_manual()
    seen = write_static(ps)
    print(f'{len(ps)} pagini generate; sitemap cu {len(seen)} adrese')
