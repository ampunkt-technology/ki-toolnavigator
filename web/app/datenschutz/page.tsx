import Link from 'next/link';
import { Breadcrumb } from '@/components/ui';
import { CookieSettingsLink } from '@/components/CookieSettingsLink';
import { PUBLISHER } from '@/lib/seo';

export const metadata = {
  title: 'Datenschutzerklärung',
  description:
    'Wie der KI-Toolnavigator personenbezogene Daten verarbeitet — Hosting, Reichweitenmessung mit Einwilligung, Schriftarten, Ihre Rechte nach DSGVO.',
  alternates: { canonical: '/datenschutz' },
  robots: { index: true, follow: true },
};

/** Numbered section, matching the layout of the ampunkt.technology policy. */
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

export default function DatenschutzPage() {
  return (
    <div>
      <Breadcrumb items={[{ label: 'Start', href: '/' }, { label: 'Datenschutz' }]} />

      <div style={{ borderBottom: '1px solid var(--line)', paddingBottom: 32, marginBottom: 8 }}>
        <div style={{ fontFamily: 'JetBrains Mono, monospace', fontSize: 11, color: '#8a8580', letterSpacing: '0.08em', textTransform: 'uppercase', marginBottom: 12 }}>
          Rechtliches · Legal
        </div>
        <h1 className="h-editorial-md" style={{ fontFamily: 'Fraunces, serif', fontWeight: 400, margin: 0 }}>
          Datenschutzerklärung
        </h1>
        <p style={{ fontSize: 15, lineHeight: 1.65, color: 'var(--ink)', marginTop: 16 }}>
          Stand: Oktober 2026
        </p>
      </div>

      <article className="prose" style={{ maxWidth: 680 }}>
        <Section no="01" title="Verantwortlicher">
          <p>
            Verantwortlich für die Datenverarbeitung auf dieser Website ist die{' '}
            <strong>{PUBLISHER.legalName}</strong>, {PUBLISHER.street},{' '}
            {PUBLISHER.postalCode} {PUBLISHER.city}, {PUBLISHER.country}, vertreten durch den
            Geschäftsführer {PUBLISHER.name}. Kontakt:{' '}
            <a href={`mailto:${PUBLISHER.email}`}>{PUBLISHER.email}</a>. Die vollständigen
            rechtlichen Angaben finden Sie im <Link href="/impressum">Impressum</Link>.
          </p>
        </Section>

        <Section no="02" title="Grundsätze">
          <p>
            Wir verarbeiten personenbezogene Daten nur, soweit dies für den Betrieb dieser
            Website, die Beantwortung Ihrer Anfragen oder die Erfüllung gesetzlicher Pflichten
            erforderlich ist — auf Grundlage der Datenschutz-Grundverordnung (DSGVO) und des
            österreichischen Datenschutzgesetzes (DSG). Für den Besuch dieser Website ist kein
            Konto und keine Registrierung erforderlich. Cookies setzen wir ausschließlich zur
            Reichweitenmessung und nur dann, wenn Sie ausdrücklich eingewilligt haben
            (Ziffer 04).
          </p>
        </Section>

        <Section no="03" title="Hosting und Server-Logfiles">
          <p>
            Die Website wird bei <strong>Netlify, Inc.</strong>, 101 2nd Street, San Francisco,
            CA 94105, USA, gehostet. Beim Aufruf der Seiten verarbeitet Netlify technisch
            notwendige Daten wie IP-Adresse, Datum und Uhrzeit, aufgerufene Adresse, Referrer
            und Browserkennung, um die Website auszuliefern und ihre Sicherheit zu
            gewährleisten. Rechtsgrundlage ist unser berechtigtes Interesse an einem sicheren
            und stabilen Betrieb (Art. 6 Abs. 1 lit. f DSGVO). Die Übermittlung in die USA
            stützt sich auf das EU-US Data Privacy Framework sowie auf Standardvertragsklauseln
            der EU-Kommission.
          </p>
        </Section>

        <Section no="04" title="Reichweitenmessung mit Google Analytics (nur mit Einwilligung)">
          <p>
            Diese Website nutzt <strong>Google Analytics 4</strong>, einen Dienst der{' '}
            <strong>Google Ireland Limited</strong>, Gordon House, Barrow Street, Dublin 4,
            Irland. Damit messen wir, welche Seiten aufgerufen werden, um das Angebot zu
            verbessern.
          </p>
          <p>
            Die Messung ist <strong>standardmäßig deaktiviert</strong>. Beim ersten Aufruf
            werden über den Google Consent Mode v2 sämtliche Einwilligungsarten auf
            „denied“ gesetzt; es werden dabei keine Analyse-Cookies gesetzt. Erst wenn Sie im
            Hinweisbanner auf <em>Akzeptieren</em> klicken, werden Analyse-Cookies gesetzt und
            Nutzungsdaten (aufgerufene Seiten, Zeitpunkt, gekürzte IP-Adresse, Browser- und
            Geräteangaben, ungefährer Standort) an Google übermittelt.{' '}
            <strong>Rechtsgrundlage ist Ihre Einwilligung</strong> (Art. 6 Abs. 1 lit. a
            DSGVO sowie § 165 Abs. 3 TKG 2021).
          </p>
          <p>
            Ihre Entscheidung speichern wir unter dem Schlüssel <code>ki-consent</code> im
            lokalen Speicher Ihres Browsers, damit das Banner nicht erneut erscheint. Diese
            Angabe verlässt Ihr Gerät nicht. Sie können Ihre Entscheidung jederzeit mit
            Wirkung für die Zukunft ändern: <CookieSettingsLink /> — oder indem Sie die
            Websitedaten in Ihrem Browser löschen.
          </p>
          <p>
            Google kann die erhobenen Daten auch in den USA verarbeiten. Die Übermittlung
            stützt sich auf das EU-US Data Privacy Framework sowie auf
            Standardvertragsklauseln. Weitere Informationen finden Sie in der{' '}
            <a href="https://policies.google.com/privacy?hl=de" target="_blank" rel="noreferrer">
              Datenschutzerklärung von Google
            </a>
            .
          </p>
        </Section>

        <Section no="05" title="Schriftarten">
          <p>
            Diese Website verwendet die Schriften <em>Fraunces</em>, <em>Inter Tight</em> und{' '}
            <em>JetBrains Mono</em>, die über <strong>Google Fonts</strong> (Google Ireland
            Limited) geladen werden. Dabei stellt Ihr Browser eine Verbindung zu Servern von
            Google her und übermittelt technisch notwendige Daten wie Ihre IP-Adresse.
            Rechtsgrundlage ist unser berechtigtes Interesse an einer einheitlichen und
            schnell ausgelieferten Darstellung (Art. 6 Abs. 1 lit. f DSGVO).
          </p>
        </Section>

        <Section no="06" title="Inhalte aus dem Redaktionssystem">
          <p>
            Die Tool- und Artikeltexte dieser Website werden redaktionell im{' '}
            <strong>Cognitor-CMS</strong> gepflegt und serverseitig abgerufen, bevor die Seite
            an Sie ausgeliefert wird. Dabei werden <strong>keine Daten von Ihnen</strong> an
            das Redaktionssystem übertragen — die Abfrage erfolgt ausschließlich zwischen
            unserem Server und dem CMS. Bilder und Screenshots werden von einem
            Speicherdienst in der EU ausgeliefert.
          </p>
          <p>
            Die Lesetipps auf der Artikelseite stammen aus der öffentlichen Schnittstelle
            (JSON-Liste bzw. RSS-Feed) des <em>KI Fachblatts</em> (kifachblatt.de). Auch diese
            Liste wird ausschließlich
            serverseitig abgerufen; erst wenn Sie einen der Links anklicken, verbindet sich Ihr
            Browser mit dieser Website, für deren Datenverarbeitung dann deren Betreiber
            verantwortlich ist.
          </p>
        </Section>

        <Section no="07" title="Kontaktaufnahme">
          <p>
            Wenn Sie uns per E-Mail schreiben, verarbeiten wir Ihre Angaben (etwa Name,
            E-Mail-Adresse und Nachricht), um Ihre Anfrage zu beantworten (Art. 6 Abs. 1
            lit. b und f DSGVO). Ein Kontakt- oder Anmeldeformular bieten wir auf dieser
            Website nicht an. Wir geben diese Daten nicht ohne Ihre Zustimmung weiter und
            löschen sie, sobald die Anfrage erledigt ist und keine gesetzlichen
            Aufbewahrungspflichten entgegenstehen.
          </p>
        </Section>

        <Section no="08" title="Externe Links">
          <p>
            Dieses Verzeichnis verlinkt auf die Websites der vorgestellten Anbieter. Diese
            Angebote werden von anderen Betreibern verantwortet; für deren Datenverarbeitung
            sind diese selbst zuständig. Die in den Steckbriefen genannten
            Datenschutz-Einstufungen sind eine redaktionelle Einordnung und ersetzen weder
            eine eigene Prüfung noch eine Rechtsberatung.
          </p>
        </Section>

        <Section no="09" title="Ihre Rechte">
          <p>
            Sie haben das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der
            Verarbeitung, Datenübertragbarkeit und Widerspruch. Eine erteilte Einwilligung
            können Sie jederzeit mit Wirkung für die Zukunft widerrufen. Wenden Sie sich dazu
            an <a href={`mailto:${PUBLISHER.email}`}>{PUBLISHER.email}</a>. Wenn Sie der
            Ansicht sind, dass die Verarbeitung Ihrer Daten gegen das Datenschutzrecht
            verstößt, können Sie sich bei der Österreichischen Datenschutzbehörde,
            Barichgasse 40–42, 1030 Wien,{' '}
            <a href="https://www.dsb.gv.at" target="_blank" rel="noreferrer">
              www.dsb.gv.at
            </a>
            , beschweren.
          </p>
          <p>
            Die vollständigen rechtlichen Hinweise finden Sie auf unserer{' '}
            <Link href="/impressum">Impressum-Seite</Link>. Wie Künstliche Intelligenz bei der
            Erstellung der Inhalte eingesetzt wird, erläutert die Seite{' '}
            <Link href="/ki-transparenz">KI-Transparenz</Link>.
          </p>
        </Section>
      </article>
    </div>
  );
}
