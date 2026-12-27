import { floorBelow } from '../../src/sim/stage/terrain.js';
import { createZoneWalker } from './zone-walk.js';

const LOOK_AHEAD = 14;
const STEP_UP = 8;
const JUMP_UP = 32;

// he jumps where the floor ahead rises or falls by more than a step
function hold(game, direction, low) {
  const hero = game.player;
  const spot = hero.x + direction * LOOK_AHEAD;
  const ahead = floorBelow(game.terrain, spot, hero.y - (low ? 0 : JUMP_UP));
  const jump = !hero.airborne && Math.abs(hero.y - ahead) > STEP_UP;

  Object.assign(game.input.held, { right: direction > 0, left: direction < 0, jump });
  game.input.pressed.jump = jump;
}

export const {
  mission: SAMBOR,
  zoneOf,
  clearedZone,
  walk,
  walkZone,
} = createZoneWalker('samborPreiKuk', { hold, limit: 6000 });
