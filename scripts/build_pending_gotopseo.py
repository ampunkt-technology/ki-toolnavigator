#!/usr/bin/env python3
"""Build scripts/pending_tools.json with Go Top SEO (automated SEO/GEO content + tracking)."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent

TOOLS = [
    {
        'slug': 'go-top-seo', 'name': 'Go Top SEO',
        'vendor': 'Go Top Digital Marketing and Advertising Ltd.', 'category': 'marketing',
        'tagline': 'Israelische SEO-Plattform, die Blogartikel per KI schreibt und automatisch auf WordPress oder Shopify veröffentlicht und dazu Google-, Maps- und KI-Sichtbarkeit misst. Nützlich als Arbeitserleichterung, mit Risiken bei unbeaufsichtigtem Einsatz.',
        'price': '7 Tage kostenlos ohne Karte · Basic 79 $/Monat (4 Artikel) · Advanced 179 $ · Premium 329 $ · Agency 649 $, jeweils zzgl. Steuern',
        'api': False, 'dsgvo': 'bedingt', 'origin': 'Israel', 'rating': 4.0, 'reviews': 25,
        'pros': [
            'Bündelt Themenplanung, Artikel, Veröffentlichung, Ranking-Tracking und Google-Unternehmensprofil in einer Oberfläche',
            'Nur freigegebene Themen werden geschrieben; Website-Korrekturen werden erst nach Freigabe übernommen',
            'Ehrliche Grenzen im Kleingedruckten: keine Garantie für Nennungen in KI-Antworten, Beispielzahlen sind als Beispiele gekennzeichnet',
            'Ungewöhnlich ausführliche Datenschutzerklärung und AGB, auch auf Deutsch, mit benannten Dienstleistern',
            'Kostenloser KI-Crawler-Prüfer und offener Crawler-Datensatz (CC BY 4.0), der nur herstellerseitig dokumentierte Crawler aufnimmt',
        ],
        'cons': [
            'Artikel können ohne inhaltliche Prüfung durch einen Menschen veröffentlicht werden; die Qualitätsprüfung vor der Veröffentlichung ist automatisch',
            'Massenhaft automatisch veröffentlichte Artikel können unter Googles Richtlinie gegen skalierten Content-Missbrauch fallen, vor allem in den Agentur-Tarifen mit bis zu 200 Artikeln im Monat',
            'Das optionale Linknetzwerk tauscht Links zwischen Kunden — genau das ordnet Google als Link-Schema ein, wenn die Links nicht auf nofollow stehen',
            'KI-Sichtbarkeit beruht auf sehr wenigen Stichproben: Im Basic-Tarif reichen 10 Prüfungen im Monat für knapp zwei Fragen über sechs KI-Dienste',
            'Texte und Bilder entstehen über die Gemini-API von Google; Geschäftsdaten gehen damit an einen US-Dienst',
            'Junges SaaS-Angebot: Shopify-App seit September 2026, noch ohne öffentliche Bewertungen; Konto löschen nur per E-Mail',
        ],
        'usecases': [
            'Kleine Unternehmen ohne Redaktion zu regelmäßigen Blogartikeln für lokale Suchbegriffe bringen',
            'Google- und Google-Maps-Positionen für lokale Suchbegriffe monatlich verfolgen',
            'Beiträge und Antworten auf Bewertungen im Google-Unternehmensprofil vorbereiten',
            'Technische SEO-Fehler in WordPress finden und nach Freigabe korrigieren lassen',
        ],
        'launched': '2026-09-24', 'lastUpdated': '2026-11-08',
        'website': 'https://www.gotopseo.com/de', 'domain': 'gotopseo.com',
        'cover_cue': 'A hand-drawn short vertical list of search-result lines on the left with a small upward arrow beside the third line, and on the right a single speech bubble containing three tiny dots; a hairline connects them, and the arrow is tinted magenta. No text, generous white space.',
        'features': """- **Themenplanung**: Keyword-Recherche mit Suchvolumen aus dem Google-Keyword-Planer, daraus Themenvorschläge zur Freigabe.
