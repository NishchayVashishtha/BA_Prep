// Post-build: write dist/sw.js with a precache list of every file in dist/. Run AFTER pagefind.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';

const dist = path.resolve('dist');
let base = process.env.BASE || '/';
if (!base.startsWith('/')) base = '/' + base;
if (!base.endsWith('/')) base += '/';

const files = [];
(function walk(d) {
  for (const e of fs.readdirSync(d, { withFileTypes: true })) {
    const p = path.join(d, e.name);
    if (e.isDirectory()) walk(p); else files.push(p);
  }
})(dist);

const hash = crypto.createHash('sha1');
const urls = [];
for (const f of files.sort()) {
  const rel = path.relative(dist, f).split(path.sep).join('/');
  if (rel === 'sw.js') continue;
  hash.update(rel); hash.update(fs.readFileSync(f));
  if (rel.endsWith('/index.html') || rel === 'index.html') urls.push(base + rel.replace(/index\.html$/, ''));
  else urls.push(base + rel);
}
const version = hash.digest('hex').slice(0, 12);
const tpl = fs.readFileSync(path.resolve('tools/sw-template.js'), 'utf8');
const out = tpl.replaceAll('__BASE__', base).replace('__VERSION__', () => version).replace('__PRECACHE__', () => JSON.stringify(urls));
fs.writeFileSync(path.join(dist, 'sw.js'), out);
const mb = files.reduce((a, f) => a + fs.statSync(f).size, 0) / 1e6;
console.log(`[precache] ${urls.length} files (${mb.toFixed(1)} MB), version ${version}, base ${base}`);
