import { clamp } from '../../lib/math.js';
import { isBossUltimate } from '../fighters/boss-ultimate.js';

const FADE = 20;
const hushed = new WeakMap();

// a pair's trial goes on after the move that calls it, for as long as its rounds last
const isOnTrial = ({ fighters, boss }) =>
  fighters.some(isBossUltimate) || boss?.ai?.pair?.order?.kind === 'trial';

export function hushShare(game) {
  const { tickCount } = game;
  const goal = isOnTrial(game) ? 1 : 0;
  const last = hushed.get(game) ?? { tick: tickCount, share: goal };
  const step = (tickCount - last.tick) / FADE;
  // a run started again counts its ticks from nothing
  const share = step < 0 ? goal : clamp(goal, last.share - step, last.share + step);
  hushed.set(game, { tick: tickCount, share });

  return share;
}

// the gusts that say so (`hushes`) die down for a boss's ultimate, so that no dust rolls over a roar
// to be jumped
export function hushAir(effects, game) {
  const share = effects.some((effect) => effect.hushes) ? hushShare(game) : 0;
  if (share <= 0) {
    return effects;
  }

  return effects.flatMap((effect) => {
    if (!effect.hushes) {
      return [effect];
    }

    const thinned = (trail) => ({ ...trail, alpha: (trail.alpha ?? 1) * (1 - share) });

    return share < 1 ? [{ ...effect, trails: effect.trails.map(thinned) }] : [];
  });
}
