// news-image-20261204 entrypoint (Node 22, standard library only).
// The poster is drawn at build time and committed as entry.png beside this
// file. This program copies it, byte for byte, to the grader's output
// directory. No network, no randomness, no clock: every run writes the
// same bytes. It also prints a warning on stderr if the picture would fail
// the gate's size limits, so a local run shows it before submission.
//
// Local run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, 'entry.png');
const dst = join(outDir, 'entry.png');

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dst);

// Read back what was written and prove it is the same file: the grader
// runs this program twice and both runs must write the same bytes.
const sha = (buf) => createHash('sha256').update(buf).digest('hex');
const srcBuf = readFileSync(src);
const dstBuf = readFileSync(dst);
if (sha(srcBuf) !== sha(dstBuf)) {
  console.error('error: written entry.png does not match the committed one');
  process.exit(1);
}
const size = statSync(src).size;
const pngSig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng = srcBuf.length >= 24 && pngSig.every((v, i) => srcBuf[i] === v);
const width = isPng ? srcBuf.readUInt32BE(16) : 0;
const height = isPng ? srcBuf.readUInt32BE(20) : 0;

if (!isPng) console.error('warning: entry.png is not a PNG');
if (size > 1048576) console.error(`warning: entry.png is ${size} bytes, over the 1 MiB gate cap`);
if (width > 1024 || height > 1024) console.error(`warning: entry.png is ${width}x${height}, over the 1024x1024 gate cap`);
console.log(`wrote entry.png: ${size} bytes, ${width}x${height}`);
