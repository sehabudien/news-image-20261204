// THE WORLD IN ONE DAY — 4 December 2026 (v2 front page).
//
// The entry image is drawn by draw_frontpage.py (PIL vector shapes, no
// photographs) and held in this repository as entry.png. This program
// copies it to /output/entry.png, byte for byte, on every run.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const here = new URL(".", import.meta.url);
const image = readFileSync(new URL("entry.png", here));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

mkdirSync(outDir, { recursive: true });
writeFileSync(join(outDir, "entry.png"), image);

// Self-check against the gate's limits (whole PNG, at most 1 MiB and
// 1024 by 1024 pixels), reported on stderr only: the copy above is
// written either way, so a local run shows a refusal before submit.
const MAX_BYTES = 1048576;
const problems: string[] = [];
if (image.length > MAX_BYTES) {
  problems.push(`entry.png is ${image.length} bytes (max ${MAX_BYTES})`);
}
const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng =
  image.length >= 24 && pngMagic.every((b, i) => image[i] === b) &&
  image.toString("ascii", 12, 16) === "IHDR";
if (!isPng) {
  problems.push("entry.png is not a PNG whose size can be read");
} else {
  const width = image.readUInt32BE(16);
  const height = image.readUInt32BE(20);
  console.error(`main.ts: entry.png is ${width}x${height} pixels`);
  if (width > 1024 || height > 1024) {
    problems.push(`entry.png is ${width}x${height} pixels (max 1024x1024)`);
  }
}
for (const p of problems) console.error(`main.ts: gate would refuse it — ${p}`);

console.error(`main.ts: wrote entry.png (${image.length} bytes) to ${outDir}`);
