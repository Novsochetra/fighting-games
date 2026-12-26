import { beforeEach, describe, expect, it } from 'vitest';
import { LEAPS } from '../../../../src/data/gallop-passers.js';
import { leapX, updateLeaps } from '../../../../src/sim/gallop/leaps.js';
import { createGallopGame } from '../../../support/gallop-game.js';

let gallop;
let raft;
let boats;

beforeEach(() => {
  const game = createGallopGame();
  ({ gallop } = game);
  [raft] = game.boats;
  boats = [raft];
  raft.x = gallop.lake.from + 300;
});

function ride(ticks, pace, each = () => {}) {
  for (let i = 0; i < ticks; i++) {
    gallop.run.way += pace;
    updateLeaps(gallop, boats);
    each();
  }
}

describe('the fish that leap in the wake of the raft', () => {
  it('leap now and then, never a shoal', () => {
    let shown = 0;
    let most = 0;
    ride(1500, 2, () => {
      shown += gallop.leaps.length ? 1 : 0;
      most = Math.max(most, gallop.leaps.length);
    });

    expect(most).toBeLessThanOrEqual(2);
    expect(shown).toBeGreaterThan(200);
  });

  it('come down again and are gone when the raft stops while one is in the air', () => {
    while (!gallop.leaps.length) {
      ride(1, 2);
    }

    ride(6, 2);
    const [leap] = gallop.leaps;
    ride(5, 0);
    expect(leap.time).toBe(11);

    ride(LEAPS.over + LEAPS.breaks, 0);
    expect(gallop.leaps).toEqual([]);
  });

  it('come down astern of the hull, and so never by the horse', () => {
    ride(1500, 2, () => {
      gallop.leaps
        .filter(({ time }) => time <= LEAPS.over)
        .forEach((leap) => {
          const share = leap.time / LEAPS.over;
          expect(leapX(gallop, raft, leap) + LEAPS.along * share).toBeLessThan(raft.x);
        });
    });
  });

  it('keep down while another raft is by', () => {
    const leaps = [];
    boats = [raft, { x: raft.x - 120, width: 100 }];
    ride(1500, 2, () => leaps.push(...gallop.leaps));

    expect(leaps).toEqual([]);
  });

  it('never leap over a bank', () => {
    const leaps = [];
    raft.x = gallop.lake.from + 10;
    ride(1500, 2, () => leaps.push(...gallop.leaps));

    expect(leaps).toEqual([]);
  });
});
