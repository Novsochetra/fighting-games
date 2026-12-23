import { FX_COLORS } from '../../art/fx-colors.js';
import { FALLING_PLANKS } from '../../data/lake-hazards.js';
import { shake } from '../fx/camera-fx.js';
import { addDust } from '../fx/particles.js';
import { pulledDown, splashDown } from './bridge-planks.js';
import { landBoards, spillRaiders } from './dropped-spans.js';
import { propArt } from './prop-art.js';

// the planks are a deck flush with the road over a gap, never one a hero drops through; raised over a
// road (`roof`), raiders leap up onto them and come down
export function createFallingPlanks(planks = []) {
  return planks.map(({ x, y, place, width = FALLING_PLANKS.width, roof }) => ({
    x,
    y,
    ...(place !== undefined && { place }),
    state: 'whole',
    time: 0,
    platform: {
      x: x - width / 2,
      y,
      width,
      kind: 'fallingPlanks',
      afloat: true,
      ...(roof && { roof }),
    },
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
    Math.abs(fighter.x - plank.x) <= plank.platform.width / 2
  );
}

export function startShaking(game, plank) {
  Object.assign(plank, { state: 'shaking', time: 0 });
  game.io.sfx('creak', false, { x: plank.x });
}

function giveWay(game, plank) {
  const { platforms } = game.terrain;
  spillRaiders(game, plank);
  platforms.splice(platforms.indexOf(plank.platform), 1);
  Object.assign(plank, { state: 'falling', time: 0, fellAt: game.tickCount });

  const half = plank.platform.width / 2;
  for (let x = plank.x - half; x <= plank.x + half; x += 16) {
    addDust(game, { x, y: plank.y, count: 3, color: FX_COLORS.rootDust });
  }

  shake(game, 3, 10);
  game.io.sfx('crumble', false, { x: plank.x });
}

const hasCrashed = (game, plank, row) =>
  landBoards(game, plank, row) || plank.time >= FALLING_PLANKS.gone;

function advance(game, plank) {
  const before = plank.y + plankDrop(plank);
  plank.time++;
  const now = plank.y + plankDrop(plank);
  if (plank.place !== undefined) {
    splashDown(game, plank, { before, now });
  }

  if (plank.state === 'shaking' && plank.time >= FALLING_PLANKS.shake) {
    giveWay(game, plank);
  } else if (plank.state === 'falling' && hasCrashed(game, plank, now)) {
    plank.state = 'gone';
  }
}

const givesWay = (game, plank) =>
  game.fighters.some((fighter) => standsOn(plank, fighter)) ||
  pulledDown(game.fallingPlanks, plank, game.tickCount - (propArt(game, 'planks').after ?? 0));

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
