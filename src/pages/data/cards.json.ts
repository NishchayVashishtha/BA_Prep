import { allCards } from '../../lib/content';
export async function GET() {
  return new Response(JSON.stringify(await allCards()), { headers: { 'Content-Type': 'application/json' } });
}
