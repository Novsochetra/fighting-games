import { describe, expect, it } from 'vitest';
import { PLUNGE } from '../../../../src/data/gallop-plunges.js';
import { LAKE_SPRITES } from '../../../../src/data/lake-sprites.js';
import { updatePlunges } from '../../../../src/sim/gallop/plunges.js';

const splashAt = (x) => ({ kind: 'splash', x, y: 196, time: 0 });

function aLake(summons) {
  const gallop = { lake: { from: 100, to: 900 }, plunges: [] };

  return { game: { summons, gallop }, gallop };
}

describe('a body gone into the lake of the Gallop', () => {
  it('throws up the painted spray in place of the splash of any other lake', () => {
    const elsewhere = splashAt(40);
    const { game, gallop } = aLake([splashAt(300), elsewhere, { kind: 'burst', x: 300 }]);
    updatePlunges(game, gallop, 0);

    expect(gallop.plunges).toEqual([{ x: 300, y: 196, time: 0 }]);
    expect(game.summons).toEqual([elsewhere, { kind: 'burst', x: 300 }]);
  });

  it('leaves it behind on the water, till the last ring has gone', () => {
    const { game, gallop } = aLake([splashAt(300)]);
    updatePlunges(game, gallop, 2);
    updatePlunges(game, gallop, 2);
    expect(gallop.plunges).toEqual([{ x: 298, y: 196, time: 1 }]);

    for (let i = 0; i < PLUNGE.ticks; i++) {
      updatePlunges(game, gallop, 2);
    }

    expect(gallop.plunges).toEqual([]);
  });

  it('is made of frames the painted sheets have, all shown within its while', () => {
    for (const { name, from, every, frames } of [...PLUNGE.parts, ...PLUNGE.rings]) {
      expect(LAKE_SPRITES[name].frames, name).toBe(frames);
      expect(from + every * frames, name).toBeLessThanOrEqual(PLUNGE.ticks);
    }
  });
});
