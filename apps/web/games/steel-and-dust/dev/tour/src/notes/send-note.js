export const NOTE_ADDRESS = '/api/dev/note';

export async function sendNote(fetch, note) {
  try {
    const response = await fetch(NOTE_ADDRESS, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(note),
    });
    const answer = await response.json().catch(() => ({}));

    return response.ok
      ? { saved: true, ...answer }
      : { saved: false, message: answer.error ?? `Saving failed (${response.status}).` };
  } catch {
    return { saved: false, message: 'The dev server is not running (npm run dev).' };
  }
}
