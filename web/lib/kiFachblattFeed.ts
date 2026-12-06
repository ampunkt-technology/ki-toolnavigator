/**
 * Latest headlines from the KI Fachblatt RSS feed (kifachblatt.de), shown on
 * /artikel as an external reading box. Fetched server-side with ISR, so no
 * visitor data reaches kifachblatt.de until someone clicks a link.
 *
 * Only title, link, date and category are taken over — no teaser text — and
 * only links on kifachblatt.de are accepted. Any failure yields an empty list,
 * which hides the box instead of breaking the page.
 */
export const KI_FACHBLATT_URL = 'https://kifachblatt.de';
const FEED_URL = `${KI_FACHBLATT_URL}/feed.xml`;

export type FeedHeadline = { title: string; href: string; date: string | null; category: string | null };

function decode(s: string): string {
  return s
    .replace(/^<!\[CDATA\[([\s\S]*?)\]\]>$/, '$1')
    .replace(/&#(\d+);/g, (_, n) => String.fromCodePoint(Number(n)))
    .replace(/&#x([0-9a-f]+);/gi, (_, n) => String.fromCodePoint(parseInt(n, 16)))
    .replace(/&quot;/g, '"')
    .replace(/&apos;/g, "'")
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&amp;/g, '&')
    .trim();
}

function tag(item: string, name: string): string | null {
  const m = item.match(new RegExp(`<${name}[^>]*>([\\s\\S]*?)</${name}>`));
  return m ? decode(m[1]) : null;
}

export async function getKiFachblattHeadlines(limit = 5): Promise<FeedHeadline[]> {
  try {
    const res = await fetch(FEED_URL, {
      next: { revalidate: 3600, tags: ['feed:kifachblatt'] },
      signal: AbortSignal.timeout(5000),
    });
    if (!res.ok) return [];
    const xml = await res.text();
    const items = [...xml.matchAll(/<item>([\s\S]*?)<\/item>/g)].map((m) => m[1]);
    const out: FeedHeadline[] = [];
    for (const item of items) {
      const title = tag(item, 'title');
      const href = tag(item, 'link');
      if (!title || !href || !href.startsWith(`${KI_FACHBLATT_URL}/`)) continue;
      const category = tag(item, 'category');
      // Skip the thrice-daily news digests (category „Überblick“, slugs
      // news-ueberblick-<slot>-<date>) — only feature articles are shown.
      if (category === 'Überblick' || href.startsWith(`${KI_FACHBLATT_URL}/news-ueberblick-`)) continue;
      const pub = tag(item, 'pubDate');
      const d = pub ? new Date(pub) : null;
      out.push({
        title,
        href,
        date: d && !Number.isNaN(d.getTime()) ? d.toISOString() : null,
        category,
      });
      if (out.length >= limit) break;
    }
    return out;
  } catch {
    return [];
  }
}
