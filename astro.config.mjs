import { defineConfig } from 'astro/config';
import mdx from '@astrojs/mdx';
import react from '@astrojs/react';
import tailwindcss from '@tailwindcss/vite';
import remarkMath from 'remark-math';
import remarkGfm from 'remark-gfm';
import rehypeKatex from 'rehype-katex';
import { unified } from '@astrojs/markdown-remark';

// For GitHub Pages set SITE=https://<user>.github.io and BASE=/<repo>
const base = process.env.BASE || '/';
export default defineConfig({
  site: process.env.SITE || undefined,
  base,
  output: 'static',
  trailingSlash: 'always',
  integrations: [mdx(), react()],
  markdown: {
    processor: unified({
      remarkPlugins: [remarkGfm, remarkMath],
      rehypePlugins: [[rehypeKatex, { strict: false }]],
    }),
  },
  vite: { plugins: [tailwindcss()] },
});
