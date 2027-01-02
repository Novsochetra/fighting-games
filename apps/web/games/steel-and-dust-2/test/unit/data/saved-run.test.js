import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { sanitizeSavedRun, storedRun } from '../../../src/data/saved-run.js';

const RUN = {
  mission: 4,
  score: 6200,
  coins: 37,
  playTime: 14400,
  continues: 1,
  lives: 3,
  ultMeter: 42.5,
};

describe('a saved run', () => {
  it('loads as it was saved', () => {
    expect(sanitizeSavedRun(RUN)).toEqual(RUN);
    const last = MISSIONS.at(-1);
    const stored = { ...RUN, mission: last.slot, lives: 5, ultMeter: 200 };
    expect(sanitizeSavedRun(stored)).toMatchObject({ mission: last.index });
  });

  it('comes back to its own mission, wherever that is in the list', () => {
    for (const { index, slot } of MISSIONS) {
      const stored = storedRun({ ...RUN, mission: index });

      expect(stored.mission).toBe(slot);
      expect(sanitizeSavedRun(stored)).toEqual({ ...RUN, mission: index });
    }
  });

  it('is let go as nothing once it has ended', () => {
    expect(storedRun(null)).toBeNull();
  });

  it('saved on the mission taken out loads as no run', () => {
    expect(sanitizeSavedRun({ ...RUN, mission: 19 })).toBeNull();
  });

  it('keeps only what a run carries', () => {
    expect(sanitizeSavedRun({ ...RUN, hero: 'blue' })).toEqual(RUN);
  });

  it('keeps a run saved before the purse, with an empty purse', () => {
    const { coins, ...older } = RUN;
    expect(coins).toBeGreaterThan(0);
    expect(sanitizeSavedRun(older)).toEqual({ ...RUN, coins: 0 });
  });

  it('loads as no run at all when it is missing or broken', () => {
    expect(sanitizeSavedRun(null)).toBeNull();
    expect(sanitizeSavedRun('mission 5')).toBeNull();
    expect(sanitizeSavedRun({ ...RUN, mission: MISSIONS.at(-1).slot + 1 })).toBeNull();
    expect(sanitizeSavedRun({ ...RUN, mission: 1.5 })).toBeNull();
    expect(sanitizeSavedRun({ ...RUN, lives: 0 })).toBeNull();
    expect(sanitizeSavedRun({ ...RUN, lives: 7 })).toBeNull();
    expect(sanitizeSavedRun({ ...RUN, score: -1 })).toBeNull();
    expect(sanitizeSavedRun({ ...RUN, playTime: '9' })).toBeNull();
    expect(sanitizeSavedRun({ ...RUN, ultMeter: 201 })).toBeNull();
    expect(sanitizeSavedRun({ ...RUN, continues: undefined })).toBeNull();
    expect(sanitizeSavedRun({ ...RUN, coins: -3 })).toBeNull();
    expect(sanitizeSavedRun({ ...RUN, coins: 2.5 })).toBeNull();
    expect(sanitizeSavedRun({ ...RUN, coins: '40' })).toBeNull();
  });
});
