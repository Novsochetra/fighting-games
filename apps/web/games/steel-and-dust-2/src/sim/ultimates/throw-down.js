import { footingAt } from '../stage/terrain.js';
import { ultTargets } from './common.js';

const THROWN = new Set(['juggle', 'down', 'ko']);

function layFlat(game, target) {
  if (!THROWN.has(target.state)) {
    return;
  }

  const lying = target.state === 'ko' ? { koBounced: true } : { state: 'down', stateTime: 0 };
  const y = footingAt(game.terrain, target.x);
  Object.assign(target, { ...lying, y, airborne: false, vx: 0, vy: 0 });
}

export function slamDown(game) {
  ultTargets(game).forEach((target) => layFlat(game, target));
}

// listed before the blow, as ultTargets leaves out whoever it knocks out
export function throwDown(game, strike) {
  const targets = ultTargets(game);
  strike();
  targets.forEach((target) => layFlat(game, target));
}
