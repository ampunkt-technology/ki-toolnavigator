import Link from 'next/link';
import { Breadcrumb } from '@/components/ui';
import { EDITORIAL, PUBLISHER } from '@/lib/seo';

export const metadata = {
  title: 'KI-Transparenz (EU AI Act)',
  description:
    'Wie der KI-Toolnavigator Künstliche Intelligenz einsetzt — bei Recherche, Texten und Illustrationen, und wo die redaktionelle Verantwortung liegt.',
  alternates: { canonical: '/ki-transparenz' },
  robots: { index: true, follow: true },
};

function Section({ no, title, children }: { no: string; title: string; children: React.ReactNode }) {
  return (
    <section style={{ marginTop: 40 }}>
      <div
        style={{
          fontFamily: 'JetBrains Mono, monospace',
          fontSize: 11,
          letterSpacing: '0.08em',
          color: 'var(--accent)',
          marginBottom: 6,
        }}
      >
        {no}
      </div>
      <h2 style={{ marginTop: 0 }}>{title}</h2>
      {children}
    </section>
  );
}

export default function KiTransparenzPage() {
  return (
    <div>
      <Breadcrumb items={[{ label: 'Start', href: '/' }, { label: 'KI-Transparenz' }]} />

      <div style={{ borderBottom: '1px solid var(--line)', paddingBottom: 32, marginBottom: 8 }}>
        <div style={{ fontFamily: 'JetBrains Mono, monospace', fontSize: 11, color: '#8a8580', letterSpacing: '0.08em', textTransform: 'uppercase', marginBottom: 12 }}>
          Rechtliches · EU AI Act
        </div>
        <h1 className="h-editorial-md" style={{ fontFamily: 'Fraunces, serif', fontWeight: 400, margin: 0 }}>
          KI-Transparenz
        </h1>
        <p style={{ fontSize: 15, lineHeight: 1.65, color: 'var(--ink)', marginTop: 16, maxWidth: 620 }}>
          Ein Verzeichnis über Künstliche Intelligenz sollte offenlegen, wo es selbst
          Künstliche Intelligenz einsetzt. Diese Seite tut das.
        </p>
      </div>

      <article className="prose" style={{ maxWidth: 680 }}>
        <Section no="01" title="KI als Werkzeug in der Redaktion">
          <p>
            Der KI-Toolnavigator entsteht unter Einsatz von KI-Werkzeugen. Sie unterstützen
            insbesondere bei:
          </p>
          <ul>
            <li>
              Recherche zu Anbietern, Preisen und Datenschutzangaben — die Quellen sind dabei
              die öffentlich zugänglichen Seiten der Anbieter selbst
            </li>
            <li>Erstellung und Überarbeitung der redaktionellen Texte</li>
            <li>Auswertung und Aufbereitung von Datenschutzerklärungen und Nutzungsbedingungen</li>
            <li>Erstellung der abstrakten Cover-Illustrationen</li>
            <li>Entwicklung und Wartung der Software hinter dieser Website</li>
          </ul>
        </Section>

        <Section no="02" title="KI-generierte Inhalte auf dieser Website">
          <p>
            Die <strong>abstrakten Cover-Illustrationen</strong> zu Tools und Artikeln sind
            vollständig KI-generiert. Sie zeigen keine realen Personen, Orte oder
            Produktoberflächen, sondern sind bewusst als schematische Zeichnungen gehalten.
          </p>
          <p>
            Die <strong>Tool- und Artikeltexte</strong> entstehen mit KI-Unterstützung und
            werden redaktionell geprüft und verantwortet. Grundlage sind jeweils die Angaben
            der Anbieter, deren Rechtstexte und, soweit vorhanden, unabhängige Quellen.
          </p>
          <p>
            Echt und unverändert sind dagegen die <strong>Website-Screenshots</strong>: Sie
            sind eigene Aufnahmen der öffentlich zugänglichen Startseiten der jeweiligen
            Anbieter und werden nicht nachbearbeitet. Ebenso echt sind die{' '}
            <strong>Logos</strong> der Anbieter.
          </p>
          <p>
            Eine Ausnahme von der redaktionellen Prüfung bilden die <strong>Lesetipps</strong>{' '}
            auf der Artikelseite: Diese Schlagzeilen werden automatisch über die öffentliche Schnittstelle des
            externen KI Fachblatts übernommen, das seine Beiträge nach eigener Angabe ebenfalls
            mit KI-Unterstützung erstellt. Sie sind dort als ungeprüfte externe Inhalte
            gekennzeichnet.
          </p>
        </Section>

        <Section no="03" title="Wie die Einstufungen zustande kommen">
          <p>
            Die Angaben in den Steckbriefen — insbesondere die{' '}
            <strong>DSGVO-Einstufung</strong> „ja“, „bedingt“ oder „nein“ — sind eine{' '}
            <strong>redaktionelle Einordnung</strong>, keine automatisierte Bewertung und
            keine Rechtsberatung. Sie folgen einer einheitlichen Linie: Entscheidend ist die
            tatsächliche Verarbeitungskette — wohin die eingegebenen Inhalte gelangen — und
            nicht allein der Sitz des Anbieters. Die Begründung steht jeweils im Text des
            Eintrags.
          </p>
          <p>
            Die Felder <em>Bewertung</em> und <em>Bewertungen</em> sind redaktionelle
            Einschätzungen und ausdrücklich keine gesammelten Nutzerbewertungen. Sie werden
            deshalb auch nicht als strukturierte Bewertungsdaten an Suchmaschinen ausgegeben.
          </p>
        </Section>

        <Section no="04" title="Jo, unser KI-Mitarbeiter">
          <p>
            Einen Teil der laufenden Arbeit übernimmt <strong>{EDITORIAL.name}</strong>, ein
            KI-Mitarbeiter von ampunkt.technology: Jo recherchiert neue Werkzeuge, legt
            Einträge an, schreibt Hintergrundartikel und beantwortet Nachrichten an{' '}
            <a href={`mailto:${EDITORIAL.email}`}>{EDITORIAL.email}</a>. Wer Jo schreibt,
            kommuniziert mit einem KI-System; Anliegen, die eine Entscheidung brauchen,
            gibt Jo an {PUBLISHER.name} weiter.
          </p>
        </Section>

        <Section no="05" title="Verantwortung bleibt beim Menschen">
          <p>
            KI unterstützt die Redaktion, sie entscheidet nicht für sie. Welche Werkzeuge
            aufgenommen werden, wie sie eingeordnet werden und was veröffentlicht wird,
            verantworten Menschen. KI-gestützte Ergebnisse — ob Text oder Bild — werden vor
            der Veröffentlichung geprüft. Wo gesetzliche Kennzeichnungspflichten für
            KI-generierte oder KI-veränderte Inhalte bestehen, setzen wir diese um.
          </p>
          <p>
            Angaben zu Preisen, Funktionen und Datenschutz geben den jeweils recherchierten
            Stand wieder und können sich beim Anbieter jederzeit ändern. Für Entscheidungen
            mit rechtlicher oder wirtschaftlicher Tragweite prüfen Sie bitte die Angaben beim
            Anbieter selbst.
          </p>
        </Section>

        <Section no="06" title="Datenschutz und Vertraulichkeit">
          <p>
            Für die Arbeit an diesem Verzeichnis werden ausschließlich öffentlich zugängliche
            Informationen verarbeitet. Personenbezogene Daten von Besucherinnen und Besuchern
            fließen nicht in die KI-gestützte Erstellung der Inhalte ein. Wie diese Website
            mit Ihren Daten umgeht, steht in der{' '}
            <Link href="/datenschutz">Datenschutzerklärung</Link>.
          </p>
        </Section>

        <Section no="07" title="EU AI Act">
          <p>
            Wir berücksichtigen die für unsere Tätigkeit geltenden Bestimmungen der
            europäischen KI-Verordnung (Verordnung (EU) 2024/1689, „AI Act“), insbesondere
            die Transparenzpflichten, die seit August 2026 anzuwenden sind. Unser Ziel ist,
            die Möglichkeiten der KI verantwortungsvoll zu nutzen — transparent, überprüfbar
            und mit nachvollziehbarer Qualität.
          </p>
          <p>
            Fragen zum Einsatz von KI beantworten wir gerne:{' '}
            <a href={`mailto:${PUBLISHER.email}`}>{PUBLISHER.email}</a>. Stand: Oktober 2026.
          </p>
        </Section>
      </article>
    </div>
  );
}
