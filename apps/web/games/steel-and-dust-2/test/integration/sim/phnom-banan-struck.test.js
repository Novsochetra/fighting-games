import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { breakableBox } from '../../../src/sim/hazards/breakables.js';
import { fenceBox } from '../../../src/sim/hazards/fences.js';
import { kegBox } from '../../../src/sim/hazards/kegs.js';
import { strikeRoad } from '../../../src/sim/hazards/road-props.js';
import { timberPropBox } from '../../../src/sim/hazards/timber-props.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { createLootGame, soundKeys } from '../../support/loot-game.js';

const missionIndex = MISSIONS.findIndex((mission) => mission.theme === 'phnomBanan');

// every prop of the road a blow can reach: how many it lays, its box, and what it is to say
const PROPS = [
  ['jars, sacks, crates and baskets', 'breakables', breakableBox, ['blunt', 'break']],
  ['the barricade', 'fences', fenceBox, ['blunt']],
  ['the kegs', 'kegs', kegBox, ['sizzle']],
  ['the hung tub', 'timberProps', timberPropBox, ['tubCut']],
];

function road() {
  const { game, sounds } = createLootGame();
  selectMission(game, missionIndex);
  startPlay(game);
  sounds.length = 0;

  return { game, sounds };
}

describe('Phnom Banan, what a blow strikes', () => {
  it.each(PROPS)('sounds %s', (_, list, boxOf, keys) => {
    const { game, sounds } = road();
    const things = game[list];

    expect(things.length).toBeGreaterThan(0);
    for (const thing of things) {
      sounds.length = 0;

      strikeRoad(game, boxOf(thing), 1, new Set());

      expect(soundKeys(sounds).some((key) => keys.includes(key))).toBe(true);
    }
  });
});
