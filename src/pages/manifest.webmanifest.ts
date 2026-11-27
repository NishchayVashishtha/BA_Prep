import { url } from '../lib/base';
export function GET() {
  const m = {
    name: 'PS Launchpad', short_name: 'PS Launchpad', description: 'Business Analyst interview prep, offline.',
    start_url: url(''), scope: url(''), display: 'standalone', background_color: '#fbfbfa', theme_color: '#1d4ed8',
    icons: [
      { src: url('icons/icon-192.png'), sizes: '192x192', type: 'image/png' },
      { src: url('icons/icon-512.png'), sizes: '512x512', type: 'image/png' },
      { src: url('icons/icon-maskable-512.png'), sizes: '512x512', type: 'image/png', purpose: 'maskable' },
    ],
  };
  return new Response(JSON.stringify(m), { headers: { 'Content-Type': 'application/manifest+json' } });
}
