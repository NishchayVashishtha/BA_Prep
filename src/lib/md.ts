import { unified } from 'unified';
import remarkParse from 'remark-parse';
import remarkGfm from 'remark-gfm';
import remarkMath from 'remark-math';
import remarkRehype from 'remark-rehype';
import rehypeKatex from 'rehype-katex';
import rehypeStringify from 'rehype-stringify';

const proc = unified()
  .use(remarkParse)
  .use(remarkGfm)
  .use(remarkMath)
  .use(remarkRehype)
  .use(rehypeKatex, { strict: false, throwOnError: false })
  .use(rehypeStringify);

const cache = new Map<string, string>();

/** Render markdown (+ KaTeX) to an HTML string at build time. */
export function md(src: string | number | undefined | null): string {
  if (src === undefined || src === null) return '';
  const s = String(src);
  const hit = cache.get(s);
  if (hit !== undefined) return hit;
  const out = String(proc.processSync(s));
  cache.set(s, out);
  return out;
}

/** Same but strips the wrapping <p> so it can be used inline (options, steps). */
export function mdInline(src: string | number | undefined | null): string {
  const h = md(src).trim();
  const m = h.match(/^<p>([\s\S]*)<\/p>$/);
  return m && !m[1].includes('<p>') ? m[1] : h;
}
