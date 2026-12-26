import { describe, expect, it } from 'vitest';
import { landings } from '../../../src/sim/hazards/false-naga-spots.js';
import { across, itIsUp } from '../../support/false-naga-game.js';

const spotsOf = ({ at, hero, facing }) => {
  const { game, boss } = itIsUp({ at, hero });
  boss.facing = facing;

  return landings(game, boss, 3).map((x) => x - across(0));
};

describe('where its hot shots come down', () => {
  it('is on the hero and to both sides of him, nearest to it first', () => {
    expect(spotsOf({ at: 'right', hero: 100, facing: -1 })).toEqual([148, 100, 52]);
  });

  it('is never behind it, wherever the hero stands', () => {
    for (const facing of [-1, 1]) {
      for (const hero of [12, 100, 137, 180, 300]) {
        for (const x of spotsOf({ at: 'middle', hero, facing })) {
          expect((x - 137) * facing).toBeGreaterThanOrEqual(19);
        }
      }
    }
  });

  it('is on the bank and on the step before it for a hero who has fled there', () => {
    const spots = spotsOf({ at: 'right', hero: 310, facing: 1 });

    expect(spots).toEqual([262, 310, 358]);
  });

  it('is one spot twice where its stones are too short for three', () => {
    const spots = spotsOf({ at: 'left', hero: 12, facing: -1 });

    expect(spots).toHaveLength(3);
    expect(new Set(spots).size).toBeLessThan(3);
  });
});
