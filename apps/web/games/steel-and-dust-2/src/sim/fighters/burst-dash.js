import { BREAKSPIN_HEAVY_ART } from '../../art/heavy-fx/breakspin.js';
import { heroById } from '../../data/heroes.js';
import { WEAPONS } from '../../data/weapons/index.js';
import { heroIdOf, isHero } from '../coop/heroes.js';
import { addDust } from '../fx/particles.js';
import { addBurst } from '../summons/bursts.js';
import { bodyPoint } from './body-point.js';
import { floorUnder } from './terrain-motion.js';

const [PUSH, LOW, STRIDE, SKID] = [0, 1, 2, 3];
const PUSH_TICKS = 3;
const LOW_TICKS = 8;
const SKID_AT = 11;
const IMAGE_LIFE = 9;
const IMAGE_EVERY = 4;
const TAIL_AT = { ahead: -14, up: 11 };
const TAIL_SCALE = 0.5;
// the deeper oranges are his jacket's own: a shadow in them runs into him
const [GOLD, AMBER] = BREAKSPIN_HEAVY_ART.shadows;

export const burstsInDash = (game, fighter) =>
  isHero(game, fighter) && Boolean(heroById(heroIdOf(game, fighter)).burstDash);

// he pushes off low, shoots ahead almost flat, and skids to a stop on one hand; in the air, or with
// his way still held so that he runs on, there is nothing to stop for
export function burstFrame({ stateTime, airborne, facing }, direction) {
  if (stateTime < PUSH_TICKS && !airborne) {
    return PUSH;
  }

  if (stateTime >= SKID_AT && !airborne && direction !== facing) {
    return SKID;
  }

  return stateTime < LOW_TICKS ? LOW : STRIDE;
}

function leaveFireImage(fighter) {
  fighter.afterimages.push({
    x: fighter.x,
    y: fighter.y,
    facing: fighter.facing,
    sprite: ['dash', fighter.dashFrame],
    row: WEAPONS[fighter.weapon.id].spriteRow,
    life: IMAGE_LIFE,
    color: fighter.stateTime % (IMAGE_EVERY * 2) ? GOLD : AMBER,
    crisp: true,
  });
}

function lightTail(game, fighter) {
  addBurst(game, {
    sprite: 'breakspinLance',
    ...bodyPoint(fighter, TAIL_AT),
    direction: fighter.facing,
    scale: TAIL_SCALE,
    behind: true,
    follow: { fighter, at: TAIL_AT, loop: [0, 2], whileDashing: SKID_AT },
  });
}

export function burstDash(game, fighter, direction) {
  const before = fighter.dashFrame;
  fighter.dashFrame = burstFrame(fighter, direction);
  if (fighter.dashFrame === SKID) {
    if (before !== SKID) {
      addDust(game, {
        x: fighter.x + fighter.facing * 14,
        y: floorUnder(game.terrain, fighter),
        count: 6,
      });
    }

    return;
  }

  if (fighter.stateTime === (fighter.airborne ? 1 : PUSH_TICKS)) {
    lightTail(game, fighter);
  }

  if (fighter.stateTime % IMAGE_EVERY === 0) {
    leaveFireImage(fighter);
  }
}
