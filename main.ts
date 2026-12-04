// The World in One Day — 4 December 2026 (Node 22, standard library only).
// The image is code-drawn by draw_news.py and shipped as entry.png beside this
// file; this program copies it to /output/entry.png, byte for byte.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, statSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const src = new URL('./entry.png', import.meta.url);
const dst = join(outDir, 'entry.png');

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dst);

// The gate takes a whole PNG or JPEG of at most 1 MiB and 1024 by 1024 pixels.
// This check only names a problem on stderr; it never changes the bytes copied.
import { readFileSync } from 'node:fs';
const head = readFileSync(dst);
const isPng = head.length >= 24 && head.subarray(0, 8).equals(Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]));
const width = isPng ? head.readUInt32BE(16) : 0;
const height = isPng ? head.readUInt32BE(20) : 0;
const bytes = statSync(dst).size;
const problems: string[] = [];
if (bytes > 1048576) problems.push(`entry.png is ${bytes} bytes (gate max 1048576)`);
if (isPng && (width > 1024 || height > 1024)) problems.push(`entry.png is ${width}x${height} pixels (gate max 1024x1024)`);
if (!isPng) problems.push('entry.png is not a PNG');
if (problems.length > 0) {
  for (const p of problems) console.error(`main.ts: ${p}`);
} else {
  console.error(`main.ts: copied entry.png (${bytes} bytes, ${width}x${height} pixels)`);
}
