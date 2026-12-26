import { GEAR_LIES, GEAR_PIECES } from '../../data/gear-pieces.js';
import { TUMBLE_GRAVITY } from '../fighters/physics.js';
import { dropGear } from './loose-gear.js';

const keptBy = ({ effects }, bearer) => effects.filter(({ by }) => by === bearer);

// it flies no longer than he does, or it would drop through him as he lies, and comes down where he
// will take it up again
function throwUp(gear, bearer) {
  const { rise, weight } = GEAR_PIECES[gear.piece];
  const vy = Math.min(-rise, bearer.vy);
  const off = (gear.x - bearer.x) * bearer.facing;
  const airTime = (-2 * Math.min(0, bearer.vy)) / TUMBLE_GRAVITY;
  const flies = Math.min((-2 * vy) / weight, airTime || Infinity);
  Object.assign(gear, { landed: false, vy, vx: 0, from: gear.y, off, flown: 0, flies });
  gear.weight = (-2 * vy) / flies;
}

// one knocked off his feet lets go of what he carries; struck again, his things are struck with him
export function letGo(game, { bearer, direction }) {
  const { drops } = bearer.def ?? {};
  if (!drops) {
    return;
  }

  const kept = keptBy(game, bearer);
  const pieces = kept.length ? kept : dropGear(game, { bearer, direction, pieces: drops });
  for (const gear of pieces) {
    gear.by = bearer;
    throwUp(gear, bearer);
  }
}

// one beaten for good leaves it to lie, whether he had it in his hands or had let go of it before
export function loseGear(game, { bearer, direction }) {
  const { drops } = bearer.def;
  if (!drops) {
    return;
  }

  const kept = keptBy(game, bearer);
  if (!kept.length) {
    dropGear(game, { bearer, direction, pieces: drops });
  }

  for (const gear of kept) {
    const { slide } = GEAR_PIECES[gear.piece];
    Object.assign(gear, { by: null, time: 0, duration: GEAR_LIES, vx: direction * slide });
  }
}
