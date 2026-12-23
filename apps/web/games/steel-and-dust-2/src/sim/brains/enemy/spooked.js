import { lastOf } from '../../../lib/lists.js';
import { COLORS } from '../../../art/colors.js';
import { HER_LIGHT } from '../../../art/lure-colors.js';
import { SPOOKED } from '../../../data/lure.js';
import { directionOf } from '../../../lib/math.js';
import { screenEdges } from '../../fighters/arena-bounds.js';
import { releaseToken } from '../../fighters/tokens.js';
import { addFloatText } from '../../fx/effects.js';
import { dropLoot } from '../../items/loot-drops.js';
import { luresAbroad } from '../../stage/lure.js';
import { isOrdinary, isThereToFrighten, seesHer } from '../../stage/lure-fright.js';
import { planClimb } from './climb.js';
import { hop } from './hop.js';
import { tryLeap } from './leap.js';
import { walk } from './movement.js';

const EDGE = 9;
const OVER_HEAD = 38;
const FAR = 400;
// ticks before he would think of a blow again, and once he has come to himself
const NO_FIGHT = 600;
const COMPOSED = 40;

const seenBy = (game, raider) => luresAbroad(game).find((lure) => seesHer(raider, lure));

function mayRun({ fled }, wave) {
  if (fled.wave !== wave) {
    Object.assign(fled, { wave, count: 0 });
  }

  return fled.count < SPOOKED.most;
}

function losesNerve(game, lure) {
  const isOneOfFew = mayRun(lure, game.stage.waveIndex);

  return isThereToFrighten(lure) || (isOneOfFew && Math.random() < SPOOKED.chance);
}

function cryOut(game, raider) {
  game.floaters.push({
    x: raider.x,
    y: raider.y - OVER_HEAD * raider.scale,
    text: '!',
    color: lastOf(HER_LIGHT),
    size: 2,
    time: 0,
  });
}

// each raider weighs it once, the first time he sees her: he lets go of all he carries and runs
function takesFright(game, raider) {
  const lure = !raider.sawHer && isOrdinary(raider.def) && seenBy(game, raider);
  if (!lure) {
    return false;
  }

  raider.sawHer = true;
  if (!losesNerve(game, lure)) {
    return false;
  }

  lure.fled.count++;
  Object.assign(lure, { ran: lure.ran + 1, ranFor: 0 });
  releaseToken(game, raider);
  dropLoot(game, raider);
  cryOut(game, raider);
  const spooked = { x: raider.x, stuck: 0, start: SPOOKED.start, from: lure.x };
  Object.assign(raider, { emptied: true, spooked });
  raider.ai.cooldown = NO_FIGHT;

  return true;
}

// gone at the screen's edge he counts as beaten, for half of what a blow would have paid
function getAway(game, raider) {
  raider.removed = true;
  game.score += SPOOKED.score;
  addFloatText(game, {
    x: raider.x + 14,
    y: raider.y - 40,
    text: `+${SPOOKED.score}`,
    color: COLORS.gold,
  });
}

// where nothing gives way before him he comes to himself and fights on
function isStuck({ spooked, x }) {
  spooked.stuck = Math.abs(x - spooked.x) < 0.2 ? spooked.stuck + 1 : 0;
  spooked.x = x;

  return spooked.stuck >= SPOOKED.stuck;
}

// he starts back with his face to her before he turns and runs
function recoil(raider) {
  const { spooked, def } = raider;
  raider.facing = directionOf(raider.x, spooked.from);
  walk(raider, -1, (SPOOKED.recoil * spooked.start) / SPOOKED.start / def.speed);
  spooked.start--;
}

// back the way the heroes came, over whatever lies there, and past them if he must
function runBack(game, raider) {
  if (raider.x <= screenEdges(game).left + EDGE) {
    getAway(game, raider);
    return;
  }

  raider.facing = -1;
  walk(raider, 1, SPOOKED.speed / raider.def.speed);
  const over = planClimb(game.terrain, raider, raider);
  if (over?.action === 'hop') {
    hop(game, raider, over);
  } else {
    tryLeap(game, raider, raider.x - FAR);
  }
}

// a raider who has seen her light and lost his nerve; true while he runs
export function fleesHerLight(game, raider) {
  if (!raider.spooked && !takesFright(game, raider)) {
    return false;
  }

  if (raider.spooked.start > 0) {
    recoil(raider);
    return true;
  }

  if (isStuck(raider)) {
    raider.spooked = null;
    raider.ai.cooldown = COMPOSED;
    return false;
  }

  runBack(game, raider);

  return true;
}
