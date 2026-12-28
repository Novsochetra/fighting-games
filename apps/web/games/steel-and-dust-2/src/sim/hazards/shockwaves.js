import { randomBetween } from '../../lib/math.js';
import { applyHit } from '../combat/apply-hit.js';
import { hurtBox, overlaps } from '../combat/boxes.js';
import { floorUnder, isFlat } from '../fighters/terrain-motion.js';
import { shake } from '../fx/camera-fx.js';
import { addDust, dustColor } from '../fx/particles.js';
import { addSeaSpray, addSplinters } from '../fx/sea-spray.js';
import { breakCratesIn } from '../items/crates.js';
import { strikeRoad } from './road-props.js';
import { floorBelow, isWall } from '../stage/terrain.js';
import { hazardAttacker } from './hazard-attacker.js';
import { leavesCauseway } from './tides.js';

const RUNS_FOR = 24;
const SHOCK_HIT = { knockback: [2.5, -3.5], knockdown: true, hitstop: 5, hitstun: 20 };

// `ticks` is how long it runs, a whole wave's length if left out
export function spawnShockwave(game, fighter, ticks) {
  for (const direction of [-1, 1]) {
    // a long body sends its waves out from its ends, not up through its own belly
    const x = fighter.x + direction * (fighter.def?.halfWidth ?? 12) * fighter.scale;
    game.shockwaves.push({
      x,
      y: floorBelow(game.terrain, x, fighter.y),
      direction,
      side: fighter.side,
      time: 0,
      hitTargets: new Set(),
      damage: fighter.side === 'player' ? 8 : 12,
      ...(fighter.def?.fxStyle && { style: fighter.def.fxStyle }),
      ...(ticks && { ticks }),
      ...(fighter.move?.shockSprite && { sprite: fighter.move.shockSprite }),
    });
  }

  shake(game, 3, 10);
  throwUp(game, fighter);
  game.io.sfx('boom');
}

function throwUp(game, fighter) {
  const at = { x: fighter.x, y: floorUnder(game.terrain, fighter) };
  if (fighter.def?.fxStyle === 'sea') {
    addSeaSpray(game, { ...at, count: 14 });
    addSplinters(game, { ...at, count: 6 });

    return;
  }

  // a blow of sand brings all its dust in its own pictures
  if (fighter.def?.fxStyle !== 'sand') {
    addDust(game, { ...at, count: 10 });
  }
}

function trailDust(game, wave) {
  if (wave.style === 'sand') {
    return;
  }

  if (wave.style) {
    const { x, y, direction, style } = wave;
    addSeaSpray(game, { x, y, count: 1, direction, style });

    return;
  }

  game.particles.push({
    kind: 'dust',
    x: wave.x,
    y: wave.y - 2,
    vx: -wave.direction * 0.3,
    vy: -randomBetween(0.3, 0.9),
    life: 18,
    maxLife: 18,
    size: 2,
    color: dustColor(game),
  });
}

function strike(game, wave, area) {
  const attacker = hazardAttacker(wave, wave.side === 'player' ? 'axe' : 'hammer');
  const move = { damage: wave.damage, ...SHOCK_HIT };
  for (const target of game.fighters) {
    if (target.side === wave.side || target.airborne || wave.hitTargets.has(target)) {
      continue;
    }

    const body = hurtBox(target, area);
    if (
      body &&
      overlaps(area, body) &&
      applyHit(game, { attacker, target, move, x: wave.x, y: wave.y - 8 })
    ) {
      wave.hitTargets.add(target);
    }
  }
}

// a ring of the flood has a `level`, the paving it was thrown on, and no water past that
const runsDry = (terrain, { level, x }) => level !== undefined && leavesCauseway(terrain, level, x);

// a shockwave runs along the floor it started on, up and down slopes and small steps, and
// breaks on the face of anything taller
export function rideFloor(terrain, wave) {
  if (isFlat(terrain)) {
    return;
  }

  if (isWall(terrain, wave.x, wave.y) || runsDry(terrain, wave)) {
    wave.broken = true;
    return;
  }

  wave.y = floorBelow(terrain, wave.x, wave.y);
}

function sweep(game, wave) {
  if (wave.time % 2 === 0) {
    trailDust(game, wave);
  }

  const area = { x: wave.x - 6, y: wave.y - 12, width: 12, height: 12 };
  strike(game, wave, area);
  if (wave.side === 'player') {
    breakCratesIn(game, area);
    strikeRoad(game, area, wave.direction);
  }
}

export function updateShockwaves(game) {
  for (const wave of game.shockwaves) {
    wave.x += wave.direction * 3.6;
    wave.time++;
    rideFloor(game.terrain, wave);
    if (!wave.broken) {
      sweep(game, wave);
    }
  }

  game.shockwaves = game.shockwaves.filter(
    (wave) => wave.time < (wave.ticks ?? RUNS_FOR) && !wave.broken,
  );
}
