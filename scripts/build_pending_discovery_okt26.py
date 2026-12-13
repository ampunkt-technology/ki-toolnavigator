#!/usr/bin/env python3
"""Discovery batch Oct 2026: 7 notable tools missing from the catalogue.

Weighted toward the two thinnest categories (coding 15, daten-analyse 10).
All facts taken from the vendors' own current pages (see git log for sources).
"""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent

TOOLS = [
    # ---------------------------------------------------------------- sprachmodelle
    {
        'slug': 'lm-studio', 'name': 'LM Studio', 'vendor': 'LM Studio',
        'category': 'sprachmodelle',
        'tagline': 'Desktop-Programm für offene Sprachmodelle auf dem eigenen Rechner — inzwischen mit eigenem Agenten („Bionic"), lokaler Spracherkennung und optionaler Cloud. Im Grundbetrieb verlässt kein Byte das Gerät.',
        'price': 'Kostenlos (lokal, auch kommerziell) · Bionic+ 20 $/Monat für US-gehostete offene Modelle · Pro 100 $/Monat',
        'api': True, 'dsgvo': 'ja', 'origin': 'USA', 'rating': 4.6, 'reviews': 520,
        'pros': [
            'Im Grundbetrieb vollständig lokal: Modelle, Chats und Sprachtranskription verlassen den Rechner nicht',
            'Grafische Oberfläche statt Kommandozeile — der niedrigschwelligste Einstieg in offene Modelle',
            'Zwei Laufzeitumgebungen unter der Haube: llama.cpp für breite Hardware, MLX für Apple Silicon',
            'Eingebauter lokaler API-Server, der sich als Ersatz für kommerzielle Schnittstellen einbinden lässt',
            'Cloud-Nutzung ist ausdrücklich optional und läuft nach Anbieterangabe ohne Datenspeicherung',
        ],
        'cons': [
            'Brauchbare Geschwindigkeit setzt ordentliche Hardware voraus — viel Arbeitsspeicher, idealerweise eine GPU oder Apple Silicon',
            'Lokale Modelle bleiben in der Qualität hinter den großen kommerziellen Modellen zurück',
            'Das Programm selbst ist nicht quelloffen, anders als die Modelle, die es ausführt',
            'Die Cloud-Stufen laufen auf US-Servern — wer sie nutzt, verlässt den rein lokalen Betrieb',
            'Oberfläche auf Englisch, keine deutsche Fassung',
        ],
        'usecases': [
            'Vertrauliche Dokumente verarbeiten, ohne sie an einen Cloud-Anbieter zu geben',
            'Offene Modelle vergleichen und auf der eigenen Hardware ausprobieren',
            'Lokalen API-Server für eigene Anwendungen und Entwicklungsumgebungen bereitstellen',
            'Besprechungen und Diktate offline transkribieren',
        ],
        'launched': '2023-05-01', 'lastUpdated': '2026-10-11',
        'website': 'https://lmstudio.ai/', 'domain': 'lmstudio.ai',
        'cover_cue': 'A hand-drawn desktop computer tower seen from the side with a small closed padlock resting inside its open panel, and three short hairline model-cards stacked beside it; one card edge is tinted magenta. No wires leaving the frame.',
        'features': """- **Lokaler Modellbetrieb**: offene Modelle direkt in der App suchen, herunterladen und ausführen — mit **llama.cpp** und **MLX** als Laufzeitumgebungen.
- **Bionic**: der eingebaute Agent für Dokumente, Programmierarbeit, Automatisierungen und Rechnersteuerung.
- **Sprachtranskription in Echtzeit**, die laut Anbieter **lokal** verarbeitet wird und das Gerät nicht verlässt; mehrere Sprachen.
- **Lokaler API-Server**: stellt die laufenden Modelle im Netzwerk bereit, kompatibel zu gängigen Client-Bibliotheken.
- **LM Link** zur Nutzung über mehrere Geräte hinweg (im kostenlosen Tarif bis zu fünf).
- **Optionale Cloud-Modelle** als Zusatzstufe — US-gehostet, nach Anbieterangabe mit **Zero Data Retention**.
- **Windows, macOS und Linux**; dazu ein serverloser Kopflos-Betrieb für Hintergrunddienste.""",
        'pricing': """- **Free — 0 $**: lokaler Betrieb ohne Begrenzung, auch **kommerziell** nutzbar. Enthält den Bionic-Agenten, llama.cpp und MLX, die Offline-Transkription, LM Link für bis zu fünf Geräte und eine eingeschränkte Websuche.
- **Bionic+ — 20 $/Monat**: zusätzlich **US-gehostete offene Modelle** (genannt werden unter anderem Kimi K3, GLM 5.3 und DeepSeek V4 Flash), Websuche mit Seitenauswertung und vergünstigte Token-Pakete.
- **Pro — 100 $/Monat**: fünffache Nutzungsgrenzen, weitere Token-Rabatte, früher Zugang zu neuen Funktionen.
- Für Teams gibt es eine Organisationsverwaltung mit zentraler Abrechnung.
- **Wichtig**: Der kostenlose, rein lokale Betrieb ist kein Lockangebot, sondern der eigentliche Kern des Produkts.""",
        'overview': '''**LM Studio** ist der bequemste Weg, ein Sprachmodell auf dem eigenen Rechner laufen zu lassen. Wo [Ollama](/tool/ollama) von der Kommandozeile her kommt und sich an Entwicklerinnen richtet, ist LM Studio ein **Desktop-Programm mit Oberfläche**: Modelle suchen, herunterladen, laden, chatten — ohne eine Zeile Terminal.

Für dieses Verzeichnis ist das Programm aus einem Grund besonders interessant: **Im Grundbetrieb findet keine Verarbeitung bei einem Anbieter statt.** Das Modell liegt auf der Festplatte, die Berechnung läuft auf dem eigenen Prozessor oder der eigenen Grafikkarte, der Chatverlauf bleibt lokal. Das ist kein Datenschutzversprechen, dem man vertrauen muss, sondern eine Eigenschaft der Betriebsart — es gibt schlicht keine Verbindung, über die Inhalte abfließen könnten.

Unter der Haube arbeiten zwei Laufzeitumgebungen. **llama.cpp** deckt breite Hardware ab, von älteren Prozessoren bis zu NVIDIA- und AMD-Karten. **MLX** ist Apples Rahmenwerk für die eigenen Chips und holt aus einem Mac mit M-Prozessor deutlich mehr heraus als eine allgemeine Lösung. Wer sich nicht für solche Details interessiert, merkt davon nichts — die App wählt passend aus.

Technisch wertvoll, aber leicht zu übersehen, ist der eingebaute **lokale API-Server**. Er stellt die geladenen Modelle unter einer Adresse im eigenen Netz bereit, und zwar in einem Format, das zu den verbreiteten Client-Bibliotheken passt. Für Entwicklerinnen heißt das: Eine bestehende Anwendung lässt sich oft durch das Ändern einer einzigen Adresse von einem kommerziellen Dienst auf ein lokales Modell umstellen. Für Prototypen, für Arbeit mit Testdaten, die nicht nach außen dürfen, und für Umgebungen ohne Internet ist das ausgesprochen praktisch.

In der aktuellen Generation hat sich das Produkt deutlich erweitert. Es tritt jetzt unter dem Namen **Bionic** als **Agent** auf: Er bearbeitet Dokumente, hilft bei Programmieraufgaben, übernimmt Automatisierungen und kann den Rechner steuern. Dazu kommt eine **Sprachtranskription in Echtzeit**, die nach Anbieterangabe ebenfalls lokal arbeitet — Stimme und Audiodaten verlassen das Gerät nicht. Für Diktate, Gesprächsnotizen und Besprechungen ist das eine naheliegende und datenschutzfreundliche Anwendung.

Neu ist auch eine **optionale Cloud-Stufe**, und hier lohnt das genaue Hinsehen. Wer mehr Leistung braucht, als die eigene Hardware hergibt, kann große offene Modelle auf gehosteten Servern nutzen. Der Anbieter beschreibt diese Server als **in den USA gehostet** und sichert **Zero Data Retention** zu — Eingaben und Antworten werden nicht gespeichert. Das ist eine ordentliche Zusage, ändert aber den Charakter der Nutzung: Aus „nichts verlässt den Rechner" wird „Inhalte gehen an einen US-Dienstleister, der sie nicht aufbewahrt". Wer LM Studio wegen der Datenhoheit einsetzt, sollte die Cloud-Stufe bewusst meiden oder bewusst wählen — beides ist vertretbar, nur nicht versehentlich.

Deshalb steht der Eintrag auf **DSGVO „ja"**, mit derselben Begründung wie bei Ollama und anderen lokalen Werkzeugen: Der **Standardweg verarbeitet überhaupt nichts beim Anbieter**, der Drittlandanteil ist eine ausdrücklich zuschaltbare Zusatzfunktion. Dass LM Studio ein US-Unternehmen ist, spielt für den lokalen Betrieb keine Rolle, weil dabei keine personenbezogenen Daten zum Anbieter gelangen.

Die Grenzen sollte man kennen. **Hardware ist der Flaschenhals.** Ein kleines Modell läuft auf fast allem; ein großes, qualitativ überzeugendes Modell will viel Arbeitsspeicher und möglichst eine ordentliche Grafikkarte oder Apple Silicon. Auf einem gewöhnlichen Bürorechner wird die Erfahrung zäh. Und bei aller Freude über offene Modelle: In der Qualität liegen sie bei anspruchsvollen Aufgaben weiterhin hinter den großen kommerziellen Modellen, auch wenn der Abstand kleiner geworden ist. Unser Artikel [Lokale vs. Cloud-Modelle](/artikel/lokale-vs-cloud-modelle) geht auf diese Abwägung im Detail ein.

Ein Punkt, der in Empfehlungslisten oft untergeht: **LM Studio selbst ist nicht quelloffen.** Die Modelle, die es ausführt, sind es — das Programm ist kostenlos, aber proprietär. Wer vollständige Quelloffenheit bis in die Oberfläche braucht, ist mit anderen Lösungen besser bedient. Für alle anderen ist das selten ein Hindernis, weil die ausschlaggebende Eigenschaft — dass nichts das Gerät verlässt — vom Modell und der Betriebsart abhängt, nicht von der Lizenz der Oberfläche.

Die Oberfläche gibt es nur auf **Englisch**. Die Bedienung ist allerdings weitgehend selbsterklärend, und die Modelle selbst beherrschen Deutsch je nach Wahl mehr oder weniger gut.

Einordnung im Verzeichnis: LM Studio und [Ollama](/tool/ollama) lösen dieselbe Aufgabe für unterschiedliche Menschen. Ollama ist schlanker, skriptbarer und die bessere Grundlage für Server und Automatisierung. LM Studio ist das Werkzeug zum **Ausprobieren, Vergleichen und täglichen Arbeiten** — und inzwischen durch Agent und Transkription deutlich mehr als ein Modell-Betrachter. Wer offene Modelle zum ersten Mal auf dem eigenen Rechner sehen will, fängt hier an.''',
    },

    # ---------------------------------------------------------------- coding
    {
        'slug': 'cline', 'name': 'Cline', 'vendor': 'Cline', 'category': 'coding',
        'tagline': 'Quelloffener Programmier-Agent für VS Code, Terminal und eigene Produkte — ohne Abo, mit eigenen Modellschlüsseln. Rund 70.000 GitHub-Sterne und über 11 Millionen Installationen.',
        'price': 'Open Source, kostenlos für Einzelentwickler · Abrechnung nur für Modellnutzung (eigene Schlüssel oder Cline-Anbieter zum Einkaufspreis) · Enterprise auf Anfrage',
        'api': True, 'dsgvo': 'ja', 'origin': 'USA', 'rating': 4.6, 'reviews': 480,
        'pros': [
            'Kein Abonnement: Die Erweiterung ist quelloffen und kostenlos, bezahlt wird nur die tatsächliche Modellnutzung',
            'Eigene Modellschlüssel möglich — kein Zwang zu einem bestimmten Anbieter, kein Lock-in',
            'Läuft clientseitig: Quelltext geht direkt vom Rechner an das gewählte Modell, ohne Zwischenstation beim Hersteller',
            'Ein Agentenkern für Editor, Terminal und eigene Produkte, dazu ein Marktplatz für MCP-Erweiterungen',
            'Plan-Modus trennt Planung von Ausführung — Änderungen lassen sich vor dem Schreiben prüfen',
        ],
        'cons': [
            'Die Kosten sind nutzungsabhängig und dadurch schlechter planbar als ein festes Abo',
            'Ein Agent, der viele Dateien liest, verbraucht schnell viel Kontext — und damit Geld',
            'Datenschutzlage hängt vollständig vom gewählten Modellanbieter ab, nicht von Cline selbst',
            'JetBrains-Unterstützung, SSO und zentrale Verwaltung sind der kostenpflichtigen Enterprise-Stufe vorbehalten',
            'Oberfläche und Dokumentation auf Englisch',
        ],
        'usecases': [
            'Größere Umbauten im Quelltext von einem Agenten vorbereiten und prüfen lassen',
            'Fremde Codebasis erschließen: Struktur, Abhängigkeiten und Verhalten erfragen',
            'Wiederkehrende Entwicklungsaufgaben im Terminal automatisieren',
            'Eigene Werkzeuge über MCP anbinden und dem Agenten zur Verfügung stellen',
        ],
        'launched': '2024-07-01', 'lastUpdated': '2026-10-11',
        'website': 'https://cline.bot/', 'domain': 'cline.bot',
        'cover_cue': 'A hand-drawn open rectangular frame containing a small robot-arm holding a pen over three stacked file cards, with a separate key symbol resting outside the frame connected by one hairline; the key is tinted magenta.',
        'features': """- **Quelloffener Agentenkern**, nutzbar als **VS-Code-Erweiterung**, als **Kommandozeilen-Werkzeug**, als eigenständige **Desktop-App** und als **SDK** zum Einbetten in eigene Produkte.
- **Eigene Modellschlüssel (BYOK)** oder Bezug über den Cline-Anbieter **zum Einkaufspreis** — ohne Aufschlag.
- **Plan- und Ausführungsmodus**: Der Agent legt erst einen Plan vor, bevor er Dateien verändert.
- **MCP-Marktplatz** zum Anbinden eigener und fremder Werkzeuge.
- **Mehrere Projektwurzeln** in einem Arbeitsbereich.
- **Clientseitige Architektur**: Anfragen gehen vom Rechner direkt an den gewählten Modellanbieter.
- **Enterprise-Stufe** mit JetBrains-Erweiterung, SSO, Rollenrechten, zentraler Abrechnung, Protokollen und SLA.""",
        'pricing': """- **Open Source — kostenlos** für Einzelentwickler. Enthält VS-Code-Erweiterung, Kommandozeile, clientseitige Architektur, MCP-Marktplatz, mehrere Projektwurzeln und Community-Support.
- **Bezahlt wird nur die Modellnutzung** — entweder über **eigene Schlüssel** beim Anbieter der Wahl oder über den Cline-Anbieter, laut Hersteller **ohne Aufschlag auf den Einkaufspreis**.
- **ClinePass** bündelt offene Modelle in einem günstigen Monatspaket.
- **Enterprise auf Anfrage**: zusätzlich JetBrains-Erweiterung, SSO, SLA, dediziertem Support, zentraler Abrechnung, Rollenrechten, Teamverwaltung und Protokollierung.
- Kein Abonnement, keine Sitzplatzlizenz, keine Bindung an einen Modellanbieter.""",
        'overview': '''**Cline** ist ein quelloffener Programmier-Agent, der sich in erster Linie durch sein **Geschäftsmodell** von der Konkurrenz unterscheidet: Es gibt keines — jedenfalls nicht für Einzelentwickler. Die Erweiterung ist kostenlos und quelloffen, bezahlt wird ausschließlich die tatsächliche Modellnutzung, entweder über eigene Schlüssel oder über den hauseigenen Anbieter, der laut Hersteller **ohne Aufschlag** zum Einkaufspreis weitergibt.

Das ist ein anderer Zuschnitt als bei [Cursor](/tool/cursor), [Windsurf](/tool/windsurf) oder [GitHub Copilot](/tool/copilot), die feste Monatsbeträge nehmen und das Modell mitbringen. Welches Modell besser ist, hängt vom Nutzungsverhalten ab: Wer täglich stundenlang mit einem Agenten arbeitet, fährt mit einer Pauschale oft günstiger; wer gelegentlich größere Aufgaben abgibt, zahlt bei Cline nur, was anfällt — und kann jederzeit das Modell wechseln, wenn ein anderes besser oder billiger wird.

Die Verbreitung ist beachtlich. Der Anbieter nennt rund **70.000 Sterne auf GitHub** und **über 11 Millionen Installationen** über die Marktplätze hinweg. Das macht Cline zu einem der meistgenutzten quelloffenen Entwicklerwerkzeuge dieser Art.

Funktional ist das Prinzip inzwischen vertraut: Man beschreibt eine Aufgabe, der Agent liest sich in die Codebasis ein, plant, ändert Dateien, führt Befehle aus und berichtet. Zwei Eigenschaften heben Cline davon ab.

Erstens der **getrennte Planungsmodus**. Der Agent legt zunächst einen Plan vor — welche Dateien er anfassen will und warum — und setzt ihn erst nach Bestätigung um. Wer schon erlebt hat, wie ein Agent munter durch zwanzig Dateien pflügt und dabei etwas zerlegt, das vorher funktionierte, weiß diesen Zwischenschritt zu schätzen. Es ist dieselbe Idee, die auch anderswo im Verzeichnis als Freigabeschritt auftaucht, und sie ist der Unterschied zwischen einem Werkzeug und einem Risiko.

Zweitens der **eine Agentenkern für mehrere Umgebungen**. Dieselbe Maschinerie läuft als VS-Code-Erweiterung, als Kommandozeilen-Werkzeug, als eigenständige Desktop-Anwendung ohne Editor und als SDK, mit dem sich der Agent in eigene Produkte einbetten lässt. Dazu kommt ein **Marktplatz für MCP-Erweiterungen** — dem offenen Standard, über den Agenten externe Werkzeuge ansprechen. Wer dem Agenten Zugriff auf eine Datenbank, ein Ticketsystem oder einen internen Dienst geben will, findet dafür fertige Bausteine oder schreibt eigene.

Beim **Datenschutz** verdient die Architektur eine genaue Beschreibung, weil sie oft missverstanden wird. Cline arbeitet **clientseitig**: Die Anfragen gehen vom eigenen Rechner direkt an den gewählten Modellanbieter. Der Quelltext läuft also **nicht über einen Server des Herstellers**, und Cline selbst sieht die Inhalte nicht. Daraus folgt die Einstufung **DSGVO „ja"** — dieselbe Logik, die im Verzeichnis auch für [Continue](/tool/continue) und [Aider](/tool/aider) gilt.

Daraus folgt aber auch der wichtigste Satz für die Praxis: **Die Datenschutzlage bestimmt nicht Cline, sondern das Modell, das man einstellt.** Wer einen US-Anbieter ohne Auftragsverarbeitungsvertrag einträgt, hat genau dieses Problem — und Cline ändert daran nichts. Wer ein lokales Modell oder einen europäischen Anbieter einträgt, hat eine saubere Kette. Diese Wahlfreiheit ist der eigentliche Vorzug für Unternehmen in Deutschland, Österreich und der Schweiz; sie ist aber eine Verantwortung, keine Garantie.

Die Nachteile sind die Kehrseite des Modells. **Nutzungsabhängige Kosten sind schlecht planbar.** Ein Agent, der sich durch ein großes Projekt liest, verbraucht viel Kontext, und Kontext kostet. Wer das erste Mal mit einem teuren Modell eine große Codebasis durcharbeiten lässt, erlebt am Monatsende eine Überraschung. Mit Budgetgrenzen und einer bewussten Modellwahl lässt sich das steuern, aber es braucht Aufmerksamkeit, die ein Festpreis-Abo nicht verlangt.

Ebenfalls zu erwähnen: **JetBrains-Unterstützung, SSO, Rollenrechte und zentrale Abrechnung** stecken in der kostenpflichtigen Enterprise-Stufe. Für Einzelne ist das irrelevant, für ein Team mit IntelliJ oder PyCharm kann es ausschlaggebend sein. Oberfläche und Dokumentation gibt es nur auf Englisch.

Einordnung: Cline ist die naheliegende Wahl für alle, die **ihren Modellanbieter selbst bestimmen** wollen — aus Kosten-, Qualitäts- oder Datenschutzgründen — und die bereit sind, dafür auf die Bequemlichkeit eines Pauschalpreises zu verzichten. Wer lieber eine fertige, bezahlte Lösung ohne Schlüsselverwaltung möchte, ist bei [Cursor](/tool/cursor) oder [GitHub Copilot](/tool/copilot) besser aufgehoben.''',
    },

    {
        'slug': 'opencode', 'name': 'OpenCode', 'vendor': 'OpenCode', 'category': 'coding',
        'tagline': 'Quelloffener Programmier-Agent fürs Terminal, mit Anbindung an über 75 Modellanbieter inklusive lokaler Modelle. Speichert nach Anbieterangabe weder Quelltext noch Kontext.',
        'price': 'Open Source, kostenlos · Freimodelle enthalten · eigene Modellschlüssel oder bestehende ChatGPT-/Copilot-Konten nutzbar · Enterprise mit SSO und Selbstbetrieb',
        'api': True, 'dsgvo': 'ja', 'origin': 'USA', 'rating': 4.5, 'reviews': 390,
        'pros': [
            'Speichert laut Anbieter weder Quelltext noch Kontextdaten — ausdrücklich für datenschutzsensible Umgebungen gedacht',
            'Über 75 Modellanbieter inklusive lokaler Modelle, dazu Anmeldung mit bestehendem ChatGPT- oder Copilot-Konto',
            'Mehrere Agenten parallel am selben Projekt, jeder in eigener Sitzung',
            'Terminal, Desktop-App und Editor-Erweiterung aus einer Codebasis; Dokumentation auch auf Deutsch',
            'Enterprise-Variante mit Selbstbetrieb, SSO und internem KI-Gateway — Daten bleiben in der eigenen Infrastruktur',
        ],
        'cons': [
            'Terminal-zuerst gedacht: Wer eine grafische Oberfläche erwartet, muss sich umstellen',
            'Die enthaltenen Freimodelle reichen für ernsthafte Arbeit meist nicht — produktiv braucht es eigene Schlüssel',
            'Wie bei jedem BYOK-Werkzeug bestimmt der gewählte Modellanbieter die Datenschutzlage, nicht OpenCode',
            'Sehr schnelle Entwicklung: Funktionen und Befehle ändern sich häufiger als bei etablierten Werkzeugen',
            'Oberfläche auf Englisch',
        ],
        'usecases': [
            'Programmieraufgaben direkt im Terminal von einem Agenten erledigen lassen',
            'Mehrere Teilaufgaben parallel in getrennten Agentensitzungen bearbeiten',
            'In abgeschotteten Umgebungen mit lokalen Modellen arbeiten',
            'Agentensitzungen per Link teilen, um Fehler gemeinsam nachzuvollziehen',
        ],
        'launched': '2025-04-01', 'lastUpdated': '2026-10-11',
        'website': 'https://opencode.ai/', 'domain': 'opencode.ai',
        'cover_cue': 'A hand-drawn terminal window outline with three small nested session panes fanned out behind it, and a hairline bracket around the whole group marking a closed boundary; one pane border is tinted magenta.',
        'features': """- **Quelloffener Agent** für **Terminal**, **Desktop-App** und **Editor-Erweiterung**.
- **Über 75 Modellanbieter** über Models.dev, **einschließlich lokaler Modelle**; Freimodelle sind enthalten.
- **Anmeldung mit vorhandenen Konten**: ein bestehendes **GitHub-Copilot-** oder **ChatGPT-Plus/Pro-**Abonnement lässt sich mitnutzen.
- **Mehrere Sitzungen parallel** — mehrere Agenten arbeiten gleichzeitig am selben Projekt.
- **Automatische LSP-Anbindung**: Die passenden Sprachserver werden geladen, damit das Modell echte Typ- und Symbolinformationen sieht.
- **Teilbare Sitzungslinks** zum Nachvollziehen und Debuggen.
- **MCP-Server, Agent Client Protocol, Regeln, Rechte und Richtlinien** konfigurierbar.
- **Enterprise**: Selbstbetrieb, zentrale Konfiguration, **SSO** und **internes KI-Gateway**.""",
        'pricing': """- **Open Source und kostenlos.** Installation über curl, npm, bun, brew oder die Paketverwaltung der Distribution.
- **Freimodelle sind enthalten**; für ernsthafte Arbeit bindet man eigene Schlüssel ein oder nutzt ein **bestehendes ChatGPT-Plus/Pro- oder GitHub-Copilot-Abonnement**.
- **Zen** ist das optionale gehostete Modellangebot des Anbieters.
- **Enterprise** richtet sich an Organisationen, deren Quelltext die eigene Infrastruktur nicht verlassen darf: Selbstbetrieb, zentrale Konfiguration, SSO und ein internes KI-Gateway. Konditionen auf Anfrage.
- Kosten entstehen also nicht durch das Werkzeug, sondern durch die gewählten Modelle.""",
        'overview': '''**OpenCode** ist ein quelloffener Programmier-Agent, der im Terminal zu Hause ist. Der Anbieter nennt beachtliche Zahlen: über **208.000 Sterne auf GitHub**, rund **950 Mitwirkende** und mehr als **16 Millionen Entwicklerinnen und Entwickler im Monat**. Selbst mit der üblichen Vorsicht gegenüber Selbstauskünften ist das eine der größten quelloffenen Entwicklergemeinschaften in diesem Feld.

Das Grundprinzip gleicht dem von [Cline](/tool/cline) oder [Aider](/tool/aider): Man beschreibt eine Aufgabe, der Agent liest sich ein, plant, ändert Dateien und führt Befehle aus. Vier Eigenschaften machen OpenCode eigenständig.

**Erstens die Modellfreiheit.** Über die Modelldatenbank Models.dev lassen sich **mehr als 75 Anbieter** anbinden — große kommerzielle Modelle ebenso wie **lokal laufende**. Besonders praktisch: Wer bereits ein **GitHub-Copilot-** oder ein **ChatGPT-Plus/Pro-Abonnement** hat, kann sich damit anmelden und dieses Kontingent nutzen, statt ein weiteres Abo abzuschließen. Freimodelle sind enthalten, reichen für ernsthafte Arbeit aber selten aus.

**Zweitens die parallelen Sitzungen.** Man kann mehrere Agenten gleichzeitig am selben Projekt arbeiten lassen, jeder in einer eigenen Sitzung. Für größere Vorhaben ist das ein echter Unterschied: Während einer eine Testreihe repariert, kann ein zweiter eine Abhängigkeit aktualisieren. Sitzungen lassen sich zudem **per Link teilen**, was das gemeinsame Nachvollziehen eines Fehlers erheblich erleichtert.

**Drittens die automatische LSP-Anbindung.** OpenCode lädt die passenden Sprachserver und gibt dem Modell damit echte Typ-, Symbol- und Fehlerinformationen an die Hand, statt es raten zu lassen. Das klingt technisch, hat aber sehr praktische Folgen: Der Agent erfindet seltener Methoden, die es nicht gibt.

**Viertens, und für dieses Verzeichnis am wichtigsten, der Datenschutzansatz.** Der Anbieter formuliert ihn ungewöhnlich klar: OpenCode **speichere weder Quelltext noch Kontextdaten**, ausdrücklich damit es in datenschutzsensiblen Umgebungen eingesetzt werden kann. Für Organisationen, die weiter gehen müssen, gibt es eine **Enterprise-Variante mit Selbstbetrieb, zentraler Konfiguration, SSO und einem internen KI-Gateway** — der erklärte Zweck ist, dass Quelltext und Daten die eigene Infrastruktur nie verlassen.

Das begründet die Einstufung **DSGVO „ja"**, nach derselben Linie wie bei den übrigen quelloffenen, clientseitigen Werkzeugen im Verzeichnis. Und es gilt dieselbe Einschränkung wie dort, die man nicht überlesen sollte: **Das Werkzeug speichert nichts — der Modellanbieter aber möglicherweise schon.** Wer ein kommerzielles Modell einträgt, hat dessen Bedingungen. Die saubere Kette entsteht erst mit einem lokalen Modell, einem europäischen Anbieter oder einem internen Gateway. OpenCode macht diese Wahl möglich; treffen muss sie die Nutzerin.

Erfreulich für den deutschsprachigen Raum: Die **Dokumentation gibt es auch auf Deutsch**, neben rund einem Dutzend weiterer Sprachen. Die Oberfläche selbst ist englisch.

Zu den Nachteilen. OpenCode ist **terminal-zuerst** gedacht. Es gibt inzwischen eine Desktop-App und eine Editor-Erweiterung, aber die Denkweise bleibt die der Kommandozeile. Wer eine Oberfläche wie in [Cursor](/tool/cursor) erwartet, muss sich umstellen — für Menschen, die ohnehin im Terminal leben, ist genau das der Vorzug. Außerdem entwickelt sich das Projekt **sehr schnell**; Befehle und Funktionen ändern sich häufiger als bei etablierter Software, und Anleitungen aus dem Netz sind schneller veraltet, als einem lieb ist.

Einordnung im Verzeichnis: OpenCode steht neben [Cline](/tool/cline), [Aider](/tool/aider), [Continue](/tool/continue) und [Claude Code](/tool/claude-code). Gegenüber Claude Code, das an einen Anbieter gebunden ist, punktet OpenCode mit **Anbieterfreiheit und Selbstbetrieb**. Gegenüber Cline ist es stärker auf das Terminal und auf parallele Agenten ausgerichtet. Für Organisationen mit strengen Auflagen an den Verbleib des Quelltexts ist die Enterprise-Variante eine der wenigen Antworten im Markt, die diese Frage überhaupt adressiert.''',
    },

    {
        'slug': 'jules', 'name': 'Jules', 'vendor': 'Google', 'category': 'coding',
        'tagline': 'Googles asynchroner Programmier-Agent: Aufgabe an ein GitHub-Repository übergeben, Jules arbeitet in einer Cloud-VM und liefert einen fertigen Pull Request. Kostenlose Stufe mit 15 Aufgaben pro Tag.',
        'price': 'Kostenlos mit 15 Aufgaben/Tag · höhere Kontingente über die Google-AI-Pro- und -Ultra-Abonnements',
        'api': False, 'dsgvo': 'bedingt', 'origin': 'USA', 'rating': 4.2, 'reviews': 240,
        'pros': [
            'Asynchron statt im Editor: Aufgabe abgeben, weiterarbeiten, später den fertigen Pull Request prüfen',
            'Spürbar nutzbare kostenlose Stufe mit 15 Aufgaben täglich und drei gleichzeitigen Vorgängen',
            'Zuweisung direkt aus GitHub heraus über ein Label am Ticket',
            'Legt vor der Umsetzung einen Plan vor und liefert am Ende einen prüfbaren Diff statt stiller Änderungen',
            'Arbeitet in einer isolierten Cloud-VM — die lokale Entwicklungsumgebung bleibt unberührt',
        ],
        'cons': [
            'Der Quelltext wird auf Google-Infrastruktur geklont und dort verarbeitet',
            'An GitHub gebunden; andere Plattformen werden nicht bedient',
            'Keine Programmierschnittstelle — der Agent lässt sich nicht in eigene Abläufe einbetten',
            'Nur Gemini-Modelle; auf der kostenlosen Stufe zudem nicht das jeweils beste',
            'Für enge Rückkopplung beim Programmieren ungeeignet — dafür sind Editor-Agenten gemacht',
        ],
        'usecases': [
            'Abhängigkeiten aktualisieren und Versionssprünge durchziehen',
            'Fehlerberichte aus GitHub-Tickets direkt an den Agenten übergeben',
            'Fehlende Tests nachrüsten lassen, während man an anderem arbeitet',
            'Kleinere Funktionen und Aufräumarbeiten abgeben, die liegenbleiben',
        ],
        'launched': '2025-08-01', 'lastUpdated': '2026-10-11',
        'website': 'https://jules.google/', 'domain': 'jules.google',
        'cover_cue': 'A hand-drawn outbox tray with a small folded task-slip leaving it along a hairline arc, arriving at a closed envelope marked with a branch symbol; the arc is tinted magenta. Clock face faint in the background.',
        'features': """- **Asynchroner Arbeitsablauf**: Repository und Branch wählen, Aufgabe beschreiben — Jules arbeitet im Hintergrund.
- **Zuweisung aus GitHub**: Ein Ticket mit dem Label `jules` versehen genügt, um eine Aufgabe zu übergeben.
- **Isolierte Cloud-VM**: Jules klont das Repository in eine eigene virtuelle Maschine und arbeitet dort.
- **Plan vor Umsetzung**: Der Agent legt zunächst dar, welche Dateien er ändern will, und wartet auf Bestätigung.
- **Diff und Pull Request**: Am Ende steht ein prüfbarer Änderungssatz, der als Pull Request auf GitHub landet.
- **Gemini-Modelle** — auf den höheren Stufen mit Zugriff auf die jeweils aktuellsten.
- **Gestufte Kontingente** für Aufgaben pro Tag und gleichzeitige Vorgänge.""",
        'pricing': """- **Jules (kostenlos)**: **15 Aufgaben pro Tag**, **3 gleichzeitige** Vorgänge, mit Gemini 2.5 Pro.
- **Jules in Pro**: **100 Aufgaben pro Tag**, **15 gleichzeitige** Vorgänge, höherer Zugriff auf die aktuellen Modelle ab Gemini 3 Pro — enthalten im **Google-AI-Pro**-Abonnement.
- **Jules in Ultra**: **300 Aufgaben pro Tag**, **60 gleichzeitige** Vorgänge, bevorzugter Zugriff auf die aktuellen Modelle — enthalten im **Google-AI-Ultra**-Abonnement.
- Jules wird also nicht einzeln verkauft, sondern über die allgemeinen Google-KI-Abonnements abgerechnet.
- Eine Programmierschnittstelle zur Einbettung in eigene Abläufe gibt es nicht.""",
        'overview': '''**Jules** ist Googles Antwort auf eine Frage, die sich beim Programmieren mit KI aufdrängt: Muss man eigentlich daneben sitzen? Bei [Cursor](/tool/cursor), [Cline](/tool/cline) oder [Claude Code](/tool/claude-code) arbeitet man **mit** dem Agenten — man schaut zu, greift ein, korrigiert. Jules dreht das um: Man **übergibt eine Aufgabe und geht weg**.

Der Ablauf ist schnell erzählt. Man wählt ein GitHub-Repository und einen Branch, beschreibt die Aufgabe möglichst genau, und Jules klont das Projekt in eine **eigene virtuelle Maschine in der Cloud**. Dort liest der Agent sich ein und legt zunächst einen **Plan** vor: welche Dateien er anfassen will und was er vorhat. Nach der Bestätigung arbeitet er, und am Ende bekommt man einen **Diff** zur Durchsicht und daraus einen **Pull Request** auf GitHub. Besonders charmant ist der Einstieg über GitHub selbst: Ein Ticket mit dem Label `jules` zu versehen genügt, um die Aufgabe zu übergeben.

Für welche Arbeit eignet sich das? Für genau die Sorte, die niemand gern macht und die deshalb liegenbleibt: **Abhängigkeiten aktualisieren**, ein Versionssprung mit vielen kleinen Anpassungen, **fehlende Tests nachrüsten**, überschaubare Fehler beheben, Aufräumarbeiten. Der Anbieter bewirbt das selbst mit „die Programmieraufgaben, die du nicht machen willst" — eine für Produktseiten erfrischend ehrliche Positionierung.

Die **kostenlose Stufe ist ungewöhnlich brauchbar**: 15 Aufgaben pro Tag bei drei gleichzeitigen Vorgängen reichen für gelegentliche Nutzung problemlos aus. Wer mehr braucht, bekommt es nicht als eigenes Abo, sondern über die allgemeinen Google-KI-Abonnements: **Pro** hebt auf 100 Aufgaben täglich und 15 gleichzeitige Vorgänge mit besserem Modellzugriff, **Ultra** auf 300 Aufgaben und 60 gleichzeitige Vorgänge. Wer ohnehin eines dieser Abonnements hat, bekommt Jules also faktisch dazu.

Der entscheidende Punkt für dieses Verzeichnis ist aber ein anderer. **Jules klont den Quelltext auf Google-Infrastruktur und verarbeitet ihn dort.** Anders als bei clientseitigen Werkzeugen wie [Cline](/tool/cline) oder [OpenCode](/tool/opencode), bei denen der Code vom eigenen Rechner direkt an ein frei gewähltes Modell geht, ist hier der Verarbeitungsort festgelegt — und es ist nicht der eigene. Deshalb steht der Eintrag auf **DSGVO „bedingt"**, konsistent mit [Antigravity](/tool/antigravity), [Gemini](/tool/gemini) und den übrigen gehosteten Agenten im Verzeichnis.

Das ist keine Warnung vor dem Werkzeug, sondern eine Angabe zur Eignung. Für ein quelloffenes Nebenprojekt ist es belanglos. Für ein Repository mit Geschäftsgeheimnissen oder Kundendaten im Testbestand ist es eine Entscheidung, die man bewusst und mit Blick auf die vertraglichen Zusagen des eigenen Google-Vertrags treffen sollte — nicht nebenbei durch Anklicken eines GitHub-Labels. Wer diese Daten nicht aus dem Haus geben darf, braucht ein Werkzeug mit Selbstbetrieb; im Verzeichnis adressiert das etwa die Enterprise-Variante von [OpenCode](/tool/opencode).

Weitere Grenzen, die man kennen sollte. Jules ist **an GitHub gebunden** — wer GitLab, Bitbucket oder etwas Eigenes nutzt, bleibt außen vor. Es gibt **keine Programmierschnittstelle**, der Agent lässt sich also nicht in eigene Abläufe einbetten. Und es laufen ausschließlich **Gemini-Modelle**; auf der kostenlosen Stufe zudem nicht die jeweils stärksten, was bei anspruchsvollen Aufgaben spürbar ist.

Der grundsätzlichste Vorbehalt betrifft aber die Arbeitsweise selbst. Asynchrones Arbeiten ist nur dann ein Gewinn, wenn die Aufgabe **gut genug beschrieben** ist, dass sie ohne Rückfragen gelingt. Ist sie das nicht, bekommt man nach zwanzig Minuten einen Pull Request, der am Ziel vorbeigeht — und hat mehr Zeit verloren als mit einem Editor-Agenten, bei dem man nach zwei Minuten korrigierend eingreift. Jules belohnt präzise Aufgabenstellungen und bestraft vage. Für enge Rückkopplung beim Entwerfen ist es schlicht das falsche Werkzeug.

Richtig eingesetzt ist der Gewinn aber real: Man schiebt drei liegengebliebene Wartungsaufgaben an, arbeitet an etwas Wichtigem weiter und prüft später drei fertige Pull Requests. Das ist eine andere Art, mit KI zu programmieren — und für einen Teil der täglichen Arbeit die passendere.''',
    },

    {
        'slug': 'zed', 'name': 'Zed', 'vendor': 'Zed Industries', 'category': 'coding',
        'tagline': 'In Rust geschriebener, quelloffener Code-Editor mit Fokus auf Geschwindigkeit — KI ausdrücklich optional. Seit Version 1.0 (April 2026) für macOS, Windows und Linux.',
        'price': 'Personal 0 $ (dauerhaft, eigene Schlüssel unbegrenzt) · Pro 10 $/Monat · Business 30 $ je Sitz/Monat',
        'api': False, 'dsgvo': 'ja', 'origin': 'USA', 'rating': 4.6, 'reviews': 430,
        'pros': [
            'Außergewöhnlich schnell: in Rust geschrieben, GPU-beschleunigt gezeichnet, spürbar flinker als Electron-Editoren',
            'Quelloffen, und KI lässt sich komplett weglassen — der kostenlose Tarif ist ein vollwertiger Editor',
            'Fremde Agenten wie Claude Agent oder Codex CLI docken über ein offenes Protokoll direkt an',
            'Mit eigenen Modellschlüsseln unbegrenzt nutzbar, ohne Abonnement',
            'Mehrbenutzer-Zusammenarbeit im Editor ist von Anfang an eingebaut, nicht nachgerüstet',
        ],
        'cons': [
            'Erweiterungs-Ökosystem deutlich kleiner als bei VS Code — einzelne gewohnte Erweiterungen fehlen',
            'Wer die KI-Funktionen des Anbieters nutzt, verarbeitet Inhalte über US-gehostete Modelle',
            'Die Umstellung von einem eingerichteten VS-Code-Arbeitsplatz kostet Zeit',
            'Oberfläche auf Englisch, keine deutsche Fassung',
            'Teamfunktionen wie Modellrichtlinien und Rollenrechte erst im Business-Tarif',
        ],
        'usecases': [
            'Schnellen Editor für große Projekte nutzen, in denen andere Editoren träge werden',
            'Mit eigenen Modellschlüsseln oder einem lokalen Modell programmieren, ohne Abo',
            'Externe Agenten im Editor andocken, statt an einen eingebauten gebunden zu sein',
            'Gemeinsam in Echtzeit an derselben Datei arbeiten',
        ],
        'launched': '2026-04-29', 'lastUpdated': '2026-10-11',
        'website': 'https://zed.dev/', 'domain': 'zed.dev',
        'cover_cue': 'A hand-drawn lightning-bolt shape formed out of three stacked text lines inside a plain editor window outline, with a small detachable plug symbol hovering just outside the window edge; the plug is tinted magenta.',
        'features': """- **In Rust geschrieben**, mit eigener GPU-beschleunigter Oberflächenschicht — der erklärte Entwurfszweck ist **Geschwindigkeit**.
- **Quelloffen**; **KI ist optional** und lässt sich vollständig abschalten.
- **Agent Client Protocol**: externe Agenten wie **Claude Agent**, **Codex** oder **OpenCode** docken direkt im Editor an.
- **Edit Prediction** über ein hauseigenes offenes Modell, das den **nächsten Bearbeitungsschritt** vorhersagt statt nur die Zeile zu vervollständigen.
- **Eigene Modellschlüssel** im kostenlosen Tarif **unbegrenzt** nutzbar.
- **Mehrbenutzer-Zusammenarbeit** im Editor, von Beginn an eingebaut.
- **macOS, Windows und Linux** seit Version 1.0 (29. April 2026).
- Daneben entwickelt der Anbieter mit **Delta** eine eigene Mehrbenutzer-Umgebung für die Arbeit mit Agenten.""",
        'pricing': """- **Personal — 0 $, dauerhaft**: der vollständige Editor. **2.000 angenommene Edit-Vorhersagen**, darüber hinaus **unbegrenzte Nutzung mit eigenen Schlüsseln** oder externen Agenten wie Claude Agent und Codex CLI.
- **Pro — 10 $/Monat**: unbegrenzte Edit-Vorhersagen, **5 $ Modellguthaben** enthalten, darüber hinaus nutzungsabhängig.
- **Business — 30 $ je Sitz/Monat**: zusätzlich **organisationsweite Modellrichtlinien**, Steuerung der Datenverwendung, einheitliche Kostenübersicht und **Rollenrechte**. Bestellformulare ab 25 Sitzen.
- Wichtig für die Einordnung: Der kostenlose Tarif ist **kein Testzeitraum**, sondern ein dauerhaft nutzbarer Editor.""",
        'overview': '''**Zed** ist ein Code-Editor, der mit einer unmodischen These angetreten ist: **Geschwindigkeit ist ein Funktionsmerkmal.** Geschrieben in Rust, mit einer eigenen, GPU-beschleunigten Oberflächenschicht, fühlt er sich spürbar anders an als die auf Webtechnik gebauten Editoren, die den Markt beherrschen. Tastendrücke erscheinen ohne wahrnehmbare Verzögerung, große Dateien öffnen sofort. Wer täglich acht Stunden in einem Editor verbringt, merkt den Unterschied früher, als er zugeben möchte.

Hinter dem Projekt steht ein Team mit Vorgeschichte: Dieselben Leute haben zuvor den Editor Atom entwickelt. Seit dem **1.0-Release am 29. April 2026** gibt es Zed für **macOS, Windows und Linux** — die Windows-Fassung hatte lange gefehlt und war der häufigste Grund, warum Teams nicht umstellen konnten.

Für dieses Verzeichnis ist Zed aus einem anderen Grund bemerkenswert: wegen seiner **Haltung zur KI**. Der Anbieter bewirbt den Editor ausdrücklich als „**AI optional**". Der kostenlose Personal-Tarif ist kein Testzeitraum und kein Lockangebot, sondern ein **vollwertiger Editor, dauerhaft kostenlos** — inklusive der Möglichkeit, **eigene Modellschlüssel unbegrenzt** zu verwenden. Wer KI gar nicht will, schaltet sie ab. Wer sie will, bringt sein eigenes Modell mit. Beides ist vorgesehen, nicht geduldet.

Technisch am interessantesten ist das **Agent Client Protocol**. Statt einen eigenen Agenten einzubauen und die Nutzerinnen daran zu binden, hat Zed eine offene Schnittstelle geschaffen, über die **fremde Agenten im Editor andocken** — genannt werden unter anderem Claude Agent, Codex und [OpenCode](/tool/opencode). Das ist das Gegenmodell zu [Cursor](/tool/cursor) oder [Windsurf](/tool/windsurf), die Editor und Agent als Einheit verkaufen. Welcher Weg besser ist, wird sich zeigen; für die Wahlfreiheit der Anwenderinnen ist der offene jedenfalls der angenehmere.

Eine eigene KI-Funktion gibt es dennoch, und sie ist durchdacht: die **Edit Prediction**. Dahinter steht ein hauseigenes, offen verfügbares Modell, das nicht die aktuelle Zeile vervollständigt, sondern den **nächsten Bearbeitungsschritt** vorhersagt — wohin man als Nächstes springen und was man dort ändern wird. Wer eine Umbenennung an einer Stelle beginnt, bekommt die übrigen Stellen vorgeschlagen. Das ist näher an der tatsächlichen Arbeitsweise als klassische Vervollständigung.

Ebenfalls eingebaut und nicht nachgerüstet: **Mehrbenutzer-Zusammenarbeit**. Mehrere Personen können gleichzeitig in derselben Datei arbeiten, ähnlich wie man es von Textdokumenten kennt. Für Pair Programming und Einarbeitung ist das deutlich flüssiger als Bildschirmfreigabe. Daneben entwickelt der Anbieter mit **Delta** eine eigene Mehrbenutzer-Umgebung für die Arbeit mit mehreren Agenten — ein junges Produkt, das man im Auge behalten sollte.

Die Einstufung **DSGVO „ja"** folgt derselben Linie wie bei [Continue](/tool/continue), [Aider](/tool/aider) und [Cline](/tool/cline): Der Editor ist quelloffen, KI ist abschaltbar, und im kostenlosen Tarif gehen Anfragen mit **eigenen Schlüsseln** direkt an den selbst gewählten Anbieter — der Hersteller verarbeitet dabei nichts. Fairerweise gehört dazu: Wer den **Pro-Tarif mit den anbietereigenen Modellen** nutzt, verlässt diesen Pfad; dann gelten die Bedingungen eines US-Anbieters. Der Business-Tarif adressiert genau das mit organisationsweiten Modellrichtlinien und Steuerung der Datenverwendung — für Unternehmen der richtige Hebel, aber eben einer, den man ziehen muss.

Der ernsthafteste Nachteil ist das **Erweiterungs-Ökosystem**. VS Code hat über Jahre einen Marktplatz aufgebaut, den Zed nicht einholen wird; für Sprachen und Werkzeuge abseits des Mainstreams fehlt gelegentlich genau die Erweiterung, an die man sich gewöhnt hat. Dazu kommt der schlichte Umstellungsaufwand: Ein über Jahre eingerichteter Arbeitsplatz zieht nicht an einem Nachmittag um. Die Oberfläche gibt es nur auf **Englisch**.

Einordnung: Zed ist die passende Wahl für alle, denen **Geschwindigkeit und Anbieterunabhängigkeit** wichtiger sind als die größte Erweiterungssammlung — und für alle, die einen guten Editor wollen, ohne dafür ein KI-Abonnement zu kaufen. Dass man denselben Editor einmal ganz ohne KI und einmal mit einem frei gewählten Agenten betreiben kann, ist im derzeitigen Markt eine Seltenheit.''',
    },

    # ---------------------------------------------------------------- daten-analyse
    {
        'slug': 'sigma', 'name': 'Sigma', 'vendor': 'Sigma Computing', 'category': 'daten-analyse',
        'tagline': 'Analyse-Plattform mit Tabellen-Oberfläche direkt auf dem Data Warehouse — Abfragen laufen live in Snowflake, Databricks oder BigQuery, nicht in einem Zwischenspeicher. Dazu KI-Spalten und Agenten.',
        'price': 'Preis auf Anfrage, Lizenzierung nach Rolle · kostenlose Testphase',
        'api': True, 'dsgvo': 'bedingt', 'origin': 'USA', 'rating': 4.4, 'reviews': 260,
        'pros': [
            'Tabellen-Oberfläche, die Fachabteilungen ohne SQL-Kenntnisse sofort bedienen können',
            'Warehouse-first: Abfragen laufen live im eigenen Data Warehouse, es entsteht keine zweite Datenkopie',
            'Rückschreiben in die Datenbank möglich — Analyse und Planung in einem Werkzeug',
            'KI-Spalten und Chat-Element bringen Sprachmodelle direkt in die Tabelle',
            'Starke Einbettung: White-Label-Analysen lassen sich in eigene Produkte integrieren',
        ],
        'cons': [
            'Keine öffentlichen Preise — Lizenzierung nach Rolle, Konditionen nur im Vertriebsgespräch',
            'Setzt ein modernes Cloud-Data-Warehouse voraus; ohne Snowflake, Databricks & Co. ergibt der Ansatz wenig Sinn',
            'Live-Abfragen auf dem Warehouse verursachen dort Rechenkosten, die leicht unterschätzt werden',
            'Die KI-Funktionen laufen über die US-Cloud des Anbieters',
            'Oberfläche auf Englisch',
        ],
        'usecases': [
            'Fachabteilungen ohne SQL selbst auf dem Warehouse auswerten lassen',
            'Finanzplanung und Szenarien rechnen und Ergebnisse zurückschreiben',
            'Kundenspezifische Analysen in das eigene Produkt einbetten',
            'Textspalten mit Sprachmodellen anreichern, etwa für Klassifizierung oder Zusammenfassung',
        ],
        'launched': '2018-01-01', 'lastUpdated': '2026-10-11',
        'website': 'https://www.sigmacomputing.com/', 'domain': 'sigmacomputing.com',
        'cover_cue': 'A hand-drawn spreadsheet grid whose rightmost column is drawn with a dotted outline and holds three small sparkle marks, with a hairline pipe running from the grid down into a cylinder database shape; one sparkle is tinted magenta.',
        'features': """- **Tabellen-Oberfläche** auf Warehouse-Daten: Fachabteilungen arbeiten in gewohnter Zeilen-Spalten-Logik statt in SQL.
- **Warehouse-first**: Abfragen laufen **live im eigenen Data Warehouse** — Snowflake, Databricks, ClickHouse, BigQuery, Redshift und weitere —, ohne Datenkopie.
- **Rückschreiben (Write-back)** in die Datenbank: Eingaben und Planwerte fließen zurück.
- **KI-Toolkit** mit **KI-Spalten** und einem **Chat-Element**, das Sprachmodelle direkt in die Tabelle holt.
- **Agenten**, die auf Basis der hinterlegten Datenmodelle Aktionen ausführen.
- **Datenmodelle und Metrikdefinitionen** als gemeinsame Grundlage für alle Auswertungen.
- **Eingebettete Analysen** als White-Label-Bestandteil eigener Produkte, dazu pixelgenaue Berichte.""",
        'pricing': """- **Keine öffentliche Preisliste.** Die Lizenzierung erfolgt **nach Rollen** (etwa Betrachten, Erstellen, Administrieren); Konditionen nennt der Anbieter im Gespräch.
- Eine **kostenlose Testphase** ist verfügbar.
- **Zusätzlich zu bedenken**: Weil Abfragen live im eigenen Data Warehouse laufen, entstehen dort **Rechenkosten** — die tatsächlichen Gesamtkosten setzen sich aus Lizenz und Warehouse-Verbrauch zusammen. Wer das nicht einplant, erlebt beim Warehouse-Anbieter eine Überraschung.""",
        'overview': '''**Sigma** löst ein Problem, das viele Unternehmen kennen: Die Daten liegen sauber im Data Warehouse, aber die Menschen, die damit arbeiten müssten, können kein SQL. Also landen Auszüge in Tabellenkalkulationen, dort wird gerechnet, und nach drei Wochen weiß niemand mehr, welche Zahl aus welchem Stand stammt.

Der Ansatz ist so einfach wie wirkungsvoll: Sigma gibt den Fachabteilungen eine **Tabellen-Oberfläche** — Zeilen, Spalten, Formeln, Filter, Pivot —, deren Eingaben im Hintergrund aber in **SQL übersetzt und live auf dem eigenen Data Warehouse ausgeführt** werden. Snowflake, Databricks, BigQuery, Redshift und ClickHouse werden unterstützt. Die Oberfläche fühlt sich vertraut an, die Daten bleiben jedoch dort, wo sie hingehören.

Dieser **Warehouse-first-Ansatz** ist der eigentliche Unterschied zu klassischen BI-Werkzeugen, die Daten in einen eigenen Zwischenspeicher laden. Es entsteht **keine zweite Kopie**, die veralten, abweichen oder unbemerkt aus dem Berechtigungskonzept fallen kann. Zugriffsrechte und Datenhaltung bleiben beim Warehouse — und damit an einer einzigen Stelle. Für Organisationen mit ernsthaften Anforderungen an Datenhoheit ist das ein substanzieller Vorteil, der leicht übersehen wird, weil er unscheinbar klingt.

Eine zweite Besonderheit ist das **Rückschreiben**. Nutzerinnen können Werte eingeben, die in die Datenbank zurückfließen. Damit wird aus einem reinen Auswertungswerkzeug eines für **Planung**: Szenarien rechnen, Budgets fortschreiben, Prognosen anpassen. Genau an dieser Stelle greifen Fachabteilungen sonst zur Tabellenkalkulation — und genau dort entsteht der Wildwuchs.

Die **KI-Funktionen** sind pragmatisch in diese Logik eingepasst. **KI-Spalten** wenden ein Sprachmodell zeilenweise auf vorhandene Daten an — Rückmeldungen klassifizieren, Freitext zusammenfassen, Felder vereinheitlichen —, und das Ergebnis ist wieder eine Spalte, mit der sich weiterrechnen lässt. Ein **Chat-Element** erlaubt Fragen in normaler Sprache. Dazu kommen **Agenten**, die auf Grundlage der hinterlegten Datenmodelle Aktionen ausführen. Dass alles auf **gemeinsamen Metrikdefinitionen** aufsetzt, ist dabei wichtiger als es klingt: Sprachmodelle, die frei auf Rohtabellen losgelassen werden, erfinden gern eine eigene Definition von „Umsatz".

Beim **Datenschutz** ergibt sich ein zweigeteiltes Bild, das man auseinanderhalten sollte. Die **eigentlichen Daten bleiben im Warehouse** — liegt dieses in der EU, verlässt der Datenbestand die EU nicht. Die **Plattform selbst und ihre KI-Funktionen** laufen jedoch in der US-Cloud des Anbieters, und für die KI-Spalten gehen Inhalte an das dahinterliegende Modell. Daraus folgt **DSGVO „bedingt"**, konsistent mit [Hex](/tool/hex) und [ThoughtSpot](/tool/thoughtspot) im Verzeichnis. Wer Sigma einsetzt, sollte Auftragsverarbeitungsvertrag und Unterauftragsverarbeiter prüfen und sich insbesondere ansehen, welche Inhalte die KI-Spalten tatsächlich übertragen.

Die Nachteile sind klar benennbar. **Es gibt keine öffentlichen Preise**; lizenziert wird nach Rollen, verhandelt im Vertriebsgespräch — ein Vergleich im Verzeichnis ist damit nicht möglich. **Sigma setzt ein modernes Cloud-Data-Warehouse voraus**: Ohne Snowflake, Databricks oder BigQuery ergibt der gesamte Ansatz wenig Sinn, und der Aufbau eines solchen Warehouses ist ein eigenes Projekt. Und drittens, der Punkt, der in Produktvergleichen gern fehlt: **Live-Abfragen kosten Rechenzeit im Warehouse.** Wenn zweihundert Fachanwenderinnen munter filtern und pivotieren, läuft das alles gegen das Warehouse und erscheint auf dessen Rechnung. Die Gesamtkosten sind Lizenz **plus** Verbrauch; wer nur die Lizenz kalkuliert, rechnet falsch.

Einordnung im Verzeichnis: Sigma steht zwischen [Power BI Copilot](/tool/powerbi-copilot) und [ThoughtSpot](/tool/thoughtspot) auf der einen und [Databricks Genie](/tool/databricks-genie) auf der anderen Seite. Von den klassischen BI-Werkzeugen unterscheidet es die Tabellen-Bedienung samt Rückschreiben; von Genie, das eng an eine Plattform gebunden ist, die Offenheit gegenüber mehreren Warehouses. Die passendste Wahl ist Sigma dort, wo ein gutes Warehouse bereits steht und das Problem nicht die Technik ist, sondern dass die Fachabteilung nicht herankommt.''',
    },

    {
        'slug': 'tableau-next', 'name': 'Tableau Next', 'vendor': 'Salesforce',
        'category': 'daten-analyse',
        'tagline': 'Salesforces neu gebaute Analyse-Plattform auf der eigenen Cloud: semantische Schicht, Agenten statt Dashboards und Auswertungen direkt in Slack. Abrechnung seit Kurzem nach Rollen statt nach Verbrauch.',
        'price': 'Preis auf Anfrage · Lizenzierung nach Rollen · einzeln, im Tableau+-Paket oder in den Salesforce-Editionen enthalten',
        'api': True, 'dsgvo': 'ja', 'origin': 'USA', 'rating': 4.1, 'reviews': 190,
        'pros': [
            'EU-Datenresidenz über Hyperforce verfügbar — relevanter Unterschied zu den meisten US-Analyseplattformen',
            'Semantische Schicht als gemeinsame Grundlage: Kennzahlen sind einmal definiert und gelten überall',
            'Agenten liefern Hinweise aktiv, statt auf das Öffnen eines Dashboards zu warten',
            'Auswertungen und Rückfragen direkt in Slack, dort wo Entscheidungen besprochen werden',
            'Umstellung auf rollenbasierte Preise beseitigt die schwer planbare Abrechnung nach Verbrauch',
        ],
        'cons': [
            'Setzt die Salesforce-Plattform und Data 360 als Datenschicht voraus — faktisch eine Plattformentscheidung',
            'Nicht dasselbe wie das klassische Tableau: Der Umstieg ist eine Migration, keine Aktualisierung',
            'Keine öffentlichen Preise; die tatsächlichen Kosten hängen stark vom Salesforce-Vertrag ab',
            'Der volle Nutzen entsteht erst mit Salesforce-Daten — für reine Nicht-Salesforce-Landschaften überdimensioniert',
            'Erhebliches Bindungsrisiko an einen einzigen Anbieter',
        ],
        'usecases': [
            'Unternehmensweite Kennzahlen einheitlich definieren und überall gleich verwenden',
            'Bei Abweichungen und Auffälligkeiten automatisch gewarnt werden, statt sie zu suchen',
            'Datenfragen in normaler Sprache in Slack stellen und direkt weiterbearbeiten',
            'Fertige Analyse-Anwendungen für Vertrieb, Service und Marketing ausrollen',
        ],
        'launched': '2025-04-01', 'lastUpdated': '2026-10-11',
        'website': 'https://www.salesforce.com/analytics/tableau-next/', 'domain': 'tableau.com',
        'cover_cue': 'A hand-drawn layered stack of three thin horizontal plates connected by a vertical hairline spine, with a small speech bubble attached to the top plate and a bell shape beside the middle one; the bell is tinted magenta.',
        'features': """- **Tableau Semantics**: eine KI-gestützte **semantische Schicht** in Data 360 — Kennzahlen und Beziehungen werden **einmal definiert** und gelten für alle Auswertungen und Agenten.
- **Tableau Agent**: Daten aufbereiten, semantische Modelle anlegen, Fragen in normaler Sprache stellen und Visualisierungen erzeugen — im Dialog.
- **Proaktive Hinweise**: Warnungen bei Kennzahlenänderungen, Trends und Auffälligkeiten, ohne dass jemand ein Dashboard öffnet.
- **Tableau Next in Slack**: Kennzahlen, Visualisierungen und Rückfragen direkt im Kanal, inklusive Kurzberichten durch den Slackbot.
- **Native Agentforce-Integration** — Analysen werden Teil agentischer Abläufe.
- **Fertige Analyse-Anwendungen** für Vertrieb, Service, Marketing und Branchen, auf Basis des Customer-360-Semantikmodells.
- **API-first und zusammensetzbar**; Datenanbindung über Data 360 an Snowflake, BigQuery, Redshift, Databricks und weitere.
- Läuft auf **Hyperforce**, der Salesforce-Infrastruktur mit **EU-Datenresidenz-Option**.""",
        'pricing': """- **Keine öffentliche Preisliste.** Vertrieb und Konditionen laufen über Salesforce.
- **Rollenbasierte Lizenzierung**: Der Anbieter hat die frühere **verbrauchsabhängige Abrechnung** (Flex Credits) für Datenabfragen, Transformationen und agentische Analysen **abgeschafft**. Für Datendienste können weiterhin Credits anfallen.
- **Drei Bezugswege**: einzeln, gebündelt mit Tableau Cloud im **Tableau+-Paket**, oder bereits enthalten in den größeren Salesforce-Editionen (Core, Advanced, Max) für Sales, Service und Branchenlösungen.
- Das klassische **Tableau Cloud / Tableau Server** bleibt daneben bestehen und wird weiterentwickelt.""",
        'overview': '''**Tableau Next** ist nicht die nächste Version von Tableau, und dieses Missverständnis sollte man gleich zu Beginn ausräumen. Es ist eine **neu gebaute Analyse-Plattform**, die auf der Salesforce-Infrastruktur läuft und als Datenschicht **Data 360** verwendet. Das klassische Tableau Cloud und Tableau Server bestehen daneben weiter und werden laut Anbieter weiterentwickelt — aber ein Wechsel zu Tableau Next ist eine **Migration**, keine Aktualisierung.

Die zugrunde liegende These ist bemerkenswert selbstkritisch für ein Unternehmen, das sein Geld mit Dashboards verdient hat: **Dashboards seien das falsche Grundmodell.** Jemand muss sie öffnen, lesen und die richtige Frage bereits im Kopf haben. Tableau Next setzt stattdessen auf **Agenten, die von sich aus melden** — wenn eine Kennzahl kippt, ein Trend dreht oder eine Auffälligkeit auftaucht.

Das technische Fundament dafür ist **Tableau Semantics**, eine semantische Schicht in Data 360. Dort wird **einmal** festgelegt, was „Umsatz", „aktiver Kunde" oder „Abwanderungsquote" bedeutet, wie die Datenobjekte zusammenhängen und welche Formel gilt. Alle Auswertungen und alle Agenten greifen darauf zu. Wer die ewigen Diskussionen kennt, in denen Vertrieb und Controlling mit unterschiedlichen Umsatzzahlen in dieselbe Sitzung kommen, erkennt den Wert sofort. Und für KI-Agenten ist diese Schicht die Voraussetzung dafür, dass sie überhaupt verlässlich antworten können — ohne sie raten Sprachmodelle, was eine Spalte bedeutet.

Darauf setzt der **Tableau Agent** auf: Daten aufbereiten, semantische Modelle anlegen, Fragen in normaler Sprache stellen, Visualisierungen erzeugen — alles im Dialog. Durch die native Verzahnung mit [Agentforce](/tool/agentforce) werden Analysen Teil agentischer Abläufe: Eine Kennzahl signalisiert Risiko, ein Vorgang wird eskaliert, und beides passiert in derselben Umgebung.

Praktisch am überzeugendsten ist die **Slack-Anbindung**. Kennzahlen und Visualisierungen landen direkt im Kanal, Rückfragen stellt man dort, wo ohnehin über die Zahlen gesprochen wird, und der Slackbot liefert Kurzberichte von sich aus. Das adressiert ein reales Problem: Zwischen „die Zahl steht in einem Dashboard" und „die Zahl ist im Gespräch angekommen" liegen in vielen Organisationen Tage.

Für dieses Verzeichnis ist ein Punkt besonders relevant: Tableau Next läuft auf **Hyperforce**, und damit ist **EU-Datenresidenz verfügbar**. Das ist der entscheidende Unterschied zu den meisten US-Analyseplattformen und der Grund für die Einstufung **DSGVO „ja"** — konsistent mit [Agentforce](/tool/agentforce), das im Verzeichnis aus demselben Grund so bewertet ist. Zwei Einschränkungen gehören allerdings dazu: Salesforce ist ein **US-Unternehmen**, und die EU-Residenz ist eine **Option, die man wählen und vertraglich festhalten muss** — sie stellt sich nicht von selbst ein. Wer darauf angewiesen ist, klärt das vor der Unterschrift und nicht danach.

Erfreulich ist eine Änderung beim Preismodell: Der Anbieter hat die **verbrauchsabhängige Abrechnung** für Datenabfragen, Transformationen und agentische Analysen **abgeschafft** und auf **rollenbasierte Lizenzen** umgestellt. Verbrauchsmodelle in der Analytik haben einen üblen Nebeneffekt — Fachabteilungen hören auf, Fragen zu stellen, weil jede Abfrage Geld kostet. Genau das untergräbt den Zweck. Für Datendienste können weiterhin Credits anfallen, der Hauptbetrieb ist aber planbar geworden.

Die Nachteile sind substanziell und sollten eine Entscheidung mitprägen. Tableau Next **setzt die Salesforce-Plattform voraus**. Data 360 ist die Datenschicht, und ohne sie ergibt das Produkt wenig Sinn. Fremde Datenquellen lassen sich zwar anbinden — Snowflake, BigQuery, Redshift, Databricks und weitere —, der volle Nutzen entsteht aber mit Salesforce-Daten. Für ein Unternehmen, das nicht ohnehin tief im Salesforce-Ökosystem steckt, ist das eine **Plattformentscheidung**, keine Werkzeugwahl, mit entsprechendem **Bindungsrisiko**.

Dazu kommt: **Keine öffentlichen Preise.** Tableau Next wird einzeln, im Tableau+-Paket oder als Bestandteil der größeren Salesforce-Editionen verkauft. Was es tatsächlich kostet, hängt so stark vom bestehenden Vertrag ab, dass eine allgemeine Angabe nicht möglich ist.

Einordnung: Für Organisationen, die bereits auf Salesforce stehen, ist Tableau Next die naheliegende Fortschreibung — mit dem seltenen Vorzug verfügbarer EU-Datenresidenz. Wer eine offene Analyseplattform über eine heterogene Datenlandschaft sucht, ist mit [Sigma](/tool/sigma), [Databricks Genie](/tool/databricks-genie) oder [Power BI Copilot](/tool/powerbi-copilot) meist besser bedient, je nachdem, wo die Daten liegen.''',
    },
]

out = ROOT / 'scripts' / 'pending_tools.json'
out.write_text(json.dumps(TOOLS, ensure_ascii=False, indent=2))
print(f'wrote {len(TOOLS)} record(s) to {out.relative_to(ROOT)}')
for t in TOOLS:
    print(f'  - {t["slug"]:14} {t["category"]:16} ov={len(t["overview"]):5}c  dsgvo={t["dsgvo"]:8} {t["website"]}')
