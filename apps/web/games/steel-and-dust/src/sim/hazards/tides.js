import { FX_COLORS } from '../../art/fx-colors.js';
import { addSparks } from '../fx/particles.js';
import { groundAt, isWall } from '../stage/terrain.js';

const TIDE_SPEED = 2.4;
const TIDE_DAMAGE = 12;
// the wave rises out of the stone, rolls on its curl and breaks for this many ticks at the end
export const TIDE_RISE = 8;
export const TIDE_BREAK = 18;
export const TIDE_RANGE = 150;
// the front of her coil as it crashes down (tidalCoil frame 5), ahead of her feet in her own units
// (body-point.js)
export const COIL_FRONT = 8;
// the wave rises with the back of its base (tide frames 0-1) on the front of her coil
const TIDE_BACK = 18;

// a wave of moat water rises at the front of her coil and rolls along the floor at the hero
export function releaseTide(game, boss) {
  const x = boss.x + boss.facing * (COIL_FRONT * boss.scale + TIDE_BACK);
  game.projectiles.push({
    kind: 'tide',
    x,
    y: groundAt(game.terrain, x),
    direction: boss.facing,
    speed: 0,
    side: boss.side,
    time: 0,
    breakAt: TIDE_RANGE - TIDE_BREAK,
    damage: TIDE_DAMAGE,
    hitTargets: new Set(),
  });
  game.io.sfx('tide', false, { x, dir: boss.facing });
}

// where a causeway ends in open water, and where a tread climbs out of it: past either there is no
// paving at `level` for the flood to run along
const DROPS = 8;
const CLIMBS = 4;

export function leavesCauseway(terrain, level, x) {
  const drop = groundAt(terrain, x) - level;

  return drop > DROPS || drop < -CLIMBS;
}

function isStopped(terrain, tide) {
  const ahead = tide.x + tide.direction * 8;

  return isWall(terrain, ahead, tide.y) || (tide.look && leavesCauseway(terrain, tide.y, ahead));
}

// it rides the road up and down its steps, and breaks where a rise too tall stops it; a wave of the
// flood (`look`) keeps to its causeway, and swells before it breaks on a tread it was sent up against
export function rollTide(game, tide) {
  if (tide.time < tide.breakAt && isStopped(game.terrain, tide)) {
    tide.breakAt = tide.look ? Math.max(tide.time, TIDE_RISE) : tide.time;
  }

  const rolling = tide.time >= TIDE_RISE && tide.time < tide.breakAt;
  tide.speed = rolling ? TIDE_SPEED : 0;
  tide.y = groundAt(game.terrain, tide.x);
  if (rolling && tide.time % 5 === 0) {
    const x = tide.x - tide.direction * 10;
    const color = tide.look ? FX_COLORS.siltFoam : FX_COLORS.foam;
    addSparks(game, { x, y: tide.y - 4, count: 1, color, speed: 1 });
  }

  tide.dead = tide.time >= tide.breakAt + TIDE_BREAK;
}

// it only strikes while it rolls, not while it rises or breaks
export const isRolling = (tide) => tide.time >= TIDE_RISE && tide.time < tide.breakAt;
