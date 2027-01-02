import { describe, expect, it } from 'vitest';
import { bobOf } from '../../../src/data/bob.js';
import { bobbingDecks, bobDecks } from '../../../src/sim/hazards/bobbing-decks.js';

const ROAD = [
  { x: 100, y: 176, width: 80, bob: 0.7, bobAt: 2.1 },
  { x: 300, y: 150, width: 40 },
];

function afloat(own = {}) {
  const fighter = { x: 140, y: 176, airborne: false };
  const game = {
    tickCount: 0,
    terrain: { platforms: bobbingDecks(ROAD) },
    fighters: [fighter],
    crates: [{ x: 120, y: 179 }],
    breakables: [{ x: 320, y: 150 }],
    ...own,
  };

  return { game, fighter };
}

function rowsOver(ticks, each) {
  const { game, fighter } = afloat();
  for (let tick = 0; tick < ticks; tick++) {
    game.tickCount = tick;
    bobDecks(game);
    each(game, fighter);
  }
}

describe('a deck on a boat', () => {
  it('lifts and sinks a pixel in time with its picture', () => {
    const rows = new Set();
    rowsOver(360, ({ terrain, bobTick }) => {
      const [deck] = terrain.platforms;
      expect(deck.y).toBe(176 + bobOf(ROAD[0], bobTick));
      rows.add(deck.y);
    });

    expect(rows).toEqual(new Set([175, 176, 177]));
  });

  it('keeps the feet and the box on it at its boards, and leaves the others be', () => {
    rowsOver(360, ({ terrain, crates, breakables }, fighter) => {
      expect(fighter.y).toBe(terrain.platforms[0].y);
      expect(crates[0].y).toBe(terrain.platforms[0].y);
      expect(breakables[0].y).toBe(150);
    });
  });

  it('leaves the boat a hero rides to its own ways', () => {
    const { game } = afloat();
    const raft = { x: 500, y: 180, width: 90, bob: 2 };
    game.terrain.platforms.push(raft);
    bobDecks(game);

    expect(raft).toEqual({ x: 500, y: 180, width: 90, bob: 2 });
  });

  it("never moves the road's own list, which the next run starts from", () => {
    rowsOver(360, () => {});

    expect(ROAD[0]).toEqual({ x: 100, y: 176, width: 80, bob: 0.7, bobAt: 2.1 });
    expect(bobbingDecks([ROAD[1]])).toEqual([ROAD[1]]);
  });
});
