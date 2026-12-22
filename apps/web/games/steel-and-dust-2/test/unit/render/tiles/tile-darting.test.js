import { describe, expect, it } from 'vitest';
import { dartOf, dartedUp } from '../../../../src/render/tiles/tile-darting.js';

const DARTS = {
  near: 8,
  after: 30,
  spurts: [
    { rise: 8, ticks: 4, rest: 10 },
    { rise: 12, ticks: 6, rest: 0 },
  ],
};

const lizard = () => ({ art: { image: { width: 20 }, darts: DARTS }, left: 100 });
const lookAt = (tick, hero) => ({ tick, fighters: [hero] });

describe('a lizard on a wall that is about to break', () => {
  it('runs up in spurts with a rest between them, and stays where the last one ends', () => {
    expect([0, 30, 32, 34, 44, 47, 50, 500].map((since) => dartedUp(DARTS, since))).toEqual([
      0, 0, 4, 8, 8, 14, 20, 20,
    ]);
  });

  it('sits till a hero comes under it, then runs though the hero is gone', () => {
    const piece = lizard();
    const hero = { side: 'player', x: 40 };

    expect(dartOf(piece, lookAt(10, hero))).toBe(0);

    hero.x = 105;
    expect(dartOf(piece, lookAt(20, hero))).toBe(0);

    hero.x = 300;
    expect(dartOf(piece, lookAt(200, hero))).toBe(20);
  });

  it('is back in its place for a run with a hero of its own', () => {
    const piece = lizard();
    dartOf(piece, lookAt(20, { side: 'player', x: 105 }));

    expect(dartOf(piece, lookAt(400, { side: 'player', x: 40 }))).toBe(0);
  });

  it('leaves a piece that does not dart where it is, and raiders do not set one off', () => {
    const raider = { side: 'enemy', x: 105 };

    expect(dartOf({ art: { image: { width: 20 } }, left: 100 }, lookAt(5, raider))).toBe(0);
    expect(dartOf(lizard(), lookAt(500, raider))).toBe(0);
  });
});
