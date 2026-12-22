import { describe, expect, it } from 'vitest';
import { DEFAULT_SETTINGS, SETTING_TABS, STEERING } from '../../../src/data/settings.js';

const rows = SETTING_TABS.flatMap((tab) => tab.rows);

function stepped(row, by, times, from = DEFAULT_SETTINGS) {
  let settings = { ...from };
  for (let i = 0; i < times; i++) {
    settings = { ...settings, ...row.step(settings, by) };
  }

  return settings;
}

describe('the settings screen’s rows', () => {
  it.each(rows)('shows $label for every value it can be stepped to', (row) => {
    for (const by of [-1, 1]) {
      for (let times = 0; times < 8; times++) {
        expect(row.show(stepped(row, by, times))).toMatch(/\S/);
      }
    }
  });

  it.each(rows.filter(({ id }) => id === 'effects' || id === 'music'))(
    'keeps $id between nothing and full, on even steps',
    (row) => {
      expect(stepped(row, 1, 9)[row.id]).toBe(1);
      expect(stepped(row, -1, 9)[row.id]).toBe(0);
      expect(stepped(row, -1, 1, { [row.id]: 1 })[row.id]).toBe(0.8);
    },
  );

  it('steps the steering round its three choices and back', () => {
    const row = rows.find(({ id }) => id === 'steering');

    expect(stepped(row, 1, 3).steering).toBe(DEFAULT_SETTINGS.steering);
    expect(stepped(row, -1, 2).steering).toBe('sharp');
    expect(Object.keys(STEERING)).toEqual(['soft', 'normal', 'sharp']);
  });

  it('starts from a value every row knows', () => {
    for (const row of rows) {
      expect(row.show(DEFAULT_SETTINGS)).not.toBeUndefined();
    }
  });
});
