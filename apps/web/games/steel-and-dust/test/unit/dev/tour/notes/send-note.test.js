import { describe, expect, it } from 'vitest';

import { NOTE_ADDRESS, sendNote } from '../../../../../dev/tour/src/notes/send-note.js';

const answer = (status, json) => ({ ok: status === 200, status, json: async () => json });

describe('sending a note', () => {
  it('posts it and gives back its ticket', async () => {
    const sent = [];
    const fetch = async (url, { method, body }) => {
      sent.push([url, method, JSON.parse(body)]);

      return answer(200, { key: 'SAD-8', picture: true });
    };

    expect(await sendNote(fetch, { title: 'a' })).toEqual({
      saved: true,
      key: 'SAD-8',
      picture: true,
    });
    expect(sent).toEqual([[NOTE_ADDRESS, 'POST', { title: 'a' }]]);
  });

  it('gives what the server said was wrong, or that it is not there', async () => {
    const refused = await sendNote(async () => answer(502, { error: 'Log in first.' }), {});
    const gone = await sendNote(async () => {
      throw new TypeError('Failed to fetch');
    }, {});

    expect(refused).toEqual({ saved: false, message: 'Log in first.' });
    expect(gone.message).toMatch(/npm run dev/);
  });
});
