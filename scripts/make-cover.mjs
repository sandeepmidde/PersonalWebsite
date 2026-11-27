// One command for a post cover: generate with Gemini, crop to 1200x627, add the nameplate.
// Usage: node scripts/make-cover.mjs <slug> "<scene prompt>" "<NAMEPLATE TEXT>" [--keep]
// Writes blog/<slug>/cover.png and cover.webp. The raw generated image is kept as
// blog/<slug>/cover-raw.png only with --keep (so you can retry the crop).
import { execFileSync } from 'node:child_process';
import path from 'node:path';
import fs from 'node:fs';
import { fileURLToPath } from 'node:url';

const keep = process.argv.includes('--keep');
const [slug, scene, plate] = process.argv.slice(2).filter(a => a !== '--keep');
if (!slug || !scene || !plate) { console.log('Usage: node scripts/make-cover.mjs <slug> "<prompt>" "<PLATE>" [--keep]'); process.exit(1); }
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const dir = path.join(root, 'blog', slug);
const raw = path.join(dir, 'cover-raw.png');
const run = (cmd, a) => console.log(execFileSync(cmd, a, { encoding: 'utf8', cwd: root }).trim());
run('node', ['scripts/gen-image-gemini.mjs', raw, scene + ' Leave the top centre of the picture as calm sky or soft background for a title banner.']);
run('python', ['scripts/compose_cover.py', raw, dir, plate]);
if (!keep) fs.unlinkSync(raw);
