"""Ghiduri SEO pentru familii. Apelat din genereaza.py: ghiduri.build(G), unde G este modulul genereaza.

Surse folosite (verificate 29.11.2026):
- HG nr. 157/2016 (Regulamentul de aplicare a Legii nr. 254/2013): art. 133 (telefon), art. 134 (comunicari on-line),
  art. 138-142 (vizite), art. 148-150 (pachete, bani, medicamente), Anexa 3 (bunuri interzise)
- anp.gov.ro: pagina „Anunt programare vizita” (platforma din 16.02.2026), pagina de programare a Penitenciarului Bucuresti-Rahova
- Tarifele ANP: raspunsul nr. 500322/SC/18.11.2026, Anexa 1 (date/penitenciare-tarife.json)
"""
import collections

HG = 'HG nr. 157/2016 (Regulamentul de aplicare a Legii nr. 254/2013)'
PLATFORMA = '<a href="https://programare-vizita.anp.gov.ro/login" rel="noopener">programare-vizita.anp.gov.ro</a>'
ANUNT = '<a href="https://anp.gov.ro/informatii/108605-2/" rel="noopener">anunțul ANP despre programarea vizitelor</a>'
PETITII = '<a href="https://anp.gov.ro/" rel="noopener">anp.gov.ro</a>'

GHIDURI = [
    ('cum-vorbesti-la-telefon-cu-un-detinut', 'Cum vorbești la telefon cu un deținut'),
    ('lista-numerelor-de-telefon-penitenciar', 'Cum pui un număr pe lista de apeluri'),
    ('cat-costa-o-convorbire-din-penitenciar', 'Cât costă o convorbire din penitenciar'),
    ('paytel-bvfon-telefonie-penitenciare', 'Paytel și BVFON: tarife pe unități'),
    ('pachet-penitenciar-ce-ai-voie', 'Pachetul la penitenciar: ce ai voie'),
    ('vizita-si-comunicare-online-penitenciar', 'Vizita și comunicarea online'),
    ('in-ce-penitenciar-este-o-persoana', 'Cum afli în ce penitenciar este cineva'),
    ('apeluri-penitenciar-din-strainatate', 'Apeluri din penitenciar când ești în străinătate'),
    ('numar-fix-pe-mobil', 'Număr fix 021, 031 sau 0376 pe mobil'),
]


