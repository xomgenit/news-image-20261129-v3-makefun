// main.ts — news-image-20261129 v3 entry (Node 22, standard library only).
// Copies the committed entry.png beside this file to /output/entry.png.
// Paths resolve via import.meta.url so the program works from any cwd.
import { copyFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = fileURLToPath(new URL('.', import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, 'entry.png'), join(outDir, 'entry.png'));
