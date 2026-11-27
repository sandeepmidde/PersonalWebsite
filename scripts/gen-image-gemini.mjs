// Generates one image with the Gemini image API (paid, about 4 rupees per image).
// Usage:
//   node scripts/gen-image-gemini.mjs <out.png> "<scene prompt>" [--ref a.png,b.png] [--aspect 16:9] [--no-style]
// The style profile in docs/tarang-image-style.md is added to every prompt, so no
// reference image is needed (a reference adds input tokens and cost). Use --ref only
// when a result must match an existing picture, for example a recurring character.
// Needs GEMINI_API_KEY in .env (gitignored). Prints the token usage so cost is visible.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const args = process.argv.slice(2);
const flag = (n, d) => { const i = args.indexOf('--' + n); if (i < 0) return d; const v = args[i + 1]; args.splice(i, 2); return v; };
const noStyle = args.includes('--no-style'); if (noStyle) args.splice(args.indexOf('--no-style'), 1);
const refs = (flag('ref', '') || '').split(',').filter(Boolean);
const aspect = flag('aspect', '16:9');
const [out, scene] = args;
if (!out || !scene) { console.log('Usage: node scripts/gen-image-gemini.mjs <out.png> "<prompt>" [--ref a.png,b.png] [--aspect 16:9] [--no-style]'); process.exit(1); }

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const env = fs.readFileSync(path.join(root, '.env'), 'utf8');
const key = /^GEMINI_API_KEY=(.+)$/m.exec(env)?.[1]?.trim();
if (!key) throw new Error('Set GEMINI_API_KEY in .env');
const style = noStyle ? '' : fs.readFileSync(path.join(root, 'docs', 'tarang-image-style.md'), 'utf8').trim() + '\n\n';

const parts = [{ text: style + scene }];
for (const r of refs) parts.push({ inline_data: { mime_type: r.endsWith('.png') ? 'image/png' : 'image/jpeg', data: fs.readFileSync(r).toString('base64') } });

const model = process.env.GEM_MODEL || 'gemini-2.5-flash-image';
const res = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`, {
  method: 'POST',
  headers: { 'x-goog-api-key': key, 'Content-Type': 'application/json' },
  body: JSON.stringify({ contents: [{ parts }], generationConfig: { imageConfig: { aspectRatio: aspect } } }),
});
const json = await res.json();
if (!res.ok) { console.error('HTTP', res.status, String(json.error?.message || '').slice(0, 300)); process.exit(1); }
const img = json.candidates?.[0]?.content?.parts?.find(p => p.inlineData || p.inline_data);
if (!img) { console.error('No image returned', JSON.stringify(json).slice(0, 300)); process.exit(1); }
fs.writeFileSync(out, Buffer.from((img.inlineData || img.inline_data).data, 'base64'));
const u = json.usageMetadata || {};
console.log(`saved ${out} | prompt tokens ${u.promptTokenCount} | output tokens ${u.candidatesTokenCount} | refs ${refs.length}`);
