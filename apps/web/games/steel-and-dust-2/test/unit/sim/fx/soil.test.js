import { describe, expect, it } from 'vitest';
import { FX_COLORS } from '../../../../src/art/fx-colors.js';
import { PAINTED_THEMES } from '../../../../src/art/painted-themes/index.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { puffWhereHeLands, soilOf } from '../../../../src/sim/fx/soil.js';
import { createLootGame } from '../../../support/loot-game.js';

const OWN = MISSIONS.findIndex(({ footDust }) => footDust);
const zoneOf = (label) => MISSIONS[OWN].zones.findIndex((zone) => zone.label === label);
const WADED = zoneOf('The Fallen Galleries');

function landed(missionIndex, zoneIndex, { into = 100, y = 192 } = {}) {
  const { game } = createLootGame();
  Object.assign(game, { missionIndex, summons: [], particles: [] });
  game.stage.zoneIndex = zoneIndex;
  puffWhereHeLands(game, { x: MISSIONS[missionIndex].zones[zoneIndex].left + into, y });

  return { soil: soilOf(game), strips: game.summons.map(({ sprite }) => sprite), game };
}

describe('what comes up where a raider lands from his leap', () => {
  it('is the dust of that zone of the road, in its own strip', () => {
    const [sand, stone] = [0, WADED].map((zoneIndex) => landed(OWN, zoneIndex));

    expect(sand).toMatchObject({ soil: FX_COLORS.baraySand, strips: ['pkLeapPuff'] });
    expect(stone).toMatchObject({ soil: FX_COLORS.galleryDust, strips: ['pkLeapPuffStone'] });
  });

  // Bug: the galleries' raiders leapt into the pool and raised warm sand on the water.
  it('is water where he lands in it', () => {
    const { strips, game } = landed(OWN, WADED, { y: 200 });

    expect(strips).toEqual([MISSIONS[OWN].poolSplash.stone]);
    expect(game.particles).toEqual([]);
  });

  it('is the soil of its theme on every other road, as it was', () => {
    const { soil, strips, game } = landed(0, 0);

    expect(soil).toBe(PAINTED_THEMES[MISSIONS[0].theme].ground.sand);
    expect(strips).toEqual([]);
    expect(game.particles).toHaveLength(6);
  });
});
