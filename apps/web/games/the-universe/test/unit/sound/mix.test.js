import { describe, expect, it } from 'vitest';
import { eased, loopLevels, songFor } from '../../../src/sound/mix.js';

const MEADOW = {
  mode: 'ground',
  wind: 0.2,
  rain: 0,
  air: 1,
  height: 0,
  aboveSea: 60,
  isFlying: false,
  lift: 0,
  pace: 0,
};
const levels = (changes) => loopLevels({ ...MEADOW, ...changes });

describe('the song', () => {
  it('follows the place', () => {
    expect(songFor({ mode: 'cosmic', isStory: true })).toBe('before-stars');
    expect(songFor({ mode: 'orbit' })).toBe('drift');
    expect(songFor({ mode: 'ship' })).toBe('full-sail');
    expect(songFor({ mode: 'map' })).toBe('full-sail');
    expect(songFor({ mode: 'ground' })).toBe('first-steps');
    expect(songFor({ mode: 'ground', isUnder: true })).toBe('under');
  });
});

describe('the sounds of the place', () => {
  it('are silent in space and only of the water below it', () => {
    expect(Object.values(loopLevels({ mode: 'orbit' })).every((level) => level === 0)).toBe(true);

    const { under, ...rest } = levels({ isUnder: true, rain: 1 });
    expect(under).toBeGreaterThan(0);
    expect(Object.values(rest).every((level) => level === 0)).toBe(true);
  });

  it('have no wind where there is no air', () => {
    expect(levels({ air: 0 }).wind).toBe(0);
    expect(levels({ wind: 0.9 }).wind).toBeGreaterThan(levels({ wind: 0.1 }).wind);
  });

  it('have waves near the sea and rain under the clouds', () => {
    expect(levels({ aboveSea: 2 }).sea).toBeGreaterThan(0);
    expect(levels({ aboveSea: Infinity }).sea).toBe(0);
    expect(levels({ rain: 1 }).rain).toBeGreaterThan(0);
    expect(levels({ rain: 1, height: 400 }).rain).toBe(0);
  });

  it('have a jet that works harder to climb', () => {
    expect(levels({}).jet).toBe(0);
    expect(levels({ isFlying: true, lift: 1 }).jet).toBeGreaterThan(levels({ isFlying: true }).jet);
  });

  it('stay between silent and full', () => {
    const storm = levels({ wind: 9, rain: 1, height: 160, aboveSea: 0, pace: 900, isFlying: true });
    const all = [...Object.values(storm), loopLevels({ mode: 'ship', throttle: 5 }).engine];

    expect(all.every((level) => level >= 0 && level <= 1)).toBe(true);
  });
});

describe('a level that moves', () => {
  it('gets there and stays there', () => {
    const states = Array.from({ length: 300 }).reduce(
      (list) => [...list, eased(list.at(-1), 0.6, 1 / 60, 1)],
      [0],
    );

    expect(states[30]).toBeGreaterThan(states[1]);
    expect(states.at(-1)).toBe(0.6);
  });
});
