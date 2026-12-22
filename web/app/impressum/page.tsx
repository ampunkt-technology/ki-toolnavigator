import Link from 'next/link';
import { Breadcrumb } from '@/components/ui';
import { EDITORIAL, PUBLISHER } from '@/lib/seo';

export const metadata = {
  title: 'Impressum & Offenlegung',
  description:
    'Offenlegung nach § 5 E-Commerce-Gesetz und § 25 Mediengesetz — Medieninhaber ampunkt.technology GmbH, Hagenberg im Mühlkreis.',
  alternates: { canonical: '/impressum' },
  robots: { index: true, follow: true },
};

/** Structured key/value row — mirrors the field layout of the
 *  ampunkt.technology imprint so both pages read the same way. */
function Field({ label, children }: { label: string; children: React.ReactNode }) {
  return (
    <div
      style={{
        display: 'grid',
        gridTemplateColumns: 'minmax(150px, 190px) 1fr',
        gap: 16,
        padding: '13px 0',
        borderBottom: '1px solid var(--line)',
        alignItems: 'baseline',
      }}
    >
      <dt
        style={{
          fontFamily: 'JetBrains Mono, monospace',
          fontSize: 10.5,
          letterSpacing: '0.08em',
          textTransform: 'uppercase',
          color: '#8a8580',
          margin: 0,
        }}
      >
        {label}
      </dt>
      <dd style={{ margin: 0, fontSize: 15, lineHeight: 1.6 }}>{children}</dd>
    </div>
  );
}

