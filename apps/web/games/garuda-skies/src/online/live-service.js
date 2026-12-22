import { liveUrlFor } from '../../../../packages/host/src/live-url.js';

export const LIVE_SERVICE_URL = 'https://arcadelive-production.up.railway.app';
const GAME = 'garuda-skies';

export function arenaAddress(location, { role, code, name, look }) {
  const address = new URL('/api/arena', liveUrlFor(location, LIVE_SERVICE_URL));
  address.protocol = address.protocol === 'http:' ? 'ws:' : 'wss:';
  const ask = { game: GAME, role, name, look: String(look), ...(code && { code }) };
  address.search = new URLSearchParams(ask).toString();

  return address.href;
}

export async function askWhoIsFlying({ fetch, location }) {
  try {
    const service = liveUrlFor(location, LIVE_SERVICE_URL);
    const address = new URL(`/api/arena/status?game=${GAME}`, service);
    const answer = await fetch(address, { signal: AbortSignal.timeout?.(6000) });
    const { pilots } = answer.ok ? await answer.json() : {};

    return Number.isInteger(pilots) ? pilots : null;
  } catch {
    return null;
  }
}