def build(G):
    e, lei, F, T, NUME, slug = G.e, G.lei, G.F, G.T, G.NUME, G.slug
    units = [u for u in T['penitenciare'] if not u.get('sursa')]  # mediile doar din tarifele ANP
    toate = T['penitenciare']
    fix = [u['calcul']['fix'] for u in units]
    mob = [u['calcul']['mobil'] for u in units]
    avg_f, avg_m = sum(fix) / len(fix), sum(mob) / len(mob)
    rat = [m / f for f, m in zip(fix, mob)]
    pl = F['pret_luna']
    tarife = '<a href="/telefonia-in-penitenciare/">tarifele pe fiecare penitenciar</a>'
    G_ = lambda s, t=None: f'<a href="/ghiduri/{s}/">{t or dict(GHIDURI)[s]}</a>'

    def guide(s, title, desc, h1, lead, body, faqs, related):
        path = f'/ghiduri/{s}/'
        crumb_html, crumb_s = G.crumbs([('/', 'Acasă'), ('/ghiduri/', 'Ghiduri'), (None, h1)])
        faq_html, faq_s = G.faq_block(faqs)
        art = {'@type': 'Article', 'headline': h1, 'description': desc, 'inLanguage': 'ro', 'datePublished': '2026-11-29',
               'dateModified': '2026-11-29', 'author': {'@id': G.SITE + '/#org'}, 'publisher': {'@id': G.SITE + '/#org'},
               'mainEntityOfPage': G.SITE + path}
        rel = ''.join(f'<li>{G_(r)}</li>' for r in related)
        html_ = G.head(title, desc, path, [G.ORG, crumb_s, art, faq_s], og_type='article') + f'''<main>
{crumb_html}
<div class="hero"><h1>{h1}</h1><p>{lead}</p><p class="note">Actualizat la 29.11.2026 · ZdupCall nu este afiliat ANP; pentru informații oficiale verifică mereu pe anp.gov.ro.</p></div>
{body}
{faq_html}
<section class="card"><h2>Citește și</h2><ul>{rel}<li><a href="/telefonia-in-penitenciare/">Tarife și contacte pentru toate cele {len(toate)} unități</a></li></ul></section>
{G.CTA}
</main>
{G.footer()}</body>
</html>
'''
        return G.page(path, html_)

    out = []
    # 1 ---------------------------------------------------------------
    out.append(guide('cum-vorbesti-la-telefon-cu-un-detinut',
        'Cum vorbești la telefon cu un deținut: reguli, durată și costuri | ZdupCall',
        'Cum funcționează telefonul în penitenciar: cine poate fi sunat, câte apeluri pe zi, cine plătește și cum primești apelurile mai ieftin pe un număr fix.',
        'Cum vorbești la telefon cu un deținut',
        'În penitenciarele din România, persoana privată de libertate te sună ea pe tine, de la telefoanele din secție, pe banii ei. Tu nu o poți suna. Iată regulile, pe scurt.',
        f'''<section class="card"><h2>Regulile de bază</h2><ul>
<li><strong>Sună doar deținutul.</strong> Convorbirile se fac de la telefoanele instalate în sectorul de deținere, pe cheltuiala deținutului ({HG}, art. 133).</li>
<li><strong>Cel mult 10 persoane.</strong> Deținutul poate vorbi cu cel mult 10 persoane din afara penitenciarului, din țară sau din străinătate. Numele și numerele lor le trece într-o cerere scrisă aprobată de directorul penitenciarului. Vezi {G_('lista-numerelor-de-telefon-penitenciar', 'cum se pune un număr pe listă')}.</li>
<li><strong>Câte apeluri pe zi.</strong> În regimurile deschis, semideschis și închis (și până la stabilirea regimului): 10 apeluri pe zi, cu o durată totală de cel mult 60 de minute. În regimul de maximă siguranță: 3 apeluri pe zi, cel mult 30 de minute în total.</li>
<li><strong>Prin operatorul unității.</strong> Apelurile trec prin operatorul de telefonie al penitenciarului (Paytel sau BVFON), cu tarif diferit pentru fix și pentru mobil. Vezi {G_('paytel-bvfon-telefonie-penitenciare', 'ce operator are fiecare unitate')}.</li></ul></section>
<section class="card"><h2>Cine plătește și cum ajung banii</h2>
<p>Convorbirile se plătesc din banii deținutului. Familia îi poate trimite bani prin mandat poștal sau îi poate depune direct la sectorul de pachet și vizită ({HG}, art. 149). Unele unități primesc și transfer bancar în contul penitenciarului; de exemplu, Penitenciarul București-Rahova publică IBAN-ul și cere să treci la detalii numele, prenumele și CNP-ul sau data nașterii deținutului. Verifică pe pagina unității tale ce variante acceptă.</p></section>
<section class="card"><h2>Cum plătește mai puțin</h2>
<p>Un minut către un număr fix costă în medie {lei(avg_f)} lei, iar către mobil {lei(avg_m)} lei (media celor {len(units)} unități din {G.SURSA_TARIFE}). Cu același buget, persoana dragă vorbește de până la {str(round(max(rat), 1)).replace('.', ',')} ori mai mult dacă sună pe un număr fix. Cu ZdupCall primești un număr fix 021, 031 sau 0376, iar apelul sună în aplicația de pe mobilul tău. Vezi {G_('cat-costa-o-convorbire-din-penitenciar', 'calculul complet')}.</p></section>''',
        [('Pot să sun eu un deținut?', 'Nu. Deținuții sună de la telefoanele din penitenciar; familia nu îi poate apela.'),
         ('Câte minute pe zi poate vorbi un deținut la telefon?', 'În regimurile deschis, semideschis și închis: 10 apeluri pe zi, cel mult 60 de minute în total. În regimul de maximă siguranță: 3 apeluri, cel mult 30 de minute în total (HG 157/2016, art. 133).'),
         ('Pe câte numere poate suna un deținut?', 'Pe numerele a cel mult 10 persoane din afara penitenciarului, aprobate de director pe baza cererii scrise a deținutului.'),
         ('Poate suna un deținut în străinătate?', 'Da, regulamentul permite convorbiri cu persoane din țară și din străinătate. Cu un număr fix românesc 021, 031 sau 0376 de la ZdupCall, apelul e unul național, iar tu răspunzi din aplicație oriunde te afli.')],
        ['lista-numerelor-de-telefon-penitenciar', 'cat-costa-o-convorbire-din-penitenciar', 'apeluri-penitenciar-din-strainatate']))
    # 2 ---------------------------------------------------------------
    out.append(guide('lista-numerelor-de-telefon-penitenciar',
        'Cum pui un număr pe lista de telefon a unui deținut | ZdupCall',
        'Pașii prin care un număr de telefon ajunge pe lista de apeluri a unui deținut: cererea scrisă, aprobarea directorului și ce trebuie să știi când schimbi numărul.',
        'Cum pui un număr pe lista de apeluri a unui deținut',
        'Ca persoana dragă să te poată suna, numărul tău trebuie să fie pe lista ei aprobată. Lista o face deținutul, nu familia.',
        f'''<section class="card"><h2>Pașii</h2><ol>
<li><strong>Îi dai numărul.</strong> Îi spui persoanei dragi, la vizită, prin scrisoare sau la telefon, numărul pe care vrei să te sune. Dacă vrei să plătească mai puțin, dă-i un număr fix (vezi {G_('numar-fix-pe-mobil', 'număr fix pe mobil')}).</li>
<li><strong>Deținutul face cererea scrisă.</strong> Trece în cerere numele și numărul persoanelor cu care vrea să vorbească, cel mult 10.</li>
<li><strong>Directorul aprobă cererea.</strong> Cererea se supune aprobării directorului penitenciarului ({HG}, art. 133 alin. 2).</li>
<li><strong>După aprobare, te poate suna.</strong> Durata până la aprobare diferă de la unitate la unitate; personalul secției poate spune cât durează.</li></ol></section>
<section class="card"><h2>Bine de știut</h2><ul>
<li>Lista este a deținutului: familia nu o poate modifica direct. Dacă schimbi numărul, anunță-l ca să facă o cerere nouă.</li>
<li>Pe listă pot fi membri de familie și alte persoane, plus avocatul, notarul, executorul judecătoresc, mediatorul sau alte persoane cu atribuții oficiale.</li>
<li>Numărul ZdupCall este un număr fix obișnuit (021, 031 sau 0376), deci se declară la fel ca orice telefon fix de acasă.</li></ul></section>''',
        [('Cine face lista de numere a deținutului?', 'Deținutul, printr-o cerere scrisă cu numele și numerele persoanelor, aprobată de directorul penitenciarului.'),
         ('Câte numere pot fi pe listă?', 'Numerele a cel mult 10 persoane din afara penitenciarului (HG 157/2016, art. 133).'),
         ('Pot schimba numărul de pe listă?', 'Da, dar schimbarea o cere tot deținutul, printr-o cerere nouă. Anunță-l când îți schimbi numărul.'),
         ('Se acceptă un număr fix virtual pe listă?', 'Numărul ZdupCall este un număr fix (021, 031 sau 0376), care se declară ca orice telefon fix. Aprobarea fiecărui număr ține de directorul unității.')],
        ['cum-vorbesti-la-telefon-cu-un-detinut', 'numar-fix-pe-mobil', 'vizita-si-comunicare-online-penitenciar']))
    # 3 ---------------------------------------------------------------
    rows = ''.join(f'<tr><th scope="row">{m} min/zi</th><td>{lei(m * 30 * avg_m)} lei</td><td>{lei(m * 30 * avg_f)} lei</td><td>{lei(m * 30 * (avg_m - avg_f))} lei</td></tr>' for m in (10, 20, 30, 60))
    cheap = sorted(units, key=lambda u: u['calcul']['fix'])[:5]
    exp = sorted(units, key=lambda u: -u['calcul']['mobil'])[:5]
    li = lambda L, k: ''.join(f'<li><a href="/{slug(u["id"])}/">{e(NUME[u["id"]])}</a>: fix {lei(u["calcul"]["fix"])} · mobil {lei(u["calcul"]["mobil"])} lei/min</li>' for u in L)
    out.append(guide('cat-costa-o-convorbire-din-penitenciar',
        'Cât costă o convorbire din penitenciar în 2026: fix vs mobil | ZdupCall',
        f'Un minut din penitenciar costă între {lei(min(fix))} și {lei(max(fix))} lei către fix și între {lei(min(mob))} și {lei(max(mob))} lei către mobil. Vezi media, costul pe lună și cum plătești mai puțin.',
        'Cât costă o convorbire din penitenciar',
        f'Tarifele diferă de la o unitate la alta și de la fix la mobil. Pe scurt: către fix minutul costă între {lei(min(fix))} și {lei(max(fix))} lei, iar către mobil între {lei(min(mob))} și {lei(max(mob))} lei.',
        f'''<section class="card"><h2>Tarifele pe scurt</h2><ul>
<li>Media către fix: <strong>{lei(avg_f)} lei/minut</strong>; media către mobil: <strong>{lei(avg_m)} lei/minut</strong>.</li>
<li>Către mobil, minutul costă de {str(round(min(rat), 1)).replace('.', ',')} până la {str(round(max(rat), 1)).replace('.', ',')} ori mai mult decât către fix, în funcție de unitate.</li>
<li>Sursa: {G.SURSA_TARIFE}. Tarifele includ TVA și sunt pentru rețele din România.</li></ul>
<p>Tariful exact pentru unitatea ta îl găsești în {tarife}.</p></section>
<section class="card"><h2>Cât costă pe lună (30 de zile, la tarifele medii)</h2>
<div class="table-wrap" role="region" tabindex="0" aria-label="Cost lunar mediu"><table><caption>Media celor {len(units)} unități. Abonamentul ZdupCall începe de la {F['pret_an_pe_luna']} lei/lună.</caption>
<thead><tr><th scope="col">Cât vorbiți</th><th scope="col">Către mobil</th><th scope="col">Către fix</th><th scope="col">Diferența</th></tr></thead><tbody>{rows}</tbody></table></div></section>
<section class="card"><h2>Cele mai mici tarife către fix</h2><ul>{li(cheap, 'fix')}</ul>
<h2>Cele mai mari tarife către mobil</h2><ul>{li(exp, 'mobil')}</ul></section>''',
        [('Cât costă un minut de la penitenciar către mobil?', f'Între {lei(min(mob))} și {lei(max(mob))} lei, în funcție de unitate; media este {lei(avg_m)} lei/minut.'),
         ('Cât costă un minut de la penitenciar către fix?', f'Între {lei(min(fix))} și {lei(max(fix))} lei; media este {lei(avg_f)} lei/minut.'),
         ('Cine plătește convorbirile?', 'Deținutul, din banii din contul lui de la penitenciar. Familia îi poate trimite bani prin mandat poștal sau îi poate depune la vizită.'),
         ('Cum plătește mai puțin la telefon?', 'Sunând pe un număr fix în loc de mobil. Cu ZdupCall primești un număr fix 021, 031 sau 0376, iar apelul îl răspunzi pe mobil, din aplicație.')],
        ['paytel-bvfon-telefonie-penitenciare', 'numar-fix-pe-mobil', 'cum-vorbesti-la-telefon-cu-un-detinut']))
    # 4 ---------------------------------------------------------------
    by = collections.defaultdict(list)
    for u in units:
        for o in u['operatori']:
            by[o['operator']].append((u, o))
    secs = ''
    for op in sorted(by, key=lambda k: -len(by[k])):
        L = sorted(by[op], key=lambda x: NUME[x[0]['id']])
        r = ''.join(f'<tr><th scope="row"><a href="/{slug(u["id"])}/">{e(NUME[u["id"]])}</a></th><td>{lei(o["fix"])}</td><td>{lei(o["mobil"])}</td></tr>' for u, o in L)
        secs += f'''<section class="card"><h2>{e(op)} ({len(L)} {"unitate" if len(L) == 1 else "unități"})</h2>
<div class="table-wrap" role="region" tabindex="0" aria-label="Unități {e(op)}"><table><caption>Lei/minut cu TVA. Sursă: {G.SURSA_TARIFE}.</caption>
<thead><tr><th scope="col">Unitate</th><th scope="col">Fix</th><th scope="col">Mobil</th></tr></thead><tbody>{r}</tbody></table></div></section>'''
    multi = sum(1 for u in units if len(u['operatori']) > 1)
    out.append(guide('paytel-bvfon-telefonie-penitenciare',
        'Paytel și BVFON în penitenciare: tarife pe fiecare unitate | ZdupCall',
        'Ce operator de telefonie are fiecare penitenciar (Paytel, BVFON) și cât costă minutul către fix și mobil, după tarifele ANP 2026.',
        'Paytel și BVFON: telefonia din penitenciare',
        f'Convorbirile din penitenciare trec prin operatori selectați de ANP. În lista ANP apar Paytel (cu mai multe zone) și BVFON. La {multi} unități lucrează doi operatori.',
        f'''<section class="card"><h2>Ce trebuie să știi</h2><ul>
<li>Operatorii sunt aleși printr-o procedură stabilită prin decizie a directorului general al ANP ({HG}, art. 133 alin. 4).</li>
<li>Fiecare operator are tarif separat pentru fix și pentru mobil; diferența ajunge la de câteva ori.</li>
<li>Nu poți alege tu operatorul. Poți alege însă ce număr dai: un număr fix este mai ieftin de apelat la toți operatorii.</li></ul></section>
{secs}''',
        [('Ce operator de telefonie are penitenciarul?', 'Depinde de unitate: Paytel (inclusiv zonele Est, Vest, Centru, Sud) sau BVFON; la unele unități lucrează amândoi. Tabelele de pe această pagină arată operatorul fiecărei unități.'),
         ('Paytel sau BVFON este mai ieftin?', 'Depinde de unitate și de tipul numărului. La toți operatorii, apelul către un număr fix costă mult mai puțin decât către mobil.'),
         ('De unde sunt tarifele?', f'Din {G.SURSA_TARIFE}.')],
        ['cat-costa-o-convorbire-din-penitenciar', 'cum-vorbesti-la-telefon-cu-un-detinut', 'numar-fix-pe-mobil']))
    # 5 ---------------------------------------------------------------
    out.append(guide('pachet-penitenciar-ce-ai-voie',
        'Pachet la penitenciar: ce ai voie să trimiți, greutate și reguli | ZdupCall',
        'Cât poate cântări pachetul lunar la penitenciar, ce alimente nu sunt permise, cum se trimit bani și medicamente, după HG 157/2016 și regulile unităților.',
        'Pachetul la penitenciar: ce ai voie să aduci',
        'Regulile de bază sunt aceleași în toate penitenciarele, dar fiecare unitate poate avea reguli în plus. Verifică mereu și pagina unității tale.',
        f'''<section class="card"><h2>Pachetul lunar</h2><ul>
<li><strong>Greutate:</strong> un pachet pe lună cu alimente de cel mult 10 kg, plus cel mult 6 kg de fructe și legume ({HG}, art. 148 alin. 4).</li>
<li><strong>Când:</strong> pachetul și bunurile permise se primesc cu ocazia vizitelor. Programează vizita din timp: vezi {G_('vizita-si-comunicare-online-penitenciar', 'programarea vizitei')}.</li>
<li><strong>Control:</strong> tot ce aduci se verifică în prezența deținutului.</li></ul></section>
<section class="card"><h2>Ce nu ai voie</h2><ul>
<li>alimente care trebuie încălzite, coapte sau fierte ca să fie consumate;</li>
<li>lămâi și produse derivate din ele;</li>
<li>bunurile din Anexa 3 a regulamentului: aerosoli, obiecte tăietoare, materiale pirotehnice, aparate foto și video, aparate electrice neautorizate, bani în numerar, magneți, energizante și anabolizante, accesorii pentru telefoane și altele;</li>
<li>obiecte din metale sau pietre prețioase.</li></ul>
<p>Introducerea de telefoane, cartele SIM sau alte mijloace de comunicare este infracțiune. Introducerea altor obiecte interzise se sancționează cu amendă (Legea nr. 254/2013, art. 185–186).</p>
<p>Unele unități au reguli suplimentare: de exemplu, Penitenciarul București-Rahova cere alimente feliate și vidate sau la conservă, cu sigiliul producătorului și termen de valabilitate.</p></section>
<section class="card"><h2>Bani și medicamente</h2><ul>
<li><strong>Bani:</strong> prin mandat poștal sau depunere directă la sectorul de pachet și vizită; unele unități acceptă și transfer bancar în contul penitenciarului.</li>
<li><strong>Medicamente:</strong> doar la recomandarea unui medic, cu acordul medicului unității, însoțite de rețetă sau scrisoare medicală și cu cel puțin 6 luni până la expirare (art. 150).</li></ul></section>
<section class="card"><h2>Regulile unității tale</h2><p>Pe pagina fiecărei unități din {tarife} găsești linkurile ANP „Ce ai voie să introduci” și „Ce nu ai voie să introduci”, acolo unde unitatea le publică.</p></section>''',
        [('Cât poate cântări pachetul la penitenciar?', 'Cel mult 10 kg de alimente pe lună, la care se pot adăuga cel mult 6 kg de fructe și legume (HG 157/2016, art. 148).'),
         ('Pot trimite pachetul prin poștă sau curier?', 'Regulamentul prevede că pachetele se primesc cu ocazia vizitelor. Pentru alte variante, întreabă direct unitatea.'),
         ('Pot da bani la vizită?', 'Da, banii se depun la sectorul de pachet și vizită sau se trimit prin mandat poștal; unele unități acceptă și transfer bancar. Banii în numerar nu se dau direct deținutului.'),
         ('Pot aduce lămâi sau mâncare gătită?', 'Nu. Lămâile și derivatele lor sunt interzise, la fel alimentele care trebuie încălzite, coapte sau fierte.')],
        ['vizita-si-comunicare-online-penitenciar', 'cum-vorbesti-la-telefon-cu-un-detinut', 'in-ce-penitenciar-este-o-persoana']))
    # 6 ---------------------------------------------------------------
    out.append(guide('vizita-si-comunicare-online-penitenciar',
        'Vizita la penitenciar și comunicarea online: programare și reguli | ZdupCall',
        'Cum programezi vizita la penitenciar pe platforma ANP, câte vizite pe lună sunt permise și cine poate avea convorbiri video (comunicări online).',
        'Vizita la penitenciar și comunicarea online',
        f'Din 16.02.2026, vizitele și comunicările online se pot programa și pe platforma ANP {PLATFORMA}. Rămân și programarea telefonică, prin e-mail sau la sediu.',
        f'''<section class="card"><h2>Cum programezi vizita</h2><ol>
<li>Intră pe {PLATFORMA} și alege „Creează cont nou”.</li>
<li>Completezi datele și accepți termenii. Contul se poate crea doar dacă deținutul te-a declarat pe lista persoanelor care îl pot vizita.</li>
<li>Primești un e-mail de activare, apoi faci programarea din cont.</li>
<li>Dacă platforma nu merge, programezi telefonic, prin e-mail sau direct la penitenciar, la sectorul de pachet și vizită ({HG}, art. 138).</li></ol>
<p>Detalii oficiale: {ANUNT}. Telefonul și e-mailul de programare ale fiecărei unități sunt pe paginile din {tarife}.</p></section>
<section class="card"><h2>Câte vizite pe lună</h2><ul>
<li>regim deschis: 6 vizite pe lună;</li>
<li>regim semideschis, regim închis și până la stabilirea regimului: 5 vizite pe lună;</li>
<li>regim de maximă siguranță: 3 vizite pe lună;</li>
<li>femeile gravide sau care îngrijesc copilul în penitenciar: 8 vizite pe lună.</li></ul>
<p>Penitenciarul asigură un program zilnic de vizită de 12 ore. Vizita se face cu sau fără dispozitiv de separare, în funcție de regim ({HG}, art. 138–142). La vizită ai nevoie de actul de identitate.</p></section>
<section class="card"><h2>Comunicarea online (video)</h2><ul>
<li>Se acordă pe bază de programare, în special deținuților care nu primesc vizite din cauza distanței sau din alte motive justificate: cu bună purtare, tineri, femei, deținuți din penitenciarele-spital (art. 134).</li>
<li>De regulă, de 4 ori pe lună, până la 30 de minute; în situații grave (boală gravă, deces, calamități) până la o oră pe zi, pe durata evenimentului.</li>
<li>Din 05.05.2025 comunicările online se fac prin Microsoft Teams Free, nu prin Skype (potrivit anunțurilor unităților).</li></ul></section>''',
        [('Cum fac programare la vizită la penitenciar?', 'Pe platforma programare-vizita.anp.gov.ro, după ce îți faci cont, sau telefonic, prin e-mail ori la sediul unității.'),
         ('De ce nu îmi pot face cont pe platforma de programări?', 'Contul se poate crea doar dacă deținutul te-a declarat pe lista persoanelor care îl pot vizita.'),
         ('Câte vizite pe lună are un deținut?', '6 în regim deschis, 5 în regim semideschis sau închis, 3 în regim de maximă siguranță și 8 pentru femeile gravide sau care îngrijesc copilul (HG 157/2016, art. 142).'),
         ('Pe ce aplicație se fac convorbirile video cu deținuții?', 'Potrivit anunțurilor unităților, din 05.05.2025 comunicările online se fac prin Microsoft Teams Free.')],
        ['pachet-penitenciar-ce-ai-voie', 'cum-vorbesti-la-telefon-cu-un-detinut', 'apeluri-penitenciar-din-strainatate']))
    # 7 ---------------------------------------------------------------
    out.append(guide('in-ce-penitenciar-este-o-persoana',
        'Cum afli în ce penitenciar este o persoană | ZdupCall',
        'Ce poți face ca să afli în ce penitenciar a fost dusă sau mutată o persoană apropiată: pe cine întrebi și ce informații îți trebuie.',
        'Cum afli în ce penitenciar este o persoană',
        'Nu există o căutare publică online a deținuților. Informația o afli de la persoana în cauză, de la avocat sau de la administrația penitenciarelor.',
        f'''<section class="card"><h2>Pe cine întrebi</h2><ol>
<li><strong>Persoana în cauză.</strong> După încarcerare sau mutare, deținutul poate suna sau scrie familiei. De aceea e bine ca numărul tău să fie pe lista lui de apeluri (vezi {G_('lista-numerelor-de-telefon-penitenciar', 'lista de apeluri')}).</li>
<li><strong>Avocatul.</strong> Avocatul are acces la informațiile despre locul de deținere al clientului.</li>
<li><strong>Ultima unitate cunoscută.</strong> Sună la penitenciarul unde știai că se află persoana; datele de contact ale tuturor unităților sunt în {tarife}.</li>
<li><strong>Administrația Națională a Penitenciarelor.</strong> Poți trimite o cerere la ANP; datele de contact și formularul de petiții sunt pe {PETITII}.</li></ol></section>
<section class="card"><h2>Ce să ai la îndemână</h2><ul>
<li>numele complet și data nașterii persoanei;</li>
<li>gradul tău de rudenie și un act de identitate;</li>
<li>dacă știi, numărul dosarului sau instanța care a dispus măsura.</li></ul>
<p>Unitățile pot refuza să dea informații la telefon persoanelor care nu își pot dovedi calitatea; e normal, e pentru protecția datelor.</p></section>''',
        [('Există o căutare online a deținuților în România?', 'Nu există o bază de date publică. Informația o afli de la persoana în cauză, de la avocat, de la unitate sau de la ANP.'),
         ('Mă anunță cineva când persoana este mutată?', 'De obicei afli chiar de la persoana mutată, când te sună sau îți scrie din noua unitate. Ține-ți numărul pe lista ei de apeluri.'),
         ('Unde găsesc telefonul fiecărui penitenciar?', 'Pe paginile ZdupCall ale fiecărei unități, cu date preluate de pe anp.gov.ro.')],
        ['lista-numerelor-de-telefon-penitenciar', 'vizita-si-comunicare-online-penitenciar', 'cum-vorbesti-la-telefon-cu-un-detinut']))
    # 8 ---------------------------------------------------------------
    out.append(guide('apeluri-penitenciar-din-strainatate',
        'Ești în străinătate? Cum primești apelurile din penitenciar | ZdupCall',
        'Lucrezi în Italia, Germania, Spania sau Anglia? Cum vorbești cu persoana dragă din penitenciar fără tarife internaționale, pe un număr fix românesc în aplicație.',
        'Apeluri din penitenciar când ești în străinătate',
        'Regulamentul permite deținuților să sune și în străinătate, dar apelurile internaționale costă mult. Există o variantă mai simplă și mai ieftină.',
        f'''<section class="card"><h2>Varianta clasică: număr străin</h2>
<p>Deținutul poate trece pe listă și persoane din străinătate ({HG}, art. 133). Apelul către un număr din altă țară se taxează însă ca apel internațional, iar banii din contul lui se termină repede.</p></section>
<section class="card"><h2>Varianta mai ieftină: număr fix românesc în aplicație</h2><ol>
<li>Primești de la ZdupCall un număr fix (021, 031 sau 0376).</li>
<li>Persoana dragă îl trece pe lista ei, ca pe orice telefon fix din România, și te sună la tariful pentru fix din România.</li>
<li>Tu răspunzi în aplicația ZdupCall, oriunde ai internet: Italia, Germania, Spania, Anglia, Irlanda, Olanda sau oriunde altundeva.</li></ol>
<p>Apelul nu folosește rețeaua de telefonie, doar internetul, așa că nu plătești roaming pentru apel. Pe Wi-Fi nu consumi nici date mobile.</p></section>''',
        [('Poate un deținut să sune în Italia sau în Germania?', 'Da, regulamentul permite convorbiri cu persoane din țară și din străinătate, dar la tarif internațional.'),
         ('Cum vorbesc mai ieftin cu persoana dragă dacă locuiesc în afara țării?', 'Cu un număr fix românesc 021, 031 sau 0376 de la ZdupCall: ea sună la tariful pentru fix din România, iar tu răspunzi în aplicație, oriunde ai internet.'),
         ('Plătesc roaming dacă răspund din străinătate?', 'Pentru apel, nu: aplicația folosește internetul. Pe date mobile se consumă trafic de internet; pe Wi-Fi nu plătești nimic în plus.')],
        ['numar-fix-pe-mobil', 'cum-vorbesti-la-telefon-cu-un-detinut', 'cat-costa-o-convorbire-din-penitenciar']))
    # 9 ---------------------------------------------------------------
    out.append(guide('numar-fix-pe-mobil',
        'Număr fix 021, 031 sau 0376 pe mobil, în aplicație | ZdupCall',
        f'Cum funcționează un număr fix 021, 031 sau 0376 care sună pe mobil: activare instant, 7 zile de test gratuit, de la {F["pret_an_pe_luna"]} lei/lună. Ideal pentru apelurile din penitenciar.',
        'Număr fix 021, 031 sau 0376 pe mobil',
        'Un număr fix (021 sau 031 de București, ori 0376 național) care nu are nevoie de telefon fix: apelurile sună în aplicația de pe mobilul tău, oriunde ai internet.',
        f'''<section class="card"><h2>Cum funcționează</h2><ol>
<li>Alegi un număr fix, cu prefix 021, 031 sau 0376.</li>
<li>Instalezi aplicația ZdupCall pe Android și o activezi cu un cod QR (<a href="/ghid-instalare/">ghid de instalare</a>). Activarea este instant.</li>
<li>Oricine te sună pe acel număr te găsește în aplicație, chiar și cu ecranul blocat.</li></ol></section>
<section class="card"><h2>De ce contează pentru apelurile din penitenciar</h2>
<p>Din penitenciar, un minut către fix costă în medie {lei(avg_f)} lei, iar către mobil {lei(avg_m)} lei. Cu un număr fix, persoana dragă vorbește mai mult cu aceiași bani. Vezi {G_('cat-costa-o-convorbire-din-penitenciar', 'calculul pe lună')}.</p></section>
<section class="card"><h2>Prețuri</h2><ul>
<li>7 zile de test gratuit la început;</li>
<li>fără contract, prepaid: {F['pret_prepaid']} lei/lună;</li>
<li>contract 12 luni: {pl} lei/lună sau {F['pret_an']} lei/an ({F['pret_an_pe_luna']} lei/lună).</li></ul>
<p>Detalii în <a href="/termeni-si-conditii/">termeni și condiții</a>.</p></section>''',
        [('Ce diferență e între 021, 031 și 0376?', '021 și 031 sunt prefixe de telefonie fixă pentru București, iar 0376 este un număr fix național, care nu ține de un oraș. Toate sunt numere de rețea fixă, deci apelul din penitenciar ar trebui taxat ca apel către fix; dacă vrei siguranță, întreabă la unitate cât costă minutul către numărul tău.'),
         ('Am nevoie de telefon fix acasă?', 'Nu. Numărul este fix, dar apelurile le primești în aplicația ZdupCall de pe mobil.'),
         ('Pot face apeluri de pe acest număr?', 'Nu. ZdupCall este făcut pentru a primi apeluri.'),
         ('Merge pe iPhone?', 'Deocamdată aplicația este pentru Android; versiunea pentru iPhone este în pregătire.')],
        ['lista-numerelor-de-telefon-penitenciar', 'apeluri-penitenciar-din-strainatate', 'cat-costa-o-convorbire-din-penitenciar']))
    # index ---------------------------------------------------------------
    path = '/ghiduri/'
    crumb_html, crumb_s = G.crumbs([('/', 'Acasă'), (None, 'Ghiduri')])
    il = {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': f'{G.SITE}/ghiduri/{s}/', 'name': t} for i, (s, t) in enumerate(GHIDURI)]}
    cards = ''.join(f'<li><a href="/ghiduri/{s}/">{e(t)}</a></li>' for s, t in GHIDURI)
    body = G.head('Ghiduri pentru familiile persoanelor private de libertate | ZdupCall',
                  'Ghiduri practice despre telefon, tarife, vizite, pachete și comunicarea online în penitenciarele din România, cu surse ANP.',
                  path, [G.ORG, crumb_s, il]) + f'''<main>
{crumb_html}
<div class="hero"><h1>Ghiduri pentru familii</h1><p>Răspunsuri practice despre telefon, vizite și pachete în penitenciarele din România, cu trimiteri la regulament și la paginile oficiale ANP. Scrise de ZdupCall, primul serviciu din România creat special pentru familiile persoanelor private de libertate.</p></div>
<section class="card"><ul class="unit-list">{cards}</ul></section>
{G.CTA}
</main>
{G.footer()}</body>
</html>
'''
    out.append(G.page(path, body))
    return out