export default function ImpressumPage() {
  return (
    <div>
      <Breadcrumb items={[{ label: 'Start', href: '/' }, { label: 'Impressum' }]} />

      <div style={{ borderBottom: '1px solid var(--line)', paddingBottom: 32, marginBottom: 40 }}>
        <div style={{ fontFamily: 'JetBrains Mono, monospace', fontSize: 11, color: '#8a8580', letterSpacing: '0.08em', textTransform: 'uppercase', marginBottom: 12 }}>
          Rechtliches · § 5 ECG · § 25 Mediengesetz
        </div>
        <h1 className="h-editorial-md" style={{ fontFamily: 'Fraunces, serif', fontWeight: 400, margin: 0 }}>
          Impressum
        </h1>
        <p style={{ fontSize: 15, lineHeight: 1.65, color: 'var(--ink)', marginTop: 16, maxWidth: 620 }}>
          Offenlegung nach § 5 E-Commerce-Gesetz und § 25 Mediengesetz.
        </p>
      </div>

      <article className="prose" style={{ maxWidth: 680 }}>
        <h2>Medieninhaber &amp; Diensteanbieter</h2>
        <dl style={{ margin: '0 0 36px', borderTop: '1px solid var(--line)' }}>
          <Field label="Firma">
            <strong>{PUBLISHER.legalName}</strong>
          </Field>
          <Field label="Rechtsform">Gesellschaft mit beschränkter Haftung</Field>
          <Field label="Geschäftsführer">{PUBLISHER.name}</Field>
          <Field label="Firmensitz">{PUBLISHER.city}</Field>
          <Field label="Unternehmensgegenstand">
            Softwareentwicklung, IT-Dienstleistungen und Beratung
          </Field>
          <Field label="Anschrift">
            {PUBLISHER.street}
            <br />
            {PUBLISHER.postalCode} {PUBLISHER.city}
            <br />
            {PUBLISHER.country}
          </Field>
          <Field label="E-Mail">
            <a href={`mailto:${PUBLISHER.email}`}>{PUBLISHER.email}</a>
          </Field>
          <Field label="Redaktion &amp; Kontakt">
            {EDITORIAL.name}, {EDITORIAL.role} —{' '}
            <a href={`mailto:${EDITORIAL.email}`}>{EDITORIAL.email}</a>
            <br />
            <span style={{ fontSize: 13, color: 'var(--muted, var(--ink))' }}>
              Für Fragen zum Verzeichnis, Korrekturen und Tool-Vorschläge.
            </span>
          </Field>
          <Field label="Web">
            <a href={PUBLISHER.url} target="_blank" rel="noreferrer">
              ampunkt.technology ↗
            </a>
          </Field>
          <Field label="UID-Nummer">{PUBLISHER.vatId}</Field>
          <Field label="Firmenbuch">{PUBLISHER.register}</Field>
          <Field label="Gewerbebehörde">Bezirkshauptmannschaft Freistadt</Field>
          <Field label="Kammerzugehörigkeit">Wirtschaftskammer Oberösterreich</Field>
          <Field label="Rechtsvorschriften">
            Gewerbeordnung, abrufbar unter{' '}
            <a href="https://www.ris.bka.gv.at" target="_blank" rel="noreferrer">
              ris.bka.gv.at
            </a>
          </Field>
          <Field label="Blattlinie">
            Redaktionelle Information über Werkzeuge aus dem Bereich der Künstlichen
            Intelligenz — Verzeichnis, Vergleich und Einordnung für den
            deutschsprachigen Raum.
          </Field>
        </dl>

        <p>
          Der KI-Toolnavigator ist ein Produkt der {PUBLISHER.legalName}. Weitere
          Projekte und Leistungen des Unternehmens finden Sie unter{' '}
          <a href={PUBLISHER.url} target="_blank" rel="noreferrer">
            ampunkt.technology
          </a>
          .
        </p>

        <h2>Haftungsausschluss / § 5 ECG</h2>
        <p>
          Der Betreiber dieser Website ist bemüht, die bereitgestellten Informationen nach
          bestem Wissen und Gewissen vollständig, korrekt und aktuell zu halten. Dennoch wird
          keine Haftung für Schäden übernommen, die durch die Nutzung der angebotenen
          Informationen entstehen könnten – auch wenn diese auf unvollständigen oder
          fehlerhaften Informationen beruhen.
        </p>
        <p>
          Verweise auf externe Webseiten liegen außerhalb des Verantwortungsbereichs des
          Betreibers. Eine Haftung für die Inhalte verlinkter Seiten wird ausgeschlossen, da
          der Betreiber keinen Einfluss auf deren Gestaltung und Inhalte hat. Für die Inhalte
          der verlinkten Seiten sind ausschließlich deren Betreiber verantwortlich. Sollten
          verlinkte Seiten illegale, fehlerhafte, unvollständige oder sittenwidrige Inhalte
          enthalten und wird der Betreiber darauf aufmerksam gemacht, wird der entsprechende
          Link unverzüglich entfernt.
        </p>

        <h2>Urheberrecht</h2>
        <p>
          Die vom Betreiber selbst erstellten Inhalte dieser Website, einschließlich Texte und
          Bilder, sind urheberrechtlich geschützt. Sie dürfen ausschließlich für den
          persönlichen Gebrauch verwendet werden. Jede Nutzung, die gegen die Bestimmungen des
          Urheberrechtsgesetzes verstößt – insbesondere die Veröffentlichung, Vervielfältigung,
          gewerbliche Nutzung oder Weitergabe an Dritte – auch in Teilen oder überarbeiteter
          Form, ist ohne ausdrückliche Zustimmung des Betreibers untersagt.
        </p>

        <h2>Informationsinhalt</h2>
        <p>
          Die Inhalte dieser Website können ohne vorherige Ankündigung geändert, entfernt oder
          ergänzt werden. Der Betreiber übernimmt keine Garantie für die Richtigkeit,
          Vollständigkeit, Qualität oder Aktualität der bereitgestellten Informationen.
          Angaben zu Preisen, Funktionen und Datenschutz einzelner Werkzeuge geben den
          jeweils recherchierten Stand wieder und können sich beim Anbieter jederzeit ändern.
        </p>

        <h2>Rechtswirksamkeit</h2>
        <p>
          Mit der Nutzung dieser Website akzeptieren Sie die hier aufgeführten
          Nutzungsbedingungen. Sollten einzelne Teile oder Formulierungen dieser
          Nutzungsbedingungen nicht, nicht mehr oder nicht vollständig der geltenden Rechtslage
          entsprechen, bleiben die übrigen Teile der Nutzungsbedingungen davon unberührt.
        </p>

        <h2>Bild- und Textquellen</h2>
        <ul>
          <li>
            Abstrakte Cover-Illustrationen: generiert mit <em>Nano Banana</em> (Fal.ai) über
            die <a href="https://backend.cognitor.dev" target="_blank" rel="noreferrer">Cognitor-CMS-Plattform</a>.
          </li>
          <li>
            Tool-Logos: offizielle Icons der jeweiligen Hersteller-Websites, eingebunden nur
            als Verweis im Sinne einer redaktionellen Berichterstattung.
          </li>
          <li>
            Website-Screenshots: eigene Aufnahmen der öffentlich zugänglichen Startseiten der
            jeweiligen Anbieter, aufgenommen mit Playwright zum Zweck der Einordnung.
          </li>
          <li>Artikel- und Tool-Texte: eigene redaktionelle Inhalte.</li>
          <li>
            Verwendete Schriften: <em>Fraunces</em>, <em>Inter Tight</em> und{' '}
            <em>JetBrains Mono</em>, lizenziert unter der SIL Open Font License.
          </li>
        </ul>

        <h2 id="datenschutz">Datenschutz</h2>
        <p>
          Wie diese Website mit personenbezogenen Daten umgeht, steht in der{' '}
          <Link href="/datenschutz">Datenschutzerklärung</Link>. Wie Künstliche Intelligenz
          bei der Erstellung der Inhalte eingesetzt wird, erläutert die Seite{' '}
          <Link href="/ki-transparenz">KI-Transparenz</Link>.
        </p>

        <h2>Copyright</h2>
        <p>
          © 2026 {PUBLISHER.legalName} · {PUBLISHER.city}, {PUBLISHER.country} — alle Rechte
          vorbehalten.
        </p>
      </article>
    </div>
  );
}
