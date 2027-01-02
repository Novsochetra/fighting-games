import { describe, expect, it } from 'vitest';
import { HAMMER } from '../../../src/data/enemies/siege-brute-beats.js';
import { afterBlow, hammerPose } from '../../../src/sim/bosses/siege-brute/fist-poses.js';

const duel = { time: 0 };
const posesOf = (act) =>
  Array.from({ length: HAMMER.over }, (_, age) => hammerPose(duel, { ...act, age }));
const inOrder = (poses) =>
  poses.map(String).filter((pose, i, all) => i === 0 || pose !== all[i - 1]);

describe('the Siege Brute with his hammer fist', () => {
  it('lifts it, steps up to the hero with it, strikes, presses it in and pulls it out', () => {
    const shown = inOrder(posesOf({ from: 300, to: 220 }));
    expect(shown.slice(0, 3)).toEqual(['idle,0', 'swing,0', 'fist,0']);
    expect(shown.filter((pose) => pose.startsWith('stride')).length).toBeGreaterThanOrEqual(3);
    expect(shown.slice(-5)).toEqual(['swing,1', 'fist,1', 'swing,2', 'swing,3', 'idle,0']);
  });

  it('never slides: while he comes up to the hero, his legs walk', () => {
    const walks = posesOf({ from: 300, to: 210 }).slice(HAMMER.lock + 2, HAMMER.swings);
    expect(new Set(walks.map(([strip]) => strip))).toEqual(new Set(['stride']));
  });

  it('keeps his feet where they are if he stands near enough already', () => {
    const poses = posesOf({ from: 300, to: 294 });
    expect(poses.every(([strip]) => strip !== 'stride')).toBe(true);
  });

  it('comes out of a leap the same way', () => {
    expect([0, 10, 20, 40].map((since) => String(afterBlow(duel, since)))).toEqual([
      'fist,1',
      'swing,2',
      'swing,3',
      'idle,0',
    ]);
  });
});
