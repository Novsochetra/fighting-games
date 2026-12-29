import { HANGER } from '../../data/roof-hanger.js';
import { heroNear } from '../coop/heroes.js';
import { endMove } from '../fighters/actions.js';
import { bodyPoint } from '../fighters/body-point.js';
import { GRAVITY } from '../fighters/physics.js';
import { roofTell } from '../fx/roof-tell.js';
import { markDrop } from '../hazards/drop-marks.js';
import { roofedSpot } from '../stage/roofs.js';
import { STEP_UP, floorBelow } from '../stage/terrain.js';
import { addBurst } from '../summons/bursts.js';

// the light on both picks raised over his head
const RAISED = { ahead: 0, up: 40 };

function glint(game, hanger) {
  addBurst(game, { sprite: 'glint', ...bodyPoint(hanger, RAISED), scale: 1 });
}

// up the rope, or held still on it: what gravity takes from him each tick is given back first
function onRope(_game, hanger, move) {
  const short = hanger.y - (hanger.ropeTop + HANGER.hangsBelow);
  const step = move.climbs ? Math.min(HANGER.climb, Math.max(0, short)) : 0;

  Object.assign(hanger, { airborne: true, vx: 0, vy: -step - GRAVITY });
}

function shuffled(offsets) {
  return offsets
    .map((offset) => [Math.random(), offset])
    .sort(([first], [second]) => first - second)
    .map(([, offset]) => offset);
}

function crossOver(game, hanger) {
  const hero = heroNear(game, hanger.x);
  const offsets = shuffled(HANGER.spots).filter(
    (offset) => Math.abs(hero.x + offset - hanger.x) >= HANGER.apart,
  );
  const spot = roofedSpot(game, { around: hero.x, offsets, level: hero.y - STEP_UP });

  if (spot) {
    hanger.x = spot.x;
    hanger.ropeTop = spot.roof;
  }

  hanger.y = hanger.ropeTop + HANGER.hangsBelow;
  hanger.facing = hero.x >= hanger.x ? 1 : -1;
}

function tell(game, hanger) {
  roofTell(game, { x: hanger.x, y: hanger.ropeTop, direction: -hanger.facing });
}

// he lets go: the same mark that brings him in out of a wave lands him striking
function letGo(game, hanger) {
  endMove(game, hanger);
  Object.assign(hanger, { vy: 0, dropping: true, letGoAt: hanger.animTime });
  markDrop(game, { kind: 'hanger', x: hanger.x });

  const mark = game.projectiles[game.projectiles.length - 1];
  Object.assign(mark, { raider: hanger, y: floorBelow(game.terrain, hanger.x, hanger.y) });
  game.io.sfx('perchLeap', false, { x: hanger.x });
}

function somersault(game, hanger) {
  const { vx, vy } = HANGER.flip;

  Object.assign(hanger, { airborne: true, vx: -hanger.facing * vx, vy });
  game.io.sfx('jump', false, { x: hanger.x });
}

export const HANGER_CUES = [
  [(move, time) => time === move.glintAt, glint],
  [(move) => Boolean(move.rope), onRope],
  [(move, time) => time === move.moveAt, crossOver],
  [(move, time) => time === move.tellAt, tell],
  [(move, time) => Boolean(move.letsGo) && time === move.startup + move.active - 1, letGo],
  [(move, time) => time === move.flipAt, somersault],
];
