import { describe, expect, it } from 'vitest';
import { BALAHA } from '../../../../src/data/gallop-run.js';
import { stride, waterRow } from '../../../../src/sim/gallop/gait.js';

const horse = (extra) => ({ mode: 'pulling', x: 500, y: BALAHA.waterY, hop: 0, gait: 0, ...extra });

describe('where Balaha runs', () => {
  it('is on the row of the raft as he draws it, on a further one as he leaves, and else on stone', () => {
    expect(waterRow({ horse: horse() })).toBe(BALAHA.waterY);
    expect(waterRow({ horse: horse({ mode: 'standing', y: 184 }) })).toBeNull();
    expect(waterRow({ horse: horse({ mode: 'going', y: 178 }) })).toBeNull();
    expect(waterRow({ horse: horse({ mode: 'going', y: BALAHA.leaves, hop: 5 }) })).toBeNull();
    expect(waterRow({ horse: horse({ mode: 'going', y: BALAHA.leaves }) })).toBe(BALAHA.leaves);
  });

  it('is marked by his hooves on that row, and each shakes what stands in the lake', () => {
    const game = { io: { sfx: () => {} } };
    const leaving = horse({ mode: 'going', y: BALAHA.leaves, facing: -1 });
    const gallop = { horse: leaving, prints: [], struck: Infinity };
    for (let i = 0; i < 40; i++) {
      stride(game, gallop, 2);
    }

    expect(gallop.prints.length).toBeGreaterThan(2);
    expect(gallop.prints.every(({ y }) => y === BALAHA.leaves)).toBe(true);
    expect(gallop.struck).toBe(0);
  });
});
