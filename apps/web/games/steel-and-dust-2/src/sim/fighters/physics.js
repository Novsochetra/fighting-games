import { applyFloat } from '../bosses/ap-flight.js';
import { holdUnderSky, weightOn } from '../bosses/gravity-warden/weight.js';
import { letGo } from '../bosses/false-naga-lean.js';
import { takeSeat } from '../bosses/false-naga-seat.js';
import { countStagger } from '../bosses/false-naga-steady.js';
import { shake } from '../fx/camera-fx.js';
import { addDust } from '../fx/particles.js';
import { floorBelow } from '../stage/terrain.js';
import { arenaBounds } from './arena-bounds.js';
import { bumpCeiling } from './ceilings.js';
import { holdRow, isHovering, keepUnder } from './hover.js';
import { land } from './landing.js';
import { blockWall, followFloor, leaveGround } from './terrain-motion.js';

export const GRAVITY = 0.3;
export const TUMBLE_GRAVITY = 0.26;

function wallHit(game, fighter, side) {
  if (fighter.state === 'juggle' && Math.abs(fighter.vx) > 2.4 && !fighter.wallBounced) {
    fighter.wallBounced = true;
    fighter.vx = -fighter.vx * 0.45;
    fighter.vy = Math.min(fighter.vy, -2.2);
    shake(game, 2, 6);
    addDust(game, { x: fighter.x + side * 4, y: fighter.y - 12, count: 6 });
    game.io.sfx('blunt');
  } else if (side * fighter.vx > 0) {
    fighter.vx = 0;
  }
}

function applyGravity(game, fighter, floor) {
  if (isHovering(fighter)) {
    holdRow(fighter);
    return;
  }

  if (!fighter.airborne && fighter.y < floor - 0.5) {
    leaveGround(fighter);
  }

  if (fighter.airborne) {
    const tumbling = fighter.state === 'juggle' || fighter.state === 'ko';
    const pull = (tumbling ? TUMBLE_GRAVITY : GRAVITY) * weightOn(game, fighter);
    fighter.vy = Math.min(7, fighter.vy + pull);
    if (fighter.state === 'juggle') {
      fighter.vx *= 0.985;
    }

    keepUnder(fighter);
    holdUnderSky(game, fighter);
  }
}

const STRIDING = new Set(['walk', 'run', 'dash']);

function keepsMomentum(fighter) {
  const rushing =
    fighter.state === 'attack' && fighter.move && fighter.move.sustain && fighter.hitboxActive;

  return fighter.airborne || STRIDING.has(fighter.state) || rushing;
}

function applyFriction(fighter) {
  if (keepsMomentum(fighter)) {
    return;
  }

  fighter.vx *= 0.8;
  if (Math.abs(fighter.vx) < 0.05) {
    fighter.vx = 0;
  }
}

function touchGround(game, fighter, floor) {
  if (fighter.y < floor) {
    return;
  }

  fighter.y = floor;
  fighter.vy = 0;
  if (fighter.airborne) {
    Object.assign(fighter, { airborne: false, airDashUsed: false, pogoCount: 0 });
    land(game, fighter, floor);
  }
}

function stayInBounds(game, fighter) {
  const bounds = arenaBounds(game, fighter);
  if (fighter.x < bounds.min) {
    wallHit(game, fighter, -1);
    fighter.x = bounds.min;
  } else if (fighter.x > bounds.max) {
    wallHit(game, fighter, 1);
    fighter.x = bounds.max;
  }
}

function hitTerrainWall(game, fighter, from) {
  const side = blockWall(game.terrain, fighter, from);
  if (side) {
    wallHit(game, fighter, side);
  }
}

// one who wades beside the road keeps his height whatever the road does: only the arena holds him
function wade(game, fighter) {
  fighter.x += fighter.vx;
  applyFriction(fighter);
  stayInBounds(game, fighter);
  if (fighter.dripping > 0) {
    fighter.dripping--;
  }

  if (fighter.pool) {
    countStagger(fighter);
    letGo(game, fighter);
    takeSeat(game, fighter);
  }
}

// the ultimate places the hero itself; the floor is measured from where the fighter was, so a
// platform only catches what comes down onto it from above. The screen edge moves the fighter
// before the landing check, or a scrolling camera drags a falling body into a slope.
export function applyPhysics(game, fighter) {
  // the wall holds a soldier who is still in it or steps between it and the road (sim/wall/)
  if (fighter.state === 'ult' || fighter.inStone || fighter.def?.hangs) {
    return;
  }

  if (fighter.def?.wades) {
    wade(game, fighter);
    return;
  }

  if (fighter.def?.floats) {
    applyFloat(game, fighter);
    return;
  }

  const { terrain } = game;
  const from = { x: fighter.x, y: fighter.y };
  applyGravity(game, fighter, floorBelow(terrain, fighter.x, fighter.y));
  fighter.x += fighter.vx;
  fighter.y += fighter.vy;
  bumpCeiling(terrain, fighter, from);
  applyFriction(fighter);
  hitTerrainWall(game, fighter, from);
  stayInBounds(game, fighter);
  touchGround(game, fighter, floorBelow(terrain, fighter.x, from.y));
  followFloor(terrain, fighter);
}
