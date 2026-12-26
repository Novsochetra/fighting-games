import { describe, expect, it } from 'vitest';
import { ISLE } from '../../../../src/data/gallop-scenery.js';
import { updateIsle } from '../../../../src/sim/gallop/isle.js';
import { createGallopGame } from '../../../support/gallop-game.js';

const CANOE = 4;

function rideFrom(beat) {
  const game = createGallopGame();
  const { gallop } = game;
  const marks = [0, 600, 1200, 1800, 2400].map((way) => ({ way, field: 'lake' }));
  Object.assign(gallop.run, { beat, marks, way: marks[beat].way });
  gallop.isle = ISLE.ofBeat[beat - 1];

  return {
    gallop,

    goOn: (way) => {
      for (let i = 0; i < way; i += 2) {
        gallop.run.way += 2;
        updateIsle(game, gallop);
      }
    },
  };
}

describe('the island of the temple', () => {
  it('comes nearer only behind the trees that hide it, once those have come before it', () => {
    const { gallop, goOn } = rideFrom(CANOE);
    const before = gallop.isle;
    goOn(ISLE.waits[CANOE] + 2);
    expect(gallop.cover).not.toBeNull();
    expect(gallop.isle).toBe(before);

    goOn(1200);
    expect(gallop.isle).toBe(ISLE.ofBeat[CANOE]);
    expect(gallop.cover).toBeNull();
  });

  it('keeps the palms back till the canoe has gone by', () => {
    const { gallop, goOn } = rideFrom(CANOE);
    goOn(ISLE.waits[CANOE] - 10);

    expect(ISLE.waits[CANOE]).toBeGreaterThan(200);
    expect(gallop.cover).toBeNull();
  });
});
