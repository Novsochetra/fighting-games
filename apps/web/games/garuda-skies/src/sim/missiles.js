import { MISSILE } from '../data/rules.js';
import { axesFrom, place } from '../lib/axes.js';
import { TAU, clamp } from '../lib/scalar.js';
import { add, blendVectors, dot, lengthOf, normalize, scale } from '../lib/vectors.js';
import { offsetBetween } from '../lib/wrapped.js';
import { bodyAxes, drawnSpot, spotOf } from './jet.js';
import { AIRCRAFT_MODELS } from '../models/aircraft/index.js';

const FREE_FALL = 0.2;

export const railPlaces = (seat) =>
  (AIRCRAFT_MODELS[seat.aircraft.id] ?? AIRCRAFT_MODELS.hanuman).rails;

// With nobody locked, a missile goes for the ground the nose looks at, or the ground far ahead.
export function groundAhead(jet, terrain) {
  const [, , forward] = axesFrom(jet.heading, jet.pitch, 0);

  for (let distance = 200; distance < 4200; distance += 30) {
    const spot = add(spotOf(jet), scale(forward, distance));
    const ground = terrain.height(spot[0], spot[2]);
    if (spot[1] <= ground) {
      return [spot[0], ground, spot[2]];
    }
  }

  if (jet.pitch > 0.3) {
    return add(spotOf(jet), scale(forward, 2600));
  }

  const reach = clamp((jet.y - jet.ground) * 4.6, 1300, 3800);
  const x = jet.x + Math.sin(jet.heading) * reach;
  const deep = jet.z + Math.cos(jet.heading) * reach;

  return [x, terrain.height(x, deep), deep];
}

export function createMissile(seat, { id, rail, target, mark }) {
  const { jet } = seat;
  const axes = axesFrom(jet.heading, jet.pitch, 0);

  return {
    id,
    from: seat.id,
    look: seat.look,
    target,
    mark,
    spot: add(drawnSpot(jet), place(bodyAxes(jet), railPlaces(seat)[rail])),
    dir: axes[2],
    speed: jet.speed,
    age: 0,
    sway: (id % 16) * (TAU / 16),
  };
}

function wantedDirection(missile, prey) {
  const aim = prey ? spotOf(prey.jet) : missile.mark;
  const offset = offsetBetween(missile.spot, aim);
  const distance = lengthOf(offset);
  if (!prey) {
    return { offset, distance };
  }

  const lead = Math.min(1.2, distance / Math.max(missile.speed, 1)) * prey.jet.speed;
  const ahead = scale(axesFrom(prey.jet.heading, prey.jet.pitch, 0)[2], lead * 0.8);

  return { offset: add(offset, ahead), distance };
}

// Turns no faster than its fins allow: a hard turn at the right moment really does shake it off.
function turnToward(missile, offset, seconds) {
  const wanted = normalize(offset);
  const gap = Math.acos(clamp(dot(wanted, missile.dir), -1, 1));
  const most = (MISSILE.turn + missile.age * 0.35) * seconds;
  const share = gap < 1e-4 ? 1 : Math.min(1, most / gap);
  const curl = Math.sin(missile.age * 9 + missile.sway) * 0.012;

  missile.dir = normalize(add(blendVectors(missile.dir, wanted, share), [curl, -curl, curl]));
}

export function guideMissile(missile, prey, seconds) {
  missile.age += seconds;
  missile.gap = Infinity;

  if (missile.age < FREE_FALL) {
    const drop = add(scale(missile.dir, missile.speed * seconds), [0, -7 * seconds, 0]);
    missile.spot = add(missile.spot, drop);
    return;
  }

  if (prey || missile.mark) {
    const { offset, distance } = wantedDirection(missile, prey);
    missile.gap = distance;
    turnToward(missile, offset, seconds);
  }

  missile.speed = Math.min(MISSILE.topSpeed, missile.speed + MISSILE.push * seconds);
  missile.spot = add(missile.spot, scale(missile.dir, missile.speed * seconds));
}

export function loseTarget(missile) {
  missile.target = null;
  missile.mark = null;
}

export function fateOf(missile, terrain, seconds) {
  const [x, y, deep] = missile.spot;
  const ground = terrain.height(x, deep);
  if (y <= ground) {
    return 'ground';
  }

  if (missile.gap < missile.speed * seconds * 0.6 + MISSILE.blast) {
    return missile.target === null ? 'ground' : 'target';
  }

  return missile.age > MISSILE.life ? 'spent' : null;
}
