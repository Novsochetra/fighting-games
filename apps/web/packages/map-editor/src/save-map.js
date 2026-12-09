import { MAP_SAVED } from './live.js';

export const SAVE_ADDRESS = '/api/dev/maps';

// only the dev server (npm run dev) answers here, so a fetch that fails at all means it is not running
export async function saveMap(fetch, { game, file, map }) {
  try {
    const response = await fetch(SAVE_ADDRESS, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ game, file, map }),
    });
    const answer = await response.json().catch(() => ({}));

    return response.ok
      ? { saved: true }
      : { saved: false, message: answer.error ?? `Saving failed (${response.status}).` };
  } catch {
    return { saved: false, message: 'The dev server is not running (npm run dev).' };
  }
}

export function announceSaved(channel, { game, file }) {
  channel?.postMessage({ type: MAP_SAVED, game, file });
}
