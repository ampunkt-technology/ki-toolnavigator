#!/usr/bin/env python3
"""Seed editorial article: 'Understanding AI: KI-Mathematik zum Zuschauen'.
Creates Post + Article element + generates cover via Nano Banana.
Idempotent: skips if slug already exists.
"""
import requests, urllib3
from pathlib import Path

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
ROOT = Path(__file__).resolve().parent.parent
ENV = {l.split('=',1)[0].strip(): l.split('=',1)[1].strip()
       for l in (ROOT/'.env').read_text().splitlines() if '=' in l and not l.startswith('#')}
BASE, SITE = ENV['BASEURL'], ENV['SITE']

ARTICLE = {
    'slug': 'understanding-ai-youtube',
    'title': 'Understanding AI: KI-Mathematik zum Zuschauen',
    'category': 'Grundlagen',
    'author': 'Redaktion',
    'date': '2026-10-29',
    'readTime': 8,
    'toc': [
        'Offenlegung vorab',
        'Worum es auf dem Kanal geht',
        'Das Format: acht Kapitel, eine Viertelstunde',
        'Die Serien im Überblick',
        'Für wen sich das lohnt — und für wen nicht',
        'Fazit',
    ],
    'lead': (
        'Der YouTube-Kanal „Understanding AI“ erklärt, wie moderne KI unter der Haube funktioniert — '
        'mit der echten Mathematik, Schritt für Schritt animiert. Eine Einordnung, was die Serien '
        'leisten, wem sie helfen und wo ihre Grenzen liegen.'
    ),
    'content': """## Offenlegung vorab

> **Hinweis in eigener Sache:** „Understanding AI“ wird von Andreas Stöckl betrieben, der auch hinter dem KI-Toolnavigator steht. Dieser Artikel ist deshalb keine unabhängige Besprechung, sondern eine Vorstellung aus erster Hand. Wir haben versucht, ihn so nüchtern zu schreiben, wie wir es bei fremden Angeboten tun — inklusive der Grenzen. Ein Video des Kanals ist bereits im Artikel über [KI-Wasserzeichen](/artikel/ki-wasserzeichen) verlinkt.

## Worum es auf dem Kanal geht

Die meisten Erklärvideos zu Künstlicher Intelligenz bewegen sich an einem von zwei Enden: Entweder bleiben sie bei Metaphern — „das Modell hat viel gelesen und rät das nächste Wort“ —, oder sie sind Vorlesungsmitschnitte, die ein Informatikstudium voraussetzen. Dazwischen ist erstaunlich wenig Platz.

[Understanding AI](https://www.youtube.com/@understanding-ai-anim) versucht genau diese Lücke zu füllen. Der Anspruch steht in der Kanalbeschreibung: zeigen, wie moderne KI **tatsächlich** funktioniert, **mit der echten Mathematik**. Jede Formel wird auf dem Bildschirm Schritt für Schritt entwickelt. Vorausgesetzt werden kein Vorwissen in maschinellem Lernen, sondern Neugier und ein wenig lineare Algebra.

Stand Ende Oktober 2026 umfasst der Kanal **41 Videos** und rund **35.000 Abonnentinnen und Abonnenten**. Die Videos sind **auf Englisch**.

## Das Format: acht Kapitel, eine Viertelstunde

Alle Animationen entstehen mit **Manim**, der Animationsbibliothek, die ursprünglich für den Mathematik-Kanal 3Blue1Brown entwickelt wurde. Es gibt keine Stockbilder und keine bunten Symbolgrafiken von leuchtenden Gehirnen — stattdessen Vektoren, die sich drehen, Matrizen, die sich multiplizieren, und Wahrscheinlichkeiten, die sich über ein Vokabular verteilen.

Der Aufbau ist für YouTube ungewöhnlich diszipliniert. Jede Serie ist ein **kompakter Film von etwa 15 Minuten in acht Kapiteln**, der für sich allein verständlich ist. Zusammen ergeben die Serien ein zusammenhängendes Bild davon, wie heutige KI-Systeme aufgebaut sind. Dazu kommen kurze Clips, die eine einzelne Frage in unter einer Minute beantworten — etwa, woraus ein einzelnes „Wort“ eines Sprachmodells eigentlich besteht. Und ja, laut Beschreibung kommt auch eine Katze vor.

## Die Serien im Überblick

Die Inhalte sind in drei Playlists geordnet.

**Understanding AI — die Grundlagenserie** behandelt die Bausteine von Sprachmodellen und angrenzenden Verfahren: wie große Sprachmodelle trainiert werden und Text erzeugen, wie Wörter zu Vektoren werden, wie [Transformer mit Attention einen Satz lesen](https://www.youtube.com/watch?v=iN59u3P1lak), wie [Retrieval-Augmented Generation](/artikel/rag-erklaert) Fragen aus eigenen Dokumenten beantwortet, wie Agenten planen und handeln und wie sich Themen in großen Textmengen automatisch finden lassen. Eine eigene Folge widmet sich der [Matrizenmultiplikation](https://www.youtube.com/watch?v=q3xw2PZObU0) — der Rechenoperation, auf der praktisch alles andere aufsetzt.

**Understanding Visual AI** dreht sich um Bilder und Video: [Objekterkennung und Segmentierung](https://www.youtube.com/watch?v=gmtJlE_GlJE), [Diffusionsmodelle](https://www.youtube.com/watch?v=6w5CA_Eo5dA), die Bilder aus Rauschen erzeugen, [Text-zu-Bild](https://www.youtube.com/watch?v=fNeWGXbMdWc), [Videogenerierung](https://www.youtube.com/watch?v=6dvCHukn13k) und zuletzt [KI-Bildbearbeitung](https://www.youtube.com/watch?v=eqgjI4kN0RQ). Wer den Artikel [KI-Bildgenerierung: Von Diffusion zu Video](/artikel/ki-bildgenerierung) gelesen hat, findet hier die Mechanik dahinter in Bewegung.

**AI in Practice** wendet sich konkreten Einsatzszenarien zu, etwa der [automatischen Sortierung von Support-E-Mails](https://www.youtube.com/watch?v=gvPOqLrTUEM), der [visuellen Qualitätsprüfung in der Fertigung](https://www.youtube.com/watch?v=aEOL4ySwgdQ) oder [Agent Skills](https://www.youtube.com/watch?v=Is_VxRLqLck), mit denen Claude und andere Agenten neue Fachkompetenz erlernen.

Daneben greift der Kanal gelegentlich aktuelle Entwicklungen auf — zuletzt die Frage, was hinter [OpenAIs 722 maschinell erzeugten Mathematik-Beweisen](https://www.youtube.com/watch?v=8lkelsSTUgk) steckt. Diese Folgen sind naturgemäß schneller gealtert als die Grundlagenserien.

## Für wen sich das lohnt — und für wen nicht

**Geeignet** ist der Kanal für alle, die mit KI-Werkzeugen arbeiten und verstehen wollen, *warum* sie sich so verhalten, wie sie es tun: weshalb ein Sprachmodell halluziniert, warum ein RAG-System die falsche Textstelle findet, warum ein Bildgenerator Hände falsch zeichnet. Für Lehrende ist das Format interessant, weil die Folgen in sich geschlossen sind und sich einzeln im Unterricht einsetzen lassen. Wer in einem Unternehmen über KI-Projekte entscheidet, bekommt ein belastbareres Bild als aus Produktpräsentationen.

**Weniger geeignet** ist er in drei Fällen, die man ehrlich benennen sollte:

- **Wer kein Englisch versteht**, hat derzeit keine Alternative — eine deutsche Fassung gibt es nicht. Untertitel helfen, ersetzen aber die gesprochene Erklärung bei mathematischen Herleitungen nur eingeschränkt.
- **Wer Formeln grundsätzlich meidet**, wird sich schwertun. Die Mathematik ist kein Beiwerk, sondern der Kern. Sie wird zwar langsam aufgebaut, aber sie wird aufgebaut.
- **Wer eine Werkzeugberatung sucht**, ist falsch. Die Videos erklären Verfahren, keine Produkte. Welches Tool für welche Aufgabe taugt und wie es mit Datenschutz aussieht, ist die Aufgabe dieses [Verzeichnisses](/verzeichnis), nicht des Kanals.

Ein weiterer Punkt: Die Reichweite der einzelnen Folgen schwankt stark. Kurze Clips erreichen Zehntausende Aufrufe, manche der langen Serienfolgen bislang nur wenige Hundert. Das sagt nichts über die Qualität, zeigt aber, dass es sich um einen jungen Kanal handelt, dessen Grundlagenfolgen noch nicht das Publikum gefunden haben, das sie ansprechen.

## Fazit

„Understanding AI“ ist für Menschen gemacht, die sich mit der üblichen Metaphern-Erklärung nicht zufriedengeben, aber auch kein Studium nachholen wollen. Die Stärke liegt in der Konsequenz des Formats: echte Formeln, sauber animiert, in Viertelstunden-Portionen, die man einzeln anschauen kann. Die Grenzen liegen in der Sprache und im mathematischen Anspruch.

Als Ergänzung zu den Artikeln hier eignen sich besonders die Folgen zu [Transformern](https://www.youtube.com/watch?v=iN59u3P1lak), [Diffusionsmodellen](https://www.youtube.com/watch?v=6w5CA_Eo5dA) und Retrieval-Augmented Generation — sie zeigen in Bewegung, was im Text nur beschrieben werden kann. Wer sich für die Frage interessiert, was ein [Reasoning-Modell](/artikel/reasoning-modelle) beim „Nachdenken“ eigentlich tut, findet in der Grundlagenserie die Bausteine, auf denen das aufsetzt.""",
}

