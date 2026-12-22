import { changedDocs, forget, saveRequest } from './edit-session.js';

export const SAVE_ADDRESS = '/api/dev/scene';
const GAME = 'steel-and-dust-2';

async function saveDocument(fetch, request) {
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

// each document with changes is written in turn, until one cannot be; the ones written are let
// go of, as their files now say what they say
export async function saveEdits(fetch, session) {
  const files = [];
  for (const doc of changedDocs(session)) {
    const result = await saveDocument(fetch, saveRequest(session, doc));
    if (!result.saved) {
      return { files, failed: { doc, message: result.message } };
    }

    files.push(...result.files);
    forget(session, doc);
  }

  return { files, failed: null };
}
