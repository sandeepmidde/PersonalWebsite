// Generates one image with Cloudflare Workers AI (FLUX.1 schnell, free tier).
// Usage: node scripts/gen-image.mjs <out.jpg> "<scene prompt>"
// Needs CLOUDFLARE_ACCOUNT_ID and CLOUDFLARE_API_TOKEN in .env (gitignored).
// FLUX schnell only makes squares and cannot spell. Phoenix (default) does widescreen.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const [out, prompt] = process.argv.slice(2);
if (!out || !prompt) { console.log('Usage: node scripts/gen-image.mjs <out.jpg> "<prompt>"'); process.exit(1); }
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const env = fs.readFileSync(path.join(root, '.env'), 'utf8');
const get = k => new RegExp('^' + k + '=(.+)$', 'm').exec(env)?.[1]?.trim();
const id = get('CLOUDFLARE_ACCOUNT_ID'), token = get('CLOUDFLARE_API_TOKEN');
if (!id || !token) throw new Error('Set CLOUDFLARE_ACCOUNT_ID and CLOUDFLARE_API_TOKEN in .env');

// MODEL env var picks the model. Phoenix follows layout prompts better and does widescreen.
const model = process.env.MODEL || '@cf/leonardo/phoenix-1.0';
const body = model.includes('flux') ? { prompt, steps: 8 }
  : { prompt, width: 1280, height: 704, num_steps: 25, guidance: 7, negative_prompt: process.env.NEG || undefined };
const res = await fetch(`https://api.cloudflare.com/client/v4/accounts/${id}/ai/run/${model}`, {
  method: 'POST',
  headers: { Authorization: `Bearer ${token}`, 'Content-Type': 'application/json' },
  body: JSON.stringify(body),
});
const type = res.headers.get('content-type') || '';
if (!res.ok) { console.error('Failed', res.status, (await res.text()).slice(0, 300)); process.exit(1); }
if (type.includes('json')) {
  const json = await res.json();
  if (!json.result?.image) { console.error('No image', JSON.stringify(json).slice(0, 300)); process.exit(1); }
  fs.writeFileSync(out, Buffer.from(json.result.image, 'base64'));
} else {
  fs.writeFileSync(out, Buffer.from(await res.arrayBuffer()));
}
console.log('saved', out);
