#!/usr/bin/env python3
"""Build scripts/pending_tools.json with Yap (on-device dictation for Mac/Windows)."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent

TOOLS = [
    {
        'slug': 'yap', 'name': 'Yap', 'vendor': 'O-mega Enterprise Inc.',
        'category': 'produktivitaet',
        'tagline': 'Diktierwerkzeug für Mac und Windows: Taste halten, sprechen, loslassen — der bereinigte Text landet mit Satzzeichen direkt im offenen Programm. Die Spracherkennung läuft auf dem Gerät, Audio wird nicht hochgeladen.',
        'price': '3 Tage kostenlos ohne Zahlungskarte · danach 10 Tage Testphase mit Karte · 6,90 $/Monat oder 69 $/Jahr, ein Abo für alle Geräte',
        'api': False, 'dsgvo': 'ja', 'origin': 'k. A.', 'rating': 4.4, 'reviews': 55,
        'pros': [
            'Spracherkennung läuft vollständig auf dem Gerät — Audio und Text erreichen den Anbieter nicht',
            'Schreibt direkt ins laufende Programm statt in ein eigenes Fenster: kein Umweg über Kopieren und Einfügen',
            'Bereinigt beim Schreiben: Satzzeichen werden gesetzt, Füllwörter wie „ähm" entfallen',
            'Ein Abo für Mac, Windows, iPhone und Android; dazu eine Browser-Erweiterung, die gar keine Daten erhebt',
            'Außergewöhnlich detaillierte Datenschutzerklärung, die pro Programmvariante aufschlüsselt, was gesendet wird — inklusive der Angabe, dass der Modell-Download die IP-Adresse an Dritte preisgibt',
            'Kostenloses Online-Diktat ohne Anmeldung, das Whisper lokal im Browser ausführt',
        ],
        'cons': [
            'Kein Impressum und keine Firmenanschrift auffindbar — die AGB verweisen auf „das Recht am Sitz" des Anbieters, ohne diesen zu nennen',
            '„Offline" gilt nur eingeschränkt: Das Diktat läuft lokal, die Lizenzprüfung braucht regelmäßig Internet, offline sind höchstens 24 Stunden möglich',
            'Die Mac-App-Store-Fassung darf technisch nicht in fremde Programme schreiben und kann Text nur in die Zwischenablage legen',
            'Auf dem Mac nur Apple Silicon; ältere Intel-Macs werden nicht unterstützt',
            'Junges Produkt im Versionsstand 0.7.x, ohne unabhängige Testberichte',
            'Oberfläche und Rechtstexte auf Englisch',
        ],
        'usecases': [
            'E-Mails und Chat-Nachrichten sprechen statt tippen, direkt in Outlook, Gmail, Slack oder Teams',
            'Längere Prompts für ChatGPT oder Claude einsprechen, statt sie zu verkürzen',
            'Erste Textentwürfe und Notizen am Stück diktieren und danach überarbeiten',
            'Weiterarbeiten bei Handgelenksbeschwerden oder RSI, ohne die Tastatur zu belasten',
        ],
        'launched': '2026-05-01', 'lastUpdated': '2026-10-18',
        'website': 'https://yapapp.cc/', 'domain': 'yapapp.cc',
        'logo_url': 'https://raw.githubusercontent.com/founden-bot/yap-releases/main/press/yap-icon-256.png',
        'cover_cue': 'A hand-drawn microphone outline on the left joined by a short hairline to a plain text cursor blinking inside an empty input field on the right, with a small closed boundary bracket drawn around both; the cursor is tinted magenta. Generous white space.',
        'features': """- **Eine Taste**: Fn gedrückt halten, sprechen, loslassen — der Text erscheint dort, wo der Cursor steht.
- **Funktioniert in jedem Programm**: E-Mail, Chat, Textverarbeitung, Browser, Terminal, KI-Chat. Kein eigener Schreibbereich.
- **Erkennung auf dem Gerät**: Die Spracherkennung läuft lokal; **Audio wird nicht hochgeladen**.
- **Automatische Bereinigung**: Satzzeichen werden gesetzt, Zögerlaute entfernt, die gewählten Wörter bleiben erhalten.
- **25 Sprachen**, während des Sprechens erkannt — Deutsch inbegriffen.
- **Mac, Windows, iPhone und Android** mit **einem Abo**; auf dem Telefon als Tastatur.
- **Browser-Erweiterung** für Chrome, Edge und Firefox, die laut Anbieter **keinerlei Daten erhebt**.
- **Lokaler Diktatverlauf**, der das Gerät nicht verlässt und jederzeit löschbar ist.
- **Kostenloses Online-Diktat** unter /online-dictation: führt ein **Whisper-Modell im Browser** aus, ohne Anmeldung, bis zu zwei Minuten je Aufnahme.
- Systemvoraussetzungen: **macOS mit Apple Silicon**, **Windows 10 oder 11 (64 Bit)**.""",
        'pricing': """- **3 Tage kostenlos**, **ohne Zahlungskarte**. Laut Preisseite wird dafür ein kostenloses Konto in der App angelegt; die Datenschutzerklärung beschreibt, dass die Freitage bereits vor dem Bestehen eines Kontos starten und dabei **weder E-Mail noch Audio noch Gerätekennung** übertragen werden.
