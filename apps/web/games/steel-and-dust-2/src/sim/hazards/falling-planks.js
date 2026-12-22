import { FX_COLORS } from '../../art/fx-colors.js';
import { FALLING_PLANKS } from '../../data/lake-hazards.js';
import { shake } from '../fx/camera-fx.js';
import { addDust } from '../fx/particles.js';
import { pulledDown, splashDown } from './bridge-planks.js';

const HALF = FALLING_PLANKS.width / 2;

// the planks are a deck flush with the road over a gap, never one to drop through
export function createFallingPlanks(planks = []) {
  return planks.map(({ x, y, place }) => ({
    x,
    y,
    ...(place !== undefined && { place }),
    state: 'whole',
    time: 0,
    platform: { x: x - HALF, y, width: FALLING_PLANKS.width, kind: 'fallingPlanks', afloat: true },
  }));
}

export const plankPlatforms = (planks) => planks.map((plank) => plank.platform);

// only the hero sets them off: a raider walking over them first would drop them before the hero
// ever saw them shake
function standsOn(plank, fighter) {
  return (
    fighter.side === 'player' &&
    !fighter.airborne &&
    !fighter.removed &&
    fighter.state !== 'ult' &&
    fighter.y === plank.y &&
    Math.abs(fighter.x - plank.x) <= HALF
  );
}

function startShaking(game, plank) {
  Object.assign(plank, { state: 'shaking', time: 0 });
  game.io.sfx('creak', false, { x: plank.x });
}

function giveWay(game, plank) {
  const { platforms } = game.terrain;
  platforms.splice(platforms.indexOf(plank.platform), 1);
  Object.assign(plank, { state: 'falling', time: 0 });

  for (let x = plank.x - HALF; x <= plank.x + HALF; x += 16) {
    addDust(game, { x, y: plank.y, count: 3, color: FX_COLORS.rootDust });
  }

  shake(game, 3, 10);
  game.io.sfx('crumble', false, { x: plank.x });
}

function advance(game, plank) {
  const before = plank.y + plankDrop(plank);
  plank.time++;
  if (plank.place !== undefined) {
    splashDown(game, plank, { before, now: plank.y + plankDrop(plank) });
  }

  if (plank.state === 'shaking' && plank.time >= FALLING_PLANKS.shake) {
    giveWay(game, plank);
  } else if (plank.state === 'falling' && plank.time >= FALLING_PLANKS.gone) {
    plank.state = 'gone';
  }
}

const givesWay = (game, plank) =>
  game.fighters.some((fighter) => standsOn(plank, fighter)) ||
  pulledDown(game.fallingPlanks, plank);

export function updateFallingPlanks(game) {
  for (const plank of game.fallingPlanks) {
    if (plank.state === 'whole' && givesWay(game, plank)) {
      startShaking(game, plank);
    } else if (plank.state !== 'whole' && plank.state !== 'gone') {
      advance(game, plank);
    }
  }
}

export function plankDrop(plank) {
  return plank.state === 'falling' ? FALLING_PLANKS.fall * plank.time * plank.time : 0;
}
