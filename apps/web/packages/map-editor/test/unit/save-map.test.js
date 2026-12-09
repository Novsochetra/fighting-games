import { describe, expect, it, vi } from 'vitest';
import { onMapSaved } from '../../src/live.js';
import { announceSaved, saveMap, SAVE_ADDRESS } from '../../src/save-map.js';

const answer = (status, json) =>
  Promise.resolve({ ok: status < 300, status, json: () => Promise.resolve(json) });

describe('saving a map', () => {
  it('puts the map to the dev server, by game and file', async () => {
    const fetch = vi.fn(() => answer(200, { saved: true }));

    expect(await saveMap(fetch, { game: 'g', file: 'a.js', map: { name: 'A' } })).toEqual({
      saved: true,
    });
    expect(fetch).toHaveBeenCalledWith(SAVE_ADDRESS, expect.objectContaining({ method: 'PUT' }));
    expect(JSON.parse(fetch.mock.calls[0][1].body)).toEqual({
      game: 'g',
      file: 'a.js',
      map: { name: 'A' },
    });
  });

  it('says what the server refused, or that it is not running', async () => {
    const refused = () => answer(422, { error: 'name is missing' });
    const down = () => Promise.reject(new TypeError('Failed to fetch'));

    expect(await saveMap(refused, {})).toEqual({ saved: false, message: 'name is missing' });
    expect((await saveMap(down, {})).message).toMatch('npm run dev');
  });

  it("tells the game's tab its map was saved, and only that game's", () => {
    const listeners = [];
    const channel = {
      addEventListener: (_, listener) => listeners.push(listener),
      postMessage: (data) => listeners.forEach((listener) => listener({ data })),
    };
    const heard = vi.fn();
    onMapSaved(channel, 'g', heard);

    announceSaved(channel, { game: 'other', file: 'b.js' });
    announceSaved(channel, { game: 'g', file: 'a.js' });

    expect(heard.mock.calls).toEqual([['a.js']]);
  });
});