- Danach **10 Tage Testphase mit Karte** auf einem der beiden Tarife; die App schaltet sich selbst frei. Wer vor Ende kündigt, zahlt nichts.
- **Monatlich 6,90 $** oder **jährlich 69 $** (Ersparnis 13,80 $). Beide Tarife enthalten denselben Funktionsumfang.
- **Ein Abo für alle Geräte** — Mac, Windows, iPhone und Android.
- **Empfehlungsprogramm**: Wer über einen Einladungslink kommt, bekommt 30 Tage Testphase; die einladende Person erhält 6,90 $ Guthaben.
- **Nach Ablauf** pausiert nur das neue Diktieren. Der bestehende lokale Verlauf bleibt lesbar, kopierbar und löschbar.
- Abrechnung über **Stripe**; die **Mac-App-Store-Fassung** wird dagegen über das Apple-Konto abgerechnet.""",
        'overview': '''**Yap** macht eine einzige Sache, und die konsequent: Man hält eine Taste, spricht, lässt los — und der Text steht dort, wo der Cursor war. Kein eigenes Fenster, kein Kopieren, kein Einfügen. Was im Mailprogramm, im Chat, im Dokument oder im KI-Chat gerade offen ist, bekommt den Text direkt.

Der Reiz liegt im Tempo. Der Anbieter rechnet vor, dass Sprechen rund dreimal schneller geht als Tippen, und belegt das mit zwei zitierten Quellen — 153 Wörter pro Minute beim Spracheingeben gegenüber etwa 52 beim durchschnittlichen Tippen. Dass eine Produktseite ihre Vergleichszahlen mit Fußnoten versieht und beim Geschwindigkeitsvergleich mit Wettbewerbern ausdrücklich dazuschreibt, dass deren Werte aus deren eigenen Seiten stammen und der eigene Median auf einem aktuellen Mac gemessen wurde, ist bemerkenswert. Ältere Macs, heißt es dort nüchtern, brauchen länger.

Entscheidend für die Brauchbarkeit ist aber nicht die Erkennung allein, sondern die **Nachbereitung**. Rohe Transkription liefert eine Wortwand ohne Satzzeichen, gespickt mit „ähm" — und das Aufräumen frisst den Zeitgewinn wieder auf. Yap setzt Satzzeichen, entfernt Zögerlaute und lässt die gewählten Formulierungen stehen. Genau an dieser Lücke scheitern die eingebauten Diktierfunktionen der Betriebssysteme regelmäßig.

Für dieses Verzeichnis ist jedoch ein anderer Punkt der wichtigste: **Die Spracherkennung läuft auf dem Gerät.** Das ist keine Marketingfloskel, sondern in der Datenschutzerklärung technisch so genau aufgeschlüsselt, wie man es selten sieht. Die Mac-App transkribiert lokal und lädt kein Audio hoch. Eine Aufnahme wird überhaupt nur dann zwischengespeichert, wenn man sie mit Esc abbricht, und auch dann nur lokal bis der Text fertig ist. Der fertige Text landet in einer **lokalen Verlaufsdatenbank, die nicht mit Servern abgeglichen wird**.

Was tatsächlich zum Anbieter geht, ist erstaunlich wenig und wird einzeln benannt: Beim ersten Start meldet die Installation den Beginn der Freitage — gespeichert werden eine zufällige Installationskennung, der Hash eines selbst erzeugten Geheimnisses, das Betriebssystem, Beginn und Ende der Freitage und ein **verschlüsselter Hash der Netzwerkadresse, ausdrücklich nicht die Adresse selbst**, nur um Mehrfachnutzung zu begrenzen. Keine E-Mail, kein Audio, kein Text, kein Gerätename, keine Hardwarekennung. Bei einem Abo kommen Konto, Abostatus und eine zufällige Gerätekennung dazu; auch die Abfragen zur Laufzeitprüfung übertragen **kein Audio und keinen Text**. Bezahlt wird über Stripe.

Deshalb steht der Eintrag auf **DSGVO „ja"** — nach derselben Linie, die im Verzeichnis für [Ollama](/tool/ollama), [LM Studio](/tool/lm-studio) und andere lokal arbeitende Werkzeuge gilt: **Die eigentlichen Inhalte werden beim Anbieter gar nicht verarbeitet.** Dazu kommt eine Datenschutzerklärung mit Rechtsgrundlagen für den EWR, Betroffenenrechten, Beschwerderecht bei der Aufsichtsbehörde und Standardvertragsklauseln für Übermittlungen.

Ein Vorbehalt gehört trotzdem deutlich hierher, und er betrifft nicht die Technik: **Ein Impressum und eine Firmenanschrift sind nirgends zu finden.** Als Anbieter firmiert die **O-mega Enterprise Inc.**, die Nutzungsbedingungen verweisen auf „das Recht am Sitz" dieses Unternehmens — welcher Sitz das ist, steht weder dort noch in der Datenschutzerklärung noch auf der Über-uns-Seite. Als Kontakt gibt es eine E-Mail-Adresse. Für ein kostenpflichtiges Abo mit Verbraucherinnen im deutschsprachigen Raum ist das eine echte Lücke. Sie ändert die Einstufung hier nicht, weil die heiklen Daten — Stimme und diktierter Text — das Gerät nachweislich nicht verlassen und die wenigen übertragenen Angaben minimal und dokumentiert sind. Wer das Werkzeug betrieblich einsetzt, sollte den Sitz vor dem Abschluss erfragen.

Zwei Einschränkungen betreffen die Praxis. Erstens ist **„offline" nur die halbe Wahrheit**: Das Diktieren selbst braucht kein Netz, die Lizenzprüfung aber schon. Der Anbieter schreibt offen, dass Internet für den ersten Start, die Freischaltung und **regelmäßige Zugriffsprüfungen** nötig ist und der Offline-Betrieb **höchstens 24 Stunden** trägt. Für den Flug oder den Zug reicht das; für einen dauerhaft getrennten Rechner nicht.

Zweitens gibt es **zwei Mac-Fassungen mit unterschiedlichem Verhalten**. Die von der Website geladene schreibt über die macOS-Bedienungshilfen direkt in das aktive Textfeld — so ist das Produkt gedacht. Die Fassung aus dem **Mac App Store** darf das aus Plattformgründen nicht und kann den Text nur in die **Zwischenablage** legen, aus der man ihn selbst einfügt. Dafür rechnet sie über das Apple-Konto ab und nimmt überhaupt keinen Kontakt zu den Servern des Anbieters auf. Wer die Bequemlichkeit will, lädt von der Website; wer die größtmögliche Abschottung will, nimmt den App Store.

Erwähnenswert ist schließlich das **kostenlose Online-Diktat** unter /online-dictation. Es führt ein **Whisper-Modell von OpenAI direkt im Browser** aus — das Modell wird einmalig geladen (rund 80 MB, mit Grafikbeschleunigung etwa 165 MB) und zwischengespeichert, Aufnahmen laufen bis zu zwei Minuten, ohne Anmeldung und ohne Mengenbegrenzung. Audio und Text bleiben im Tab und sind nach dem Schließen weg. Das ist ein brauchbarer Weg, die Erkennungsqualität vor einem Abo zu prüfen. Die Browser-Erweiterung für Chrome, Edge und Firefox arbeitet nach demselben Prinzip und erhebt laut Anbieter **überhaupt keine Daten**.

Einordnung im Verzeichnis: Yap ist kein Besprechungsprotokollant wie [Klang](/tool/klang), [Otter.ai](/tool/otter) oder [Granola](/tool/granola) und kein Audiostudio wie [Descript](/tool/descript) — es ist eine **Eingabemethode**. Die nächsten Verwandten sind die Diktierfunktionen von macOS und Windows, gegenüber denen der Unterschied in der Textbereinigung und in der Geschwindigkeit liegt. Wer viel schreibt, unter Handgelenksbeschwerden leidet oder regelmäßig lange Prompts eintippt, bekommt hier für knapp sieben Dollar im Monat ein Werkzeug, dessen Datenschutzversprechen man ausnahmsweise nicht glauben muss, weil es an der Architektur hängt.''',
    },
]

out = ROOT / 'scripts' / 'pending_tools.json'
out.write_text(json.dumps(TOOLS, ensure_ascii=False, indent=2))
print(f'wrote {len(TOOLS)} record(s) to {out.relative_to(ROOT)}')
for t in TOOLS:
    print(f'  - {t["slug"]:8} {t["category"]:14} ov={len(t["overview"])}c  dsgvo={t["dsgvo"]}  {t["website"]}')
