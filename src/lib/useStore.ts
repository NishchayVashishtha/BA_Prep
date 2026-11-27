import { useSyncExternalStore } from 'react';
import { subscribe, load, emptyStore, type Store } from './storage';

const server = emptyStore();
/** Subscribe a React island to the localStorage store. SSR/hydration renders empty store first. */
export function useStore(): Store {
  return useSyncExternalStore(subscribe, load, () => server);
}
