// news-image-20261204 — COPY-ONLY entrypoint.
// Copies the pre-rendered entry.png (drawn at build time by draw.py) to the
// output directory. No network, no argv, never runs draw.py.
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const SRC = join(dirname(fileURLToPath(import.meta.url)), "entry.png");
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const OUT = join(OUT_DIR, "entry.png");

const bytes = readFileSync(SRC);

// PNG magic
const MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (bytes.length < 33 || !bytes.subarray(0, 8).equals(MAGIC)) {
  throw new Error("entry.png: bad PNG magic");
}
if (bytes.length > 1048576) {
  throw new Error("entry.png: over 1 MiB");
}
// IHDR: width bytes 16-19, height bytes 20-23, big-endian
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width !== 1024 || height !== 1024) {
  throw new Error(`entry.png: expected 1024x1024, got ${width}x${height}`);
}

mkdirSync(OUT_DIR, { recursive: true });
writeFileSync(OUT, bytes);

// verify the copy byte-for-byte
const copied = readFileSync(OUT);
if (!copied.equals(bytes)) {
  throw new Error("entry.png: copy differs from source");
}
console.log(`copied entry.png (${bytes.length} bytes, 1024x1024) to ${OUT}`);
