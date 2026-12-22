#!/usr/bin/env python3
"""Builds the altaluz.com pages. Edit the text below, run: python3 build.py OUTPUT_FOLDER"""
import sys, pathlib
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(exist_ok=True)
SITE = "https://altaluz.com"
MAIL = '<a href="mailto:info@altaluz.com">info@altaluz.com</a>'
TEL = '<a href="tel:+4915227278858">+49 1522 7278858</a>'
ADDR = "Martin Trier<br>ALTALUZ<br>Bergstraße 23<br>96479 Weitramsdorf<br>"

ROOM = '''<svg class="room" viewBox="0 0 640 400" role="img" aria-label="{alt}">
<path class="wall" d="M40 40H600V360H40Z"/>
<path class="wall thin" d="M600 130V270M588 130V270"/>
<rect class="unit" x="52" y="66" width="104" height="34" rx="6"/>
<g class="cold"><path d="M150 104C250 120 330 170 400 250S520 338 584 338"/><path d="M130 108C200 140 270 210 330 280S450 346 560 348"/><path d="M106 108C150 160 190 230 240 290S340 348 450 350"/></g>
<g class="warm"><path d="M572 300C580 200 540 100 430 76S230 62 168 74"/><path d="M500 290C510 210 470 130 390 106S240 84 168 88"/></g>
<text x="52" y="132">18 °C</text><text x="470" y="66">28 °C</text></svg>'''

