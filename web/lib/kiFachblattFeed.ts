/**
 * Latest headlines from KI Fachblatt (kifachblatt.de), shown on /artikel as an
 * external reading box. Fetched server-side with ISR, so no visitor data
 * reaches kifachblatt.de until someone clicks a link.
 *
 * Primary source is the publisher's frozen partner API (v1, documented at
 * kifachblatt.de/api/): stable article ids, `kind` marks the news digests
 * ("ueberblick"). The RSS feed is kept as a fallback in case the API fails.
 *
 * Only title, link, date and category are taken over — no teaser text — and
 * only links on kifachblatt.de are accepted. Any failure yields an empty list,
 * which hides the box instead of breaking the page.
 */
export const KI_FACHBLATT_URL = 'https://kifachblatt.de';
const API_URL = `${KI_FACHBLATT_URL}/api/v1/latest.json`;
const FEED_URL = `${KI_FACHBLATT_URL}/feed.xml`;
const FETCH_OPTS = {
  next: { revalidate: 3600, tags: ['feed:kifachblatt'] },
};

export type FeedHeadline = { title: string; href: string; date: string | null; category: string | null };

/** Display labels for the API's category keys; unknown keys are capitalised. */
const CATEGORY_LABELS: Record<string, string> = {
  verlaesslichkeit: 'Verlässlichkeit',
  evals: 'Evals',
};

function categoryLabel(key: unknown): string | null {
  if (typeof key !== 'string' || !key) return null;
  return CATEGORY_LABELS[key] ?? key.charAt(0).toUpperCase() + key.slice(1);
}

function isoOrNull(s: unknown): string | null {
  if (typeof s !== 'string') return null;
  const d = new Date(s);
  return Number.isNaN(d.getTime()) ? null : d.toISOString();
}

const isOwnLink = (href: unknown): href is string =>
  typeof href === 'string' && href.startsWith(`${KI_FACHBLATT_URL}/`);

async function fromApi(limit: number): Promise<FeedHeadline[]> {
  const res = await fetch(API_URL, { ...FETCH_OPTS, signal: AbortSignal.timeout(5000) });
  if (!res.ok) return [];
  const json = (await res.json()) as { articles?: unknown };
  if (!Array.isArray(json.articles)) return [];
  const out: FeedHeadline[] = [];
  for (const a of json.articles as Record<string, unknown>[]) {
    // latest.json already excludes digests; checking `kind` keeps it that way.
    if (a.kind !== 'artikel' || typeof a.title !== 'string' || !a.title || !isOwnLink(a.url)) continue;
    out.push({ title: a.title, href: a.url, date: isoOrNull(a.published), category: categoryLabel(a.category) });
    if (out.length >= limit) break;
  }
  return out;
}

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

async function fromFeed(limit: number): Promise<FeedHeadline[]> {
  const res = await fetch(FEED_URL, { ...FETCH_OPTS, signal: AbortSignal.timeout(5000) });
  if (!res.ok) return [];
  const xml = await res.text();
  const out: FeedHeadline[] = [];
  for (const [, item] of xml.matchAll(/<item>([\s\S]*?)<\/item>/g)) {
    const title = tag(item, 'title');
    const href = tag(item, 'link');
    if (!title || !isOwnLink(href)) continue;
    const category = tag(item, 'category');
    // Skip the news digests (category „Überblick“, slugs news-ueberblick-…).
    if (category === 'Überblick' || href.startsWith(`${KI_FACHBLATT_URL}/news-ueberblick-`)) continue;
    out.push({ title, href, date: isoOrNull(tag(item, 'pubDate')), category });
    if (out.length >= limit) break;
  }
  return out;
}

export async function getKiFachblattHeadlines(limit = 5): Promise<FeedHeadline[]> {
  try {
    const api = await fromApi(limit);
    if (api.length > 0) return api;
  } catch {
    // fall through to the RSS feed
  }
  try {
    return await fromFeed(limit);
  } catch {
    return [];
  }
}
