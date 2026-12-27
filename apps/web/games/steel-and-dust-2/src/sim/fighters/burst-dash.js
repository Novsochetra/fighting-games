import { heroById } from '../../data/heroes.js';
import { heroIdOf, isHero } from '../coop/heroes.js';
import { addDust } from '../fx/particles.js';
import { floorUnder } from './terrain-motion.js';

const [PUSH, LOW, STRIDE, SKID] = [0, 1, 2, 3];
const PUSH_TICKS = 3;
const LOW_TICKS = 8;
const SKID_AT = 11;

export const burstsInDash = (game, fighter) =>
  isHero(game, fighter) && Boolean(heroById(heroIdOf(game, fighter)).burstDash);

export const isSkidding = ({ state, dashFrame }) => state === 'dash' && dashFrame === SKID;

// he pushes off low, shoots ahead almost flat, and skids to a stop; in the air, or with his way
// still held so that he runs on, there is nothing to stop for
export function burstFrame({ stateTime, airborne, facing }, direction) {
  if (stateTime < PUSH_TICKS && !airborne) {
    return PUSH;
  }

  if (stateTime >= SKID_AT && !airborne && direction !== facing) {
    return SKID;
  }

  return stateTime < LOW_TICKS ? LOW : STRIDE;
}

export function burstDash(game, fighter, direction) {
  const before = fighter.dashFrame;
  fighter.dashFrame = burstFrame(fighter, direction);

  if (fighter.dashFrame === SKID && before !== SKID) {
    addDust(game, {
      x: fighter.x + fighter.facing * 14,
      y: floorUnder(game.terrain, fighter),
      count: 6,
    });
  }
}