CONTENT_CUE = (
    'A hand-drawn small screen frame containing three arrows (vectors) radiating from one origin point, '
    'one of them mid-rotation with a faint dotted arc showing its motion, beside it a tiny 2x2 grid of '
    'empty brackets like a matrix; the rotating arrow is tinted magenta. Generous white space, no text.'
)

STYLE_PREAMBLE = (
    "Editorial magazine illustration in a muted, hand-drawn style. "
    "Off-white paper background (#FAF8F5), deep ink black linework (#17140F), "
    "a single magenta accent color (#A01E78). "
    "1-pixel hairline strokes, no drop shadows, no gradients, no photorealism, "
    "no 3D rendering. Flat composition with generous negative space, "
    "reminiscent of a 1970s serif-typography editorial or a German tech magazine. "
    "Subject should be rendered as simple, abstract symbols or small vignettes, "
    "not as realistic imagery. No text, no letters, no logos in the image. "
    "Aspect ratio 16:9, composition slightly offset to the left."
)

# ---- Login ----
r = requests.post(f'{BASE}/auth/login',
    data={'grant_type':'password','username':ENV['EMAIL'],'password':ENV['PW']},
    headers={'Content-Type':'application/x-www-form-urlencoded'}, verify=False)
H = {'Authorization': f'Bearer {r.json()["access_token"]}', 'Content-Type':'application/json'}
print('✓ Logged in')

