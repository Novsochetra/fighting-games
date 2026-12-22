import { describe, expect, it } from 'vitest';
import { readSettings } from '../../../src/app/read-settings.js';
import { DEFAULT_SETTINGS, SETTINGS_KEY } from '../../../src/data/settings.js';

const storageWith = (text) => ({ getItem: (key) => (key === SETTINGS_KEY ? text : null) });
const read = (kept) => readSettings(storageWith(JSON.stringify(kept)));

describe('the settings a browser kept', () => {
  it('come back as they were', () => {
    const kept = { ...DEFAULT_SETTINGS, name: 'Red Naga', map: 2, look: 4, music: 0, invert: true };

    expect(read(kept)).toEqual(kept);
  });

  it('fall back one by one where a value does not fit', () => {
    const settings = read({ map: 9, look: -1, bots: 0, music: 'loud', quality: 'best', level: 2 });

    expect(settings).toEqual({ ...DEFAULT_SETTINGS, level: 2, name: settings.name });
  });

  it('start from the defaults, with a callsign, when nothing can be read', () => {
    for (const text of [null, 'null', '{broken']) {
      const settings = readSettings(storageWith(text));

      expect(settings).toEqual({ ...DEFAULT_SETTINGS, name: settings.name });
      expect(settings.name).toMatch(/^\w+ \w+$/);
    }
  });
});