L = {
"en": dict(home="Home", app="InmoCFD", support="Support", privacy="Privacy", imprint="Legal notice", other="Deutsch",
  pages=dict(
  index=("ALTALUZ: software by Martin Trier", "ALTALUZ is the one-person business of Martin Trier in Weitramsdorf, Germany, and the maker of InmoCFD.", lambda: f'''
<section class="hero"><div><h1>See where the cool air goes before you mount the unit.</h1>
<p class="lead">InmoCFD is an app that simulates how an air conditioner cools a house or apartment. It is in development at ALTALUZ.</p>
<p><a class="btn" href="inmocfd.html">About InmoCFD</a></p></div>{ROOM.format(alt="Drawing of a room: cool air falls from a wall unit and warm air returns along the ceiling")}</section>
<section class="band"><h2>Who is behind it</h2><p>ALTALUZ is the business of Martin Trier, a sole proprietor based in Weitramsdorf, Germany. Questions go straight to him: {MAIL}</p></section>'''),
  inmocfd=("InmoCFD: air conditioning simulation", "InmoCFD simulates airflow and temperature to help place an air conditioner in a house or apartment. In development.", lambda: f'''
<article><h1>InmoCFD</h1><p class="lead">Airflow and temperature simulation for placing air conditioning in houses and apartments.</p>
<p class="status">In development. Not available for download yet.</p>
{ROOM.format(alt="Drawing of a room: cool air falls from a wall unit and warm air returns along the ceiling")}
<h2>What it is for</h2><p>Where an indoor unit hangs decides which rooms get cool and which stay warm. InmoCFD calculates the movement of air and heat through a building, so you can compare positions before drilling any holes.</p>
<p>CFD stands for computational fluid dynamics, the calculation of how air and liquids flow.</p>
<h2>What it is not</h2><p>The results are a planning aid. They do not replace the design work, installation or safety checks of a qualified air conditioning technician.</p>
<h2>Your data</h2><p>The simulation is planned to run on your own device. Details are in the <a href="privacy.html">privacy policy</a>.</p></article>'''),
  support=("Support: InmoCFD and ALTALUZ", "How to get help with InmoCFD.", lambda: f'''
<article><h1>Support</h1><p class="lead">Write to {MAIL}. You can write in English, German or Spanish.</p>
<h2>Reporting a problem with InmoCFD</h2><p>These details help to find the cause:</p>
<ul><li>your device and its system version</li><li>the app version</li><li>what you did, and what happened instead of what you expected</li><li>a screenshot, if you have one</li></ul>
<h2>Phone</h2><p>{TEL}</p></article>'''),
  privacy=("Privacy policy: ALTALUZ and InmoCFD", "Privacy policy for altaluz.com and the InmoCFD app.", lambda: f'''
<article><h1>Privacy policy</h1><p>Last updated: 19 December 2026</p>
<h2>Controller</h2><p>{ADDR}Germany<br>Email: {MAIL}<br>Phone: {TEL}</p>
<h2>This website</h2><p>This website sets no cookies and uses no analytics, advertising, contact forms or content embedded from other providers.</p>
<h3>Hosting</h3><p>The website is hosted on GitHub Pages, a service of GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA. When you open a page, GitHub processes technical access data. This includes your IP address, which GitHub logs and stores for security purposes. We have no access to these logs.</p>
<p>The legal basis is Art. 6(1)(f) GDPR. Our legitimate interest is the secure and reliable delivery of the website. Data may be processed in the USA. GitHub states that it is certified under the EU-U.S. Data Privacy Framework. More in the <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub privacy statement</a>.</p>
<h3>Email and phone</h3><p>If you contact us, we process the details you give us in order to answer you. The legal basis is Art. 6(1)(b) GDPR where your request concerns a contract, otherwise Art. 6(1)(f) GDPR, our legitimate interest in answering enquiries. We delete the data once your request is settled, unless the law requires us to keep it longer.</p>
<h2>The InmoCFD app</h2><p>InmoCFD is in development and has not been released, so it currently processes no user data. The simulation is planned to run on your device. Before release, this section will state exactly which data the app processes.</p>
<h2>Your rights</h2><p>Under the GDPR you have the right to access, rectification, erasure, restriction of processing and data portability.</p>
<p><strong>Right to object: where we process data on the basis of Art. 6(1)(f) GDPR, you can object at any time on grounds relating to your particular situation.</strong></p>
<p>An email to {MAIL} is enough. You can also complain to a data protection authority. The one responsible for us is the Bayerisches Landesamt für Datenschutzaufsicht (BayLDA), Promenade 18, 91522 Ansbach, Germany, <a href="https://www.lda.bayern.de">www.lda.bayern.de</a>.</p>
<p>You are not obliged to provide personal data. We use no automated decision-making.</p></article>'''),
  imprint=("Legal notice: ALTALUZ", "Legal notice (Impressum) for altaluz.com.", lambda: f'''
<article><h1>Legal notice</h1><p>Information under Section 5 of the German Digital Services Act (DDG)</p>
<p>{ADDR}Germany</p><p>Sole proprietor (Einzelunternehmer)</p>
<h2>Contact</h2><p>Phone: {TEL}<br>Email: {MAIL}</p></article>'''))),
"de": dict(home="Start", app="InmoCFD", support="Support", privacy="Datenschutz", imprint="Impressum", other="English",
  pages=dict(
  index=("ALTALUZ: Software von Martin Trier", "ALTALUZ ist das Einzelunternehmen von Martin Trier in Weitramsdorf und Entwickler von InmoCFD.", lambda: f'''
<section class="hero"><div><h1>Sehen, wohin die kühle Luft strömt, bevor das Gerät hängt.</h1>
<p class="lead">InmoCFD ist eine App, die simuliert, wie eine Klimaanlage ein Haus oder eine Wohnung kühlt. Sie wird bei ALTALUZ entwickelt.</p>
<p><a class="btn" href="de-inmocfd.html">Über InmoCFD</a></p></div>{ROOM.format(alt="Zeichnung eines Raums: Kühle Luft sinkt vom Wandgerät ab, warme Luft strömt an der Decke zurück")}</section>
<section class="band"><h2>Wer dahintersteht</h2><p>ALTALUZ ist das Einzelunternehmen von Martin Trier in Weitramsdorf. Fragen gehen direkt an ihn: {MAIL}</p></section>'''),
  inmocfd=("InmoCFD: Simulation für Klimaanlagen", "InmoCFD simuliert Luftströmung und Temperatur und hilft, eine Klimaanlage in Haus oder Wohnung zu platzieren. In Entwicklung.", lambda: f'''
<article><h1>InmoCFD</h1><p class="lead">Strömungs- und Temperatursimulation für die Platzierung von Klimaanlagen in Häusern und Wohnungen.</p>
<p class="status">In Entwicklung. Noch nicht zum Download verfügbar.</p>
{ROOM.format(alt="Zeichnung eines Raums: Kühle Luft sinkt vom Wandgerät ab, warme Luft strömt an der Decke zurück")}
<h2>Wofür die App da ist</h2><p>Wo das Innengerät hängt, entscheidet, welche Räume kühl werden und welche warm bleiben. InmoCFD berechnet, wie sich Luft und Wärme durch ein Gebäude bewegen. So lassen sich Positionen vergleichen, bevor ein Loch gebohrt wird.</p>
<p>CFD steht für „Computational Fluid Dynamics“, die Berechnung von Luft- und Flüssigkeitsströmungen.</p>
<h2>Was sie nicht ist</h2><p>Die Ergebnisse sind eine Planungshilfe. Sie ersetzen nicht die Auslegung, Montage und Sicherheitsprüfung durch einen Klimafachbetrieb.</p>
<h2>Deine Daten</h2><p>Die Simulation soll auf dem eigenen Gerät laufen. Einzelheiten stehen in der <a href="de-privacy.html">Datenschutzerklärung</a>.</p></article>'''),
  support=("Support: InmoCFD und ALTALUZ", "Hilfe zu InmoCFD.", lambda: f'''
<article><h1>Support</h1><p class="lead">Schreib an {MAIL}, gern auf Deutsch, Englisch oder Spanisch.</p>
<h2>Ein Problem mit InmoCFD melden</h2><p>Diese Angaben helfen, die Ursache zu finden:</p>
<ul><li>Gerät und Systemversion</li><li>Version der App</li><li>was du getan hast, was passiert ist und was du erwartet hast</li><li>ein Screenshot, falls vorhanden</li></ul>
<h2>Telefon</h2><p>{TEL}</p></article>'''),
  privacy=("Datenschutzerklärung: ALTALUZ und InmoCFD", "Datenschutzerklärung für altaluz.com und die App InmoCFD.", lambda: f'''
<article><h1>Datenschutzerklärung</h1><p>Stand: 19. Dezember 2026</p>
<h2>Verantwortlicher</h2><p>{ADDR}Deutschland<br>E-Mail: {MAIL}<br>Telefon: {TEL}</p>
<h2>Diese Website</h2><p>Diese Website setzt keine Cookies und verwendet keine Analyse, keine Werbung, keine Kontaktformulare und keine eingebetteten Inhalte anderer Anbieter.</p>
<h3>Hosting</h3><p>Die Website liegt bei GitHub Pages, einem Dienst der GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA. Beim Aufruf einer Seite verarbeitet GitHub technische Zugriffsdaten. Dazu gehört die IP-Adresse, die GitHub zu Sicherheitszwecken protokolliert und speichert. Wir haben keinen Zugriff auf diese Protokolle.</p>
<p>Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO. Unser berechtigtes Interesse ist die sichere und zuverlässige Bereitstellung der Website. Daten können in den USA verarbeitet werden. GitHub ist nach eigenen Angaben nach dem EU-U.S. Data Privacy Framework zertifiziert. Mehr dazu in der <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">Datenschutzerklärung von GitHub</a>.</p>
<h3>E-Mail und Telefon</h3><p>Bei einer Kontaktaufnahme verarbeiten wir die mitgeteilten Angaben, um die Anfrage zu beantworten. Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO, soweit es um einen Vertrag geht, sonst Art. 6 Abs. 1 lit. f DSGVO, unser berechtigtes Interesse an der Beantwortung von Anfragen. Wir löschen die Daten, sobald die Anfrage erledigt ist, sofern keine gesetzlichen Aufbewahrungspflichten bestehen.</p>
<h2>Die App InmoCFD</h2><p>InmoCFD ist in Entwicklung und noch nicht veröffentlicht. Die App verarbeitet daher derzeit keine Nutzerdaten. Die Simulation soll auf dem eigenen Gerät laufen. Vor der Veröffentlichung wird hier genau angegeben, welche Daten die App verarbeitet.</p>
<h2>Deine Rechte</h2><p>Nach der DSGVO bestehen die Rechte auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung und Datenübertragbarkeit.</p>
<p><strong>Widerspruchsrecht: Soweit wir Daten auf Grundlage von Art. 6 Abs. 1 lit. f DSGVO verarbeiten, kannst du aus Gründen, die sich aus deiner besonderen Situation ergeben, jederzeit widersprechen.</strong></p>
<p>Eine E-Mail an {MAIL} genügt. Außerdem besteht ein Beschwerderecht bei einer Datenschutzaufsichtsbehörde. Für uns zuständig ist das Bayerische Landesamt für Datenschutzaufsicht (BayLDA), Promenade 18, 91522 Ansbach, <a href="https://www.lda.bayern.de">www.lda.bayern.de</a>.</p>
<p>Die Angabe personenbezogener Daten ist freiwillig. Eine automatisierte Entscheidungsfindung findet nicht statt.</p></article>'''),
  imprint=("Impressum: ALTALUZ", "Impressum von altaluz.com.", lambda: f'''
<article><h1>Impressum</h1><p>Angaben gemäß § 5 DDG</p>
<p>{ADDR}Deutschland</p><p>Einzelunternehmer</p>
<h2>Kontakt</h2><p>Telefon: {TEL}<br>E-Mail: {MAIL}</p></article>''')))}