cts = requests.get(f'{BASE}/{SITE}/contenttypes/', headers=H, verify=False).json()
article_ct = next(c for c in cts if c.get('display_identifier') == 'article')
ART_CT_ID = article_ct['id']

items, page = [], 1
while True:
    rj = requests.get(f'{BASE}/{SITE}/elements/?type_id={ART_CT_ID}&size=200&page={page}', headers=H, verify=False).json()
    items += rj.get('items', [])
    if not rj.get('has_next'): break
    page += 1
existing = next((el for el in items if el['data'].get('slug') == ARTICLE['slug']), None)

if existing:
    print(f'· article {ARTICLE["slug"]} already exists (id={existing["id"]}), reusing')
    el_id = existing['id']
    existing_data = existing['data']
else:
    post_payload = {
        'title': ARTICLE['title'],
        'slug': f'{ARTICLE["slug"]}-content',
        'content': ARTICLE['content'],
        'short_description': ARTICLE['lead'],
        'status': 'published',
    }
    rp = requests.post(f'{BASE}/{SITE}/posts/', json=post_payload, headers=H, verify=False)
    rp.raise_for_status()
    post_id = rp.json()['id']
    print(f'✓ post #{post_id} ({len(ARTICLE["content"])} chars content, {len(ARTICLE["lead"])} chars lead)')

    payload = {'type_id': ART_CT_ID, 'published': True, 'data': {
        'slug': ARTICLE['slug'],
        'title': ARTICLE['title'],
        'category': ARTICLE['category'],
        'author': ARTICLE['author'],
        'date': ARTICLE['date'],
        'readTime': ARTICLE['readTime'],
        'toc': ARTICLE['toc'],
        'post_id': post_id,
    }}
    re_ = requests.post(f'{BASE}/{SITE}/elements/', json=payload, headers=H, verify=False)
    if not re_.ok:
        raise SystemExit(f'✗ element create failed: {re_.status_code} {re_.text[:300]}')
    el = re_.json()
    el_id = el['id']
    existing_data = el['data']
    print(f'✓ article element #{el_id}')
    if not el.get('published'):
        requests.patch(f'{BASE}/{SITE}/elements/{el_id}', json={'published': True}, headers=H, verify=False)

# ---- Cover ----
if existing_data.get('media_id') and not isinstance(existing_data.get('media_id'), dict):
    print(f'· cover already set: media_id={existing_data["media_id"]}')
else:
    prompt = (
        f"{STYLE_PREAMBLE}\n\n"
        f"Subject: {CONTENT_CUE}\n"
        f"Context: Cover illustration for an article titled '{ARTICLE['title']}' "
        f"in a German wiki-style AI-tools encyclopedia. The illustration should feel "
        f"intellectually serious and editorial — not cute, not corporate, not technical-looking."
    )
    media_payload = {
        'prompt': prompt,
        'name': f'cover-{ARTICLE["slug"]}',
        'aspect_ratio': '16:9',
        'sync_mode': True,
        'num_images': 1,
        'output_format': 'jpeg',
        'thinking_level': 'high',
    }
    print('\n→ generating cover ...')
    rg = requests.post(f'{BASE}/{SITE}/media/generate', json=media_payload, headers=H, verify=False, timeout=240)
    if rg.status_code == 402:
        print(f'  ✗ insufficient AI credits: {rg.json().get("detail",{}).get("message","")}')
    elif not rg.ok:
        print(f'  ✗ {rg.status_code} {rg.text[:300]}')
    else:
        mid = rg.json().get('id')
        print(f'  ✓ media #{mid}')
        new_data = {**existing_data, 'media_id': mid}
        rp2 = requests.patch(f'{BASE}/{SITE}/elements/{el_id}', json={'data': new_data}, headers=H, verify=False)
        print(f'  ✓ element patch: {rp2.status_code}')

print('\n✓ Done.')