- **Artikel**: Aus freigegebenen Themen entstehen vollständige Artikel mit Zwischenüberschriften, Bildern, Frage-Antwort-Teil, internen Links und Meta-Angaben. Bearbeiten ist möglich, aber nicht vorgeschrieben.
- **Veröffentlichung** sofort oder geplant auf **WordPress und Shopify** (die Preisseite nennt zusätzlich Wix).
- **Ranking-Tracking** in Google nach Ort, Sprache und Gerät sowie in **Google Maps** nach Stadt oder Kartenpunkt; ein automatischer Lauf pro Monat, manuelle Läufe nach Kontingent.
- **KI-Sichtbarkeit**: Fragen werden an **ChatGPT, Gemini, Perplexity, Copilot, Grok und Google AI Mode** gestellt; gezählt wird, ob das Unternehmen genannt oder als Quelle zitiert wird und wer stattdessen erscheint.
- **Google-Unternehmensprofil**: Beiträge mit Foto und Button sowie Entwürfe für Antworten auf Bewertungen.
- **Website-Korrekturen**: Titel, Meta-Beschreibungen, Alt-Texte und Links; in WordPress nach Freigabe mit einem Klick.
- **Search-Console-Auswertung** und **Berichte** als PDF und Excel.
- **Optionales Linknetzwerk** zwischen Kunden, standardmäßig aus (siehe Text).
- **Kostenlos und ohne Anmeldung**: ein [KI-Crawler-Prüfer](https://www.gotopseo.com/de/ai-crawlers) für die eigene robots.txt und die zugrunde liegende [Crawler-Tabelle als offene Daten](https://www.gotopseo.com/api/public/ai-crawlers) (CC BY 4.0, JSON und CSV).
- Oberfläche in zehn Sprachen, darunter Deutsch.""",
        'pricing': """- **7 Tage kostenlos**, ohne Kreditkarte, jederzeit im Dashboard kündbar.
- **Basic — 79 $/Monat**: 1 Website, **4 Artikel**, 50 Keywords, 50 Google-Prüfungen, **10 KI-Prüfungen** im Monat.
- **Advanced — 179 $/Monat**: 1 Website, 12 Artikel, 100 Keywords, 100 Google-Prüfungen, 20 KI-Prüfungen.
- **Premium — 329 $/Monat**: bis zu 10 Websites, 50 Artikel gemeinsam (höchstens 5 pro Woche und Website), 20 KI-Prüfungen je Website.
- **Agency — 649 $/Monat**: bis zu 100 Websites, 200 Artikel gemeinsam, 50 KI-Prüfungen je Website.
- Preise außerhalb Israels **zuzüglich Steuern**; in Israel ab 249 ILS inklusive Mehrwertsteuer.
- **Wichtig zur Einordnung der KI-Prüfungen**: Eine Frage an einen Dienst zählt als eine Prüfung. Dieselbe Frage an alle sechs Dienste kostet sechs Prüfungen, und der automatische Monatslauf zieht vom Kontingent ab.
- Vertrieb auch über die Marktplätze **JVZoo** und **Digistore24** sowie ein Partnerprogramm mit Provision.""",
        'overview': '''**Go Top SEO** verspricht kleinen Unternehmen das, was ihnen meist fehlt: jemanden, der regelmäßig Inhalte schreibt. Die Plattform schlägt Themen vor, schreibt aus den freigegebenen Themen vollständige Artikel mit Bildern, Frage-Antwort-Teil und internen Links und veröffentlicht sie nach Zeitplan auf WordPress oder Shopify. Dazu misst sie die Positionen in Google und Google Maps und prüft, ob ChatGPT, Gemini und andere KI-Dienste das Unternehmen nennen. Die Botschaft auf der Startseite lautet: „Ohne Content-Team.“

Hinter dem Produkt steht die israelische Agentur **Go Top** aus Ramat Gan, die nach eigener Darstellung seit mehr als elf Jahren SEO und bezahlte Werbung betreibt; Gründer ist **Oren Hacham**. Die Plattform ist aus dieser Agenturarbeit entstanden. Als Software-Angebot ist sie jung: Die Shopify-App ist seit dem **24. September 2026** gelistet und hat noch keine öffentlichen Bewertungen. Unabhängige Testberichte haben wir nicht gefunden.

Die Einreichung haben wir auf Wunsch der Redaktion besonders kritisch geprüft. Das Ergebnis ist gemischt: ein ernsthaft gebautes Werkzeug mit sorgfältiger Dokumentation, dessen Grundidee aber Risiken mitbringt, die man vor der Nutzung kennen sollte.

**Was überzeugt.** Die Rechtstexte sind ungewöhnlich gründlich und auch auf Deutsch verfügbar. Jeder Dienstleister ist mit Zweck benannt, sogar der Konverter für PDF-Berichte samt Serverstandort. Die Website formuliert ihre Grenzen ehrlich: Auf die Frage, ob man in KI-Antworten erscheinen werde, antwortet der Anbieter mit „Nein. Niemand kontrolliert, was eine KI-Engine antwortet.“ Beispielzahlen auf der Website sind als Beispiele gekennzeichnet. Themen werden erst nach Freigabe geschrieben, und Korrekturen an der Website werden erst nach Bestätigung übernommen.

**Das erste Risiko: Artikel ohne menschliche Prüfung.** Die Freigabe betrifft das **Thema**, nicht den fertigen Text. Ob man den Artikel vor der Veröffentlichung liest, ist laut Anbieter optional — die Prüfung davor ist automatisch. Für ein Unternehmen heißt das: Unter seinem Namen erscheinen Texte, für deren Inhalt es haftet, die aber niemand gelesen haben muss. In Branchen wie Recht, Gesundheit oder Finanzen kann das schnell unangenehm werden. Der Anbieter selbst führt im eigenen Blog eine lange Reihe gleichförmiger „Der vollständige Leitfaden“-Artikel auf Hebräisch, was einen Eindruck vom Stil vermittelt.

**Das zweite Risiko: Menge.** Google hat nichts gegen KI-geschriebene Inhalte an sich. Googles Spam-Richtlinien wenden sich aber ausdrücklich gegen **skalierten Content-Missbrauch** — viele Seiten, die vor allem für Rankings und nicht für Leser gemacht sind, gleich ob von Menschen oder Maschinen. Vier Artikel im Monat im Basic-Tarif sind unproblematisch. Der Agentur-Tarif sieht aber **200 automatisch geschriebene und veröffentlichte Artikel im Monat** über bis zu 100 Websites vor. Genau dieses Muster ist es, auf das Google achtet.

**Das dritte Risiko: das Linknetzwerk.** Wer möchte, kann einem Netzwerk beitreten, in dem die Plattform Links zwischen den Websites ihrer Kunden setzt, jeweils in den für sie geschriebenen Artikeln. Der Anbieter hat sich sichtlich Mühe gegeben: Das Netzwerk ist **standardmäßig aus**, Links werden nicht direkt gegenseitig gesetzt, nie zwischen Wettbewerbern oder Seiten desselben Inhabers, höchstens ein Link pro Artikel, und als Linkart ist neben normalen Links auch **nofollow** möglich — allerdings einheitlich für das ganze Netzwerk und nicht pro Kunde. Das Grundprinzip bleibt trotzdem ein Geben und Nehmen von Links zwischen Teilnehmenden, und Googles Richtlinien zu **Link-Schemata** nennen Linktausch und automatisiert erzeugte Links ausdrücklich. Unsere Empfehlung: ausgeschaltet lassen, solange die Links nicht nofollow sind.

**Das vierte Problem: die KI-Sichtbarkeit ist dünn gemessen.** Eine Frage an einen KI-Dienst zählt als eine Prüfung; dieselbe Frage an alle sechs Dienste kostet sechs. Im Basic-Tarif mit **10 Prüfungen im Monat** reicht das für knapp **zwei Fragen über alle Dienste** — einmal im Monat. KI-Antworten schwanken aber von Anfrage zu Anfrage, je nach Zeitpunkt, Formulierung und Standort. Aus einer einzelnen Stichprobe pro Monat lässt sich kaum eine verlässliche Entwicklung ablesen. Auf der Website wird ein „Anteil an Nennungen“ von 58 Prozent gezeigt — als Beispiel gekennzeichnet, aber mit einer Genauigkeit, die solche Stichprobenzahlen nicht hergeben. Wer sich ernsthaft für KI-Sichtbarkeit interessiert, sollte die höheren Tarife nehmen und die Werte als grobe Tendenz lesen. Zur Einordnung des Themas siehe unseren Artikel [Wie KI die Google-Suche verändert hat](/artikel/ki-google-suche).

**Datenschutz: „bedingt“.** Der Anbieter sitzt in **Israel**, und für Israel gibt es einen Angemessenheitsbeschluss der EU-Kommission — die Übermittlung an das Unternehmen selbst ist also unproblematisch. Die eigentliche Arbeit erledigen aber Dienstleister: Texte und Bilder entstehen über die **Gemini-API von Google**, Rankings werden über **Serper** abgefragt, die KI-Prüfungen laufen über **ScrapeLLM**, gehostet wird bei **Vercel** und **Supabase**. Für diese Übermittlungen verweist die Datenschutzerklärung auf Standardvertragsklauseln. Nach der Linie dieses Verzeichnisses — entscheidend ist, wohin die Inhalte tatsächlich gehen — ergibt das „bedingt“, wie bei [Frase](/tool/frase), [Writesonic](/tool/writesonic) und [Jasper](/tool/jasper). Verarbeitet werden vor allem Geschäftsdaten wie Firmenname, Keywords und Website-Inhalte, über die Anbindung des Google-Unternehmensprofils aber auch Bewertungen, die Namen von Rezensentinnen und Rezensenten enthalten können. Ein Konto löscht man nicht selbst, sondern **per E-Mail**.

**Kleinigkeiten, die auffallen.** Die deutsche Oberfläche ist brauchbar, enthält aber Fehler („ein System, das schreibt, veröffentlicht und messt“), und als Kontakt erscheinen auch auf der deutschen Seite eine israelische Mobilnummer, WhatsApp und eine Agentur-Adresse. Die Preisseite nennt Wix als Plattform, die Funktionsseite nur WordPress und Shopify. Vertrieben wird das Produkt zusätzlich über die Affiliate-Marktplätze JVZoo und Digistore24.

**Was man unabhängig vom Produkt nutzen kann.** Bemerkenswert sind zwei kostenlose Angebote ohne Anmeldung. Der [KI-Crawler-Prüfer](https://www.gotopseo.com/de/ai-crawlers) zeigt, welche KI-Crawler die eigene robots.txt aussperrt. Die dahinterliegende [Crawler-Tabelle](https://www.gotopseo.com/api/public/ai-crawlers) steht als offene Daten unter **CC BY 4.0** bereit, als JSON und CSV. Sie ist methodisch sorgfältiger als viele Listen im Netz: Aufgenommen werden nur Crawler, die ihr Betreiber selbst dokumentiert, jeweils mit Quelle und Prüfdatum. Unsichere Kandidaten wie Bytespider stehen begründet getrennt, und die Tabelle unterscheidet sauber zwischen Training, Suchindex und Abruf während einer Nutzerfrage. Für Website-Betreiber, die entscheiden wollen, welche KI-Crawler sie zulassen, ist das eine nützliche Grundlage.

**Einordnung.** Go Top SEO ist dort sinnvoll, wo ein kleines Unternehmen bisher **gar keine** Inhalte veröffentlicht und bereit ist, jeden Artikel vor der Veröffentlichung selbst zu lesen. Dann ist es ein preiswerter Schreib- und Messassistent. Als „Autopilot“ ohne Kontrolle, in großen Mengen oder mit eingeschaltetem Linknetzwerk eingesetzt, kann es mehr schaden als nützen. Wer vor allem bessere Texte für bestehende Seiten will, ist mit [Surfer](/tool/surfer-seo) oder [Frase](/tool/frase) besser bedient. Wer messen will, wie oft eine Marke in KI-Antworten vorkommt, findet mit [Profound](/tool/profound) ein darauf spezialisiertes Werkzeug für größere Budgets.''',
    },
]

out = ROOT / 'scripts' / 'pending_tools.json'
out.write_text(json.dumps(TOOLS, ensure_ascii=False, indent=2))
print(f'wrote {len(TOOLS)} record(s)')
for t in TOOLS:
    print(f'  - {t["slug"]} {t["category"]} ov={len(t["overview"])}c dsgvo={t["dsgvo"]} {t["website"]}')
