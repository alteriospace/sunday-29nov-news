// Sunday 29 November 2026, one image: writes the pre-rendered front page to <output>/entry.png.
// The page is drawn from design/build.py (story data + SVG scenes) and rendered once with headless Chrome;
// at run time there is no network and no browser, so this program only moves the finished bytes.
//
// Local run: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const bytes = readFileSync(new URL('./entry.png', import.meta.url));

// The gate's limits: a PNG of at most 1 MiB and 1024x1024. Warn on stderr (never fail) if the image drifts past them.
const PNG_SIG = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng = PNG_SIG.every((v, i) => bytes[i] === v);
const width = isPng ? bytes.readUInt32BE(16) : 0;
const height = isPng ? bytes.readUInt32BE(20) : 0;
if (!isPng) console.error('entry.png is not a PNG');
if (bytes.length > 1048576) console.error(`entry.png is ${bytes.length} bytes, over 1 MiB`);
if (width > 1024 || height > 1024) console.error(`entry.png is ${width}x${height}, over 1024x1024`);

// Write a fresh file (not a copy) so the result never inherits /bot's read-only mode.
writeFileSync(join(outDir, 'entry.png'), bytes);
