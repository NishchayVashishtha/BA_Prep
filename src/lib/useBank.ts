import { useEffect, useState } from 'react';
import type { PQuestion, PCard } from './types';

const base = () => (import.meta.env.BASE_URL || '/').replace(/\/?$/, '/');
let bankP: Promise<PQuestion[]> | null = null;
let cardsP: Promise<PCard[]> | null = null;
export const fetchBank = () => (bankP ??= fetch(base() + 'data/bank.json').then((r) => r.json()).catch(() => { bankP = null; return []; }));
export const fetchCards = () => (cardsP ??= fetch(base() + 'data/cards.json').then((r) => r.json()).catch(() => { cardsP = null; return []; }));
export function useBank() {
  const [b, setB] = useState<PQuestion[] | null>(null);
  useEffect(() => { fetchBank().then(setB); }, []);
  return b;
}
export function useCards() {
  const [b, setB] = useState<PCard[] | null>(null);
  useEffect(() => { fetchCards().then(setB); }, []);
  return b;
}