def fn(lang, p): return ("" if lang == "en" else "de-") + p + ".html" if not (lang == "de" and p == "index") else "de.html"
def url(lang, p): return SITE + "/" + ("" if (lang, p) == ("en", "index") else fn(lang, p))
for lang, t in L.items():
    o = "de" if lang == "en" else "en"
    for p, (title, desc, body) in t["pages"].items():
        def a(q, label): return f'<a href="{fn(lang,q)}"' + (' aria-current="page"' if q == p else '') + f'>{label}</a>'
        (OUT / fn(lang, p)).write_text(f'''<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="utf-8"><script>if(location.protocol=="http:"&&location.hostname=="altaluz.com")location.replace("https://altaluz.com"+location.pathname+location.search+location.hash)</script><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{url(lang,p)}"><link rel="alternate" hreflang="{lang}" href="{url(lang,p)}"><link rel="alternate" hreflang="{o}" href="{url(o,p)}">
<link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="style.css"></head><body>
<header><a class="brand" href="{fn(lang,'index')}">ALTALUZ</a><nav>{a('inmocfd',t['app'])}{a('support',t['support'])}<a href="{fn(o,p)}" hreflang="{o}" lang="{o}">{t['other']}</a></nav></header>
<main>{body()}</main>
<footer><span>© 2026 Martin Trier, ALTALUZ</span><nav>{a('imprint',t['imprint'])}{a('privacy',t['privacy'])}</nav></footer>
</body></html>
''', encoding="utf-8")

