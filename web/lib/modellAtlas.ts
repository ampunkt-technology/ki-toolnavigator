/**
 * Cross-links to the Modell-Atlas of the KI Fachblatt (kifachblatt.de), a
 * German model database with per-token prices, licences, context windows,
 * vendor benchmarks and data-protection notes — data this directory does not
 * keep itself. Agreed link partnership (Dec 2026), no payment involved.
 *
 * Only tools whose product *is* a model family get a link; slugs must exist at
 * https://kifachblatt.de/modell-atlas (checked 2026-12-06, source date there
 * 2026-10-22). Update when the atlas adds or renames models.
 */
export const MODELL_ATLAS_URL = 'https://kifachblatt.de/modell-atlas';

type AtlasModel = { slug: string; name: string };

const GPT: AtlasModel[] = [{ slug: 'gpt-6-astra', name: 'GPT-6 Astra' }];
const CLAUDE: AtlasModel[] = [
  { slug: 'claude-opus-5-5', name: 'Claude Opus 5.5' },
  { slug: 'claude-sonnet-5', name: 'Claude Sonnet 5' },
  { slug: 'claude-fable-5-1', name: 'Claude Fable 5.1' },
];

const BY_TOOL: Record<string, AtlasModel[]> = {
  chatgpt: GPT,
  'codex-cli': GPT,
  claude: CLAUDE,
  'claude-code': CLAUDE,
  gemini: [{ slug: 'gemini-4-argon', name: 'Gemini 4 Argon' }],
  mistral: [
    { slug: 'mistral-large-3', name: 'Mistral Large 3' },
    { slug: 'mistral-small-4', name: 'Mistral Small 4' },
  ],
  deepseek: [
    { slug: 'deepseek-v4-pro', name: 'DeepSeek V4 Pro' },
    { slug: 'deepseek-v4-1-flash', name: 'DeepSeek V4.1 Flash' },
  ],
};

export function atlasModelsFor(toolSlug: string) {
  return (BY_TOOL[toolSlug] ?? []).map((m) => ({
    name: m.name,
    href: `${MODELL_ATLAS_URL}/${m.slug}`,
  }));
}
