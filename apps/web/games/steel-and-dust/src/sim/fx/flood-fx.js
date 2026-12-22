import { FX_COLORS } from '../../art/fx-colors.js';
import { waterBehind } from '../../data/missions/floods.js';
import { randomBetween } from '../../lib/math.js';
import { addBurst } from '../summons/bursts.js';

// the flood's strips are drawn a game pixel to each of theirs, half as fine as the heroes'
const FLOOD_FX_SCALE = 2;

// its foot lies this far before the row a wader stands in
const NEARER = 3;

// water thrown up round a body too big for the flood: out of the water at the road's back where he
// wades there, and never out of the road's dry stones
export function floodSplash(
  game,
  { x, y },
  { vol = 1, behind = true, scale = FLOOD_FX_SCALE } = {},
) {
  const water = behind ? waterBehind(game.terrain, x) : null;
  const beyond = water !== null && water < y;
  const foot = beyond ? water + NEARER : y;
  addBurst(game, { sprite: 'floodSplash', x: Math.round(x), y: foot, scale, behind, beyond });
  game.io.sfx('splash', false, { x, vol });
}

export function goldMotes(game, { x, y }) {
  for (let i = 0; i < 2; i++) {
    game.particles.push({
      kind: 'mote',
      x: x + randomBetween(-26, 26),
      y: y + randomBetween(-8, 8),
      vx: 0,
      vy: -randomBetween(0.4, 1.2),
      life: 34,
      maxLife: 34,
      color: i ? FX_COLORS.gazeGold : FX_COLORS.sunWhite,
    });
  }
}
