import Link from 'next/link';
import { Wordmark } from './Logo';
import { CookieSettingsLink } from './CookieSettingsLink';
import { getCategories } from '@/lib/cms';
import { EDITORIAL, PUBLISHER } from '@/lib/seo';

export async function Footer() {
  const categories = await getCategories();
  return (
    <footer className="site-footer">
      <div className="site-footer-inner">
        <div>
          <Wordmark size={34} />
          <p style={{ fontSize: 13, lineHeight: 1.6, color: 'var(--ink)', marginTop: 18, maxWidth: 360 }}>
            Ein Verzeichnis für Künstliche Intelligenz — kuratiert, verglichen,
            eingeordnet. Ein Projekt der{' '}
            <a href={PUBLISHER.url} target="_blank" rel="noreferrer" style={{ fontWeight: 600 }}>
              ampunkt.technology GmbH ↗
            </a>
            .
          </p>
        </div>
        <div>
          <h5>Navigation</h5>
          <ul>
            <li><Link href="/">Startseite</Link></li>
            <li><Link href="/verzeichnis">Tool-Verzeichnis</Link></li>
            <li><Link href="/vergleich">Vergleich</Link></li>
            <li><Link href="/artikel">Artikel</Link></li>
          </ul>
        </div>
        <div>
          <h5>Kategorien</h5>
          <ul>
            {categories.slice(0, 5).map((c) => (
              <li key={c.slug}><Link href={`/kategorie/${c.slug}`}>{c.name}</Link></li>
            ))}
          </ul>
        </div>
        <div>
          <h5>Rechtliches</h5>
          <ul>
            <li><Link href="/impressum">Impressum</Link></li>
            <li><Link href="/datenschutz">Datenschutz</Link></li>
            <li><Link href="/ki-transparenz">KI-Transparenz</Link></li>
            <li><CookieSettingsLink /></li>
            <li><a href={`mailto:${EDITORIAL.email}`}>Kontakt</a></li>
            <li>
              <a href={`mailto:${EDITORIAL.email}?subject=${encodeURIComponent('Tool-Vorschlag für den KI-Toolnavigator')}`}>
                Tool vorschlagen
              </a>
            </li>
          </ul>
        </div>
      </div>
      <div className="site-footer-bottom">
        <span>© 2026 {PUBLISHER.legalName} — alle Rechte vorbehalten</span>
        <span>www.ki-toolnavigator.com</span>
      </div>
    </footer>
  );
}
