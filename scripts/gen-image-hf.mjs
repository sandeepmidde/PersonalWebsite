// Generates one image with Hugging Face Inference (free token, no card).
// Usage: [MODEL=org/name] node scripts/gen-image-hf.mjs <out.jpg> "<prompt>"
// Needs HF_TOKEN in .env (gitignored).
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const [out, prompt] = process.argv.slice(2);
if (!out || !prompt) { console.log('Usage: node scripts/gen-image-hf.mjs <out.jpg> "<prompt>"'); process.exit(1); }
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const env = fs.readFileSync(path.join(root, '.env'), 'utf8');
const token = new RegExp('^HF_TOKEN=(.+)$', 'm').exec(env)?.[1]?.trim();
if (!token) throw new Error('Set HF_TOKEN in .env');

const model = process.env.MODEL || 'black-forest-labs/FLUX.1-schnell';
const res = await fetch(`https://router.huggingface.co/hf-inference/models/${model}`, {
  method: 'POST',
  headers: { Authorization: `Bearer ${token}`, 'Content-Type': 'application/json' },
  body: JSON.stringify({ inputs: prompt, parameters: { width: 1024, height: 576 } }),
});
if (!res.ok) { console.error('Failed', res.status, (await res.text()).slice(0, 200)); process.exit(1); }
fs.writeFileSync(out, Buffer.from(await res.arrayBuffer()));
console.log('saved', out);
