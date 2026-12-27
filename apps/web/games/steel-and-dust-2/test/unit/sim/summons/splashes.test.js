import { describe, expect, it } from 'vitest';
import { FX_SPRITES } from '../../../../src/data/fx-sprites.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { addPoolSplash } from '../../../../src/sim/summons/splashes.js';

const ROAD = MISSIONS.findIndex(({ theme }) => theme === 'preahKhan');
const zoneOf = (scene) => MISSIONS[ROAD].zones.findIndex((zone) => zone.scene === scene);

function splashIn(zoneIndex) {
  const game = { missionIndex: ROAD, stage: { zoneIndex }, summons: [] };
  addPoolSplash(game, 'pkSplash', 100);

  return game.summons[0];
}

describe('water thrown up in a pool', () => {
  // Bug: the hoist's stone threw up the moat's green water out of the galleries' brown pool.
  it('is brown in the galleries, frame for frame the same splash', () => {
    const { sprite, look } = splashIn(zoneOf('gallery'));

    expect([sprite, look]).toEqual(['pkSplash', 'pkSplashBrown']);
    expect(FX_SPRITES[look]).toEqual(FX_SPRITES[sprite]);
  });

  it('is the green one, as it was, in every other zone', () => {
    expect(splashIn(zoneOf('moat'))).not.toHaveProperty('look');
  });
});
