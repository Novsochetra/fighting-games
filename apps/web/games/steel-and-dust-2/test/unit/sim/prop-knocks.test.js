import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { createTimberProps, knockProp } from '../../../src/sim/hazards/timber-props.js';
import { createLootGame, soundKeys } from '../../support/loot-game.js';

function struck(theme) {
  const { game, sounds } = createLootGame();
  game.missionIndex = MISSIONS.findIndex((mission) => mission.theme === theme);
  const [prop] = createTimberProps([{ x: 400, floor: 184 }]);

  knockProp(game, prop);

  return soundKeys(sounds);
}

describe('a timber prop struck', () => {
  it('parts the rope of Phnom Banan’s hung tub', () => {
    expect(struck('phnomBanan')).toEqual(['tubCut']);
  });

  it('goes over as a post does on any other road', () => {
    expect(struck('taProhm')).toEqual(['timber']);
  });
});
