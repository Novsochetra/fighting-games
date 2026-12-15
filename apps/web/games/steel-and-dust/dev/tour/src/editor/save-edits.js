import { changedMissions, forget, saveRequest } from './edit-session.js';

export const SAVE_ADDRESS = '/api/dev/scene';
const GAME = 'steel-and-dust';

async function saveMission(fetch, request) {
  try {
    const response = await fetch(SAVE_ADDRESS, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ game: GAME, ...request }),
    });
    const answer = await response.json().catch(() => ({}));

    return response.ok
      ? { saved: true, files: answer.files ?? [] }
      : { saved: false, message: answer.error ?? `Saving failed (${response.status}).` };
  } catch {
    return { saved: false, message: 'The dev server is not running (npm run dev).' };
  }
}

// each mission with changes is written in turn, until one cannot be; the ones written are let go
// of, as their files now say what they say
export async function saveEdits(fetch, session) {
  const files = [];
  for (const mission of changedMissions(session)) {
    const result = await saveMission(fetch, saveRequest(session, mission));
    if (!result.saved) {
      return { files, failed: { mission, message: result.message } };
    }

    files.push(...result.files);
    forget(session, mission);
  }

  return { files, failed: null };
}