(OUT / "404.html").write_text('''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page not found: ALTALUZ</title></head><body style="font:18px/1.6 system-ui;margin:3rem 1.5rem"><h1>Page not found</h1><p>Seite nicht gefunden.</p><p><a href="https://altaluz.com/">altaluz.com</a></p></body></html>''', encoding="utf-8")
(OUT / "favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="6" fill="#0f4c5c"/><path d="M6 11C13 11 15 21 26 21M6 17C11 17 13 24 20 25" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/></svg>')
(OUT / ".nojekyll").write_text("")
(OUT / "style.css").write_text('''
:root{color-scheme:light dark;--bg:#f7f9f9;--ink:#16262b;--soft:#52656b;--line:#cbd6d8;--cold:#0b6e87;--warm:#c4532d;--band:#e6eef0;--btn:#0f4c5c}
@media(prefers-color-scheme:dark){:root{--bg:#101a1d;--ink:#e8eff0;--soft:#a3b5ba;--line:#34474d;--cold:#63c3dc;--warm:#f08a64;--band:#18262a;--btn:#17667b}}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:1.0625rem/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;min-height:100vh;display:flex;flex-direction:column}
header,footer,main>*{width:100%;max-width:68rem;margin-inline:auto;padding-inline:1.25rem}
header,footer{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:.25rem 1.5rem;padding-block:.75rem}
nav{display:flex;flex-wrap:wrap;gap:0 1.25rem}nav a{color:var(--ink);text-decoration:none;padding:.6rem 0}nav a:hover,nav a[aria-current]{text-decoration:underline;text-underline-offset:.3em}
.brand{font-weight:750;font-size:1.15rem;color:var(--ink);text-decoration:none;padding:.5rem 0}
main{flex:1}a{color:var(--cold)}:focus-visible{outline:3px solid var(--warm);outline-offset:3px}
h1,h2,h3{overflow-wrap:break-word;hyphens:auto}
h1{font-size:clamp(1.7rem,7vw,3.2rem);line-height:1.1;letter-spacing:-.02em;margin:0 0 1rem;text-wrap:balance}
h2{font-size:1.35rem;line-height:1.3;margin:2.2rem 0 .5rem}h3{font-size:1.08rem;margin:1.5rem 0 .3rem}p{margin:0 0 1rem}
.lead{font-size:1.2rem;color:var(--soft)}
.hero{display:grid;gap:2rem;padding-block:2rem 3rem;align-items:center}
@media(min-width:54rem){.hero{grid-template-columns:1fr 1fr;gap:3rem;padding-block:4.5rem}}
.btn{display:inline-block;background:var(--btn);color:#fff;text-decoration:none;padding:.75rem 1.3rem;border-radius:.4rem;font-weight:600}
.band{background:var(--band);padding-block:.1rem 1.2rem;margin-bottom:2rem}
article{padding-block:2rem 3rem}article>*{max-width:42rem}
.status{border:1px solid var(--line);border-radius:.4rem;padding:.6rem .9rem;width:fit-content}
footer{border-top:1px solid var(--line);font-size:.92rem;color:var(--soft)}footer a{color:var(--soft)}
.room{display:block;width:100%;height:auto}.room path{fill:none;stroke-linecap:round}.wall{stroke:var(--ink);stroke-width:5}.thin{stroke-width:2}.unit{fill:var(--ink)}
.cold path{stroke:var(--cold);stroke-width:4}.warm path{stroke:var(--warm);stroke-width:4}.room text{fill:var(--soft);font-size:19px}
.cold path,.warm path{stroke-dasharray:14 10}
@media(prefers-reduced-motion:no-preference){.cold path,.warm path{animation:flow 1.6s linear infinite}@keyframes flow{to{stroke-dashoffset:-24}}}
@media print{header,footer{display:none}}
''', encoding="utf-8")
