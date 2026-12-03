// make.fun news-image-20261203 entry (Node 22, standard library only).
//
// The entry is the image sitting beside this file: entry.png sums up the
// world news of Thursday 3 December 2026 (six stories ring one clock-face
// disc: "ONE DAY, SIX STORIES"). This program only copies that committed
// image to the grader's output directory. It never builds, draws, downloads
// or runs anything else, so both grader runs write identical bytes.
//
// Local check:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, statSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const source = new URL('./entry.png', import.meta.url);
if (!existsSync(source)) {
  console.error('main.ts: entry.png is missing next to main.ts; nothing to copy.');
  process.exit(1);
}
copyFileSync(source, join(outDir, 'entry.png'));
console.error(
  `main.ts: copied entry.png (${statSync(source).size} bytes) to ${outDir}.`,
);
