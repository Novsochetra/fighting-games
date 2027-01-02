import { COLORS } from '../../art/colors.js';
import { FX_COLORS } from '../../art/fx-colors.js';
import { bodyPoint } from '../fighters/body-point.js';
import { floorUnder } from '../fighters/terrain-motion.js';
import { shake } from '../fx/camera-fx.js';
import { addRing } from '../fx/effects.js';
import { addDust, addSparks } from '../fx/particles.js';
import { castShadow } from '../hazards/perch-shadow.js';
import { spawnRoarWaves } from '../hazards/roar-waves.js';
import { landHeavily } from './beast-cues.js';
import { perchSpot, sittingFace } from './pair-ground.js';
import { orderOf } from './pair-orders.js';
import { pairOf } from './pair-state.js';

// its eyes, in its own units (body-point.js)
const EYES = { ahead: 15, up: 29 };
const LASTING_HARM = new Set(['burn', 'poison']);

const during = (span, time) => Boolean(span) && time >= span[0] && time < span[1];

const spotFor = (game, lion, goal) =>
  goal === 'perch' ? perchSpot(game, lion) : (lion.ai.spot ?? { x: lion.x, y: lion.y });

function takeOff(game, lion, move) {
  const to = spotFor(game, lion, move.flight.goal);
  lion.ai.flight = { from: { x: lion.x, y: lion.y }, to };
  lion.ai.held = to;
  lion.facing = to.x >= lion.x ? 1 : -1;
  addDust(game, { x: lion.x, y: floorUnder(game.terrain, lion), count: 8 });
  game.io.sfx('jump', false, { x: lion.x });
}

// it is carried, not thrown, so it comes down right on its spot
function fly(_game, lion, move, time) {
  const { from, to } = lion.ai.flight;
  const { span, arc } = move.flight;
  const share = (time + 1 - span[0]) / (span[1] - span[0]);
  const lift = 4 * arc * share * (1 - share);

  Object.assign(lion, {
    x: from.x + (to.x - from.x) * share,
    y: from.y + (to.y - from.y) * share - lift - 0.1,
    vx: 0,
    vy: 0,
    airborne: true,
  });
}

function landOn(game, lion) {
  addDust(game, { x: lion.x, y: lion.ai.held.y, count: 8 });
  shake(game, 2, 8);
  game.io.sfx('heavy', false, { x: lion.x, vol: 0.7 });
}

function settle(_game, lion) {
  lion.ai.held = { x: lion.x, y: lion.y };
}

// on its ledge or its plinth it stays where it is, whatever its weight says; the director may keep
// it waiting there (`waits`)
function holdStill(_game, lion, move, time) {
  Object.assign(lion, { ...lion.ai.held, vx: 0, vy: 0, airborne: true });
  if (lion.ai.waits && time === move.waitsAt) {
    lion.moveTime = time - 1;
  }
}

function faceOut(_game, lion) {
  if (lion.ai.ground) {
    lion.facing = sittingFace(lion.ai.ground, lion.x);
  }
}

function turnToStone(game, lion) {
  for (const summon of game.summons) {
    if (summon.target === lion && LASTING_HARM.has(summon.kind)) {
      Object.assign(summon, { done: true, ticks: 0, duration: 0 });
    }
  }

  addRing(game, { ...bodyPoint(lion, { up: 18 }), color: FX_COLORS.amberGold });
  addDust(game, { x: lion.x, y: lion.y, count: 6, color: FX_COLORS.sandstone });
  game.io.sfx('stoneGaze', false, { x: lion.x });
}

function stir(game, lion) {
  addRing(game, { ...bodyPoint(lion, { up: 18 }), color: FX_COLORS.amberGold, big: true });
  addSparks(game, { ...bodyPoint(lion, EYES), count: 8, color: FX_COLORS.amberGold, speed: 2 });
  addDust(game, { x: lion.x, y: lion.y, count: 12, color: FX_COLORS.sandstone });
  shake(game, 2, 14);
  game.io.sfx('reform', false, { x: lion.x });
}

function roarOut(game, lion) {
  spawnRoarWaves(game, lion);
  shake(game, 4, 18);
}

// both cross on the same tick, so the leader alone sets off the sparks where they meet
function passEachOther(game, lion) {
  if (lion.lead) {
    return;
  }

  const y = lion.y - 20;
  addRing(game, { x: lion.x, y, color: COLORS.cream, big: true });
  addSparks(game, { x: lion.x, y, count: 14, color: FX_COLORS.amberGold, speed: 3.4 });
  game.io.sfx('armor', false, { x: lion.x });
}

function openTrial(_game, lion) {
  const pair = pairOf(lion);
  if (pair) {
    pair.order = orderOf('trial');
  }
}

// the Lion Pair's beats, read with the other bosses' in move-cues.js
export const SINGHA_CUES = [
  [(move, time) => Boolean(move.pairTrial) && time === 0, openTrial],
  [(move, time) => move.perched?.[0] === 0 && time === 0, settle],
  [(move, time) => Boolean(move.asStone) && time === 0, faceOut],
  [(move, time) => time === move.sitsAt, turnToStone],
  [(move, time) => time === move.stirsAt, stir],
  [(move, time) => time === move.flight?.span[0], takeOff],
  [(move, time) => during(move.flight?.span, time), fly],
  [(move, time) => time === move.flight?.span[1] && !move.landsAt, landOn],
  [(move, time) => time === move.landsAt, landHeavily],
  [(move, time) => during(move.perched, time), holdStill],
  [(move, time) => Boolean(move.waitsAt) && time === move.perched[0], castShadow],
  [(move, time) => time === move.crosses, passEachOther],
  [(move, time) => Boolean(move.roarWaves?.includes(time)), roarOut],
];
