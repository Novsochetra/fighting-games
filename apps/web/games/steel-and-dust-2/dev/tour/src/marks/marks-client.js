export const MARKS_ADDRESS = '/api/dev/marks';
export const CHECK_ADDRESS = '/api/dev/check';
export const GAME = 'steel-and-dust-2';

async function ask(fetch, address, request) {
  try {
    const response = await fetch(address, request);
    const answer = await response.json().catch(() => ({}));

    return response.ok
      ? { ok: true, ...answer }
      : { ok: false, message: answer.error ?? `That failed (${response.status}).` };
  } catch {
    return { ok: false, message: 'The dev server is not running (npm run dev).' };
  }
}

const sent = (method, body) => ({
  method,
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ game: GAME, ...body }),
});

export const createMarksClient = (fetch) => ({
  load: (scene) => ask(fetch, `${MARKS_ADDRESS}?${new URLSearchParams({ game: GAME, scene })}`),
  setState: (change) => ask(fetch, MARKS_ADDRESS, sent('PUT', change)),
  circle: (circle) => ask(fetch, MARKS_ADDRESS, sent('POST', circle)),
  startCheck: (place) => ask(fetch, CHECK_ADDRESS, sent('POST', place)),
  job: () => ask(fetch, CHECK_ADDRESS),
});
