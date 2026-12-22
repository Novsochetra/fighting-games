import { layoutMission } from '../../src/data/missions/layout.js';
import { MISSIONS } from '../../src/data/missions/index.js';
import { TOPPLE } from '../../src/data/topples.js';
import { knockShore, standingShores } from '../../src/sim/hazards/topples.js';
import { playFromStart } from '../../src/sim/stage/flow.js';
import { createCoopGame } from './coop-game.js';
import { step } from './route-walker.js';
import { createTestGame } from './test-game.js';

// a throwaway road with one bridge to fell: a rim at +48, a bed 64 px under it with steps out on its
// far side, and a leaning tower on two shores down in the bed
const RIM = 48;
const BED = -16;
export const TOWER = {
  at: 416,
  top: RIM,
  length: 128,
  look: 'tower',
  deck: 'spTowerBridge',
  shores: [{ at: 456 }, { at: 504 }],
};
const GROUND = [
  [-300, 0],
  [100, 0],
  [100, 16],
  [140, 16],
  [140, 32],
  [180, 32],
  [180, RIM],
  [416, RIM],
  [416, BED],
  [496, BED],
  [496, 0],
  [512, 0],
  [512, 16],
  [528, 16],
  [528, 32],
  [544, 32],
  [544, RIM],
  [768, RIM],
];

export function toppleSpec({ topples = [TOWER], ground = GROUND, ...zone } = {}) {
  return {
    name: 'A bridge to fell',
    theme: 'pineRidge',
    boss: 'khan',
    crates: ['ration'],
    endWall: 'pineRidgeDoor',
    zones: [
      { screens: 2, ground, topples, waves: [[]], ...zone },
      { boss: 'khan', ground: [[0, 0]] },
    ],
  };
}

// the road stands in for the first mission until `restore` puts that back
export function toppleGame({ coop = false, ...zone } = {}) {
  const first = MISSIONS[0];
  MISSIONS[0] = layoutMission(toppleSpec(zone), 0);

  const sounds = [];
  const io = { sfx: (key) => sounds.push(key) };
  const game = coop ? createCoopGame({ io }) : createTestGame({ io });
  playFromStart(game);
  game.gateRun = null;
  game.stage.roadFrom = 0;

  const { left } = MISSIONS[0].zones[0];

  return {
    game,
    sounds,
    topple: game.topples[0],
    at: (offset) => left + offset,

    restore: () => {
      MISSIONS[0] = first;
    },
  };
}

export const FALL_TICKS = TOPPLE.give + TOPPLE.fall;

export function fellTopple(game, topple) {
  standingShores(topple).forEach((shore) => knockShore(game, topple, shore));
  for (let i = 0; i < 400 && topple.state !== 'down'; i++) {
    step(game);
  }

  return topple;
}
