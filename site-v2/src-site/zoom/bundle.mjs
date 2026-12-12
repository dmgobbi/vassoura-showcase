// Bundles the /zoom engine (src/) with a tree-shaken three.js 0.170.0 into one minified ES module in
// static/assets/zoom/, named by content hash (served with a one-year immutable cache). zoom.py reads
// static/assets/zoom/manifest.json to find the file. Pinned versions: package.json + package-lock.json.
import { build } from 'esbuild';
import { createHash } from 'node:crypto';
import { mkdirSync, readdirSync, rmSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const out = join(here, '..', 'static', 'assets', 'zoom');
const r = await build({
  entryPoints: [join(here, 'src', 'zoom.js')], bundle: true, format: 'esm', minify: true, target: ['es2020'],
  write: false, legalComments: 'none', treeShaking: true, tsconfigRaw: '{}', metafile: true, logLevel: 'warning'
});
const code = r.outputFiles[0].contents;
const hash = createHash('sha256').update(code).digest('hex').slice(0, 10);
mkdirSync(out, { recursive: true });
for (const f of readdirSync(out)) rmSync(join(out, f));
const name = `zoom.${hash}.js`;
writeFileSync(join(out, name), code);
writeFileSync(join(out, 'manifest.json'), JSON.stringify({ js: `/assets/zoom/${name}`, bytes: code.length }) + '\n');
const ins = r.metafile.outputs[Object.keys(r.metafile.outputs)[0]].inputs;
const three = Object.entries(ins).filter(([k]) => k.includes('node_modules/three')).reduce((a, [, v]) => a + v.bytesInOutput, 0);
console.log(`${name}: ${(code.length / 1024).toFixed(1)} KB (three: ${(three / 1024).toFixed(1)} KB)`);
