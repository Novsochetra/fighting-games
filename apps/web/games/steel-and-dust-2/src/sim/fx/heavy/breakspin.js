import { BREAKSPIN_HEAVY_ART as ART } from '../../../art/heavy-fx/breakspin.js';
import { bodyPoint } from '../../fighters/body-point.js';
import { addBurst } from '../../summons/bursts.js';
import { defaultKit, fxSparks } from './default-kit.js';

const SOUNDS = { charge: 'heavyBreakspinCharge', release: 'heavyBreakspinRelease' };
// where each kick's sweep of fire ends, from his feet, and a spin's flat ring round him
const SWEEP = { sprite: 'breakspinArc', ahead: 20, up: 26, scale: 0.8 };
const RING = { sprite: 'breakspinRing', ahead: 0, up: 6, scale: 0.9 };
const SWEEPS = {
  K1: { ...SWEEP, up: 20 },
  K2: RING,
  C2: { ...RING, up: 26 },
  UK: { ...SWEEP, ahead: 12, up: 34 },
  LLK: { ...SWEEP, ahead: 12, up: 34 },
};
const BLOW_SIZE = 0.9;
const FLURRY_SIZE = 0.6;
const RING_EVERY = 8;

function sweep(game, fighter, move) {
  const { sprite, scale, ...at } = SWEEPS[move.id] ?? SWEEP;
  addBurst(game, { sprite, scale, ...bodyPoint(fighter, at), direction: fighter.facing });
}

// little fire and gone fast, so his body always shows: a sweep behind the kick, a new ring for each
// turn of a spin, and one hot burst where it lands
export const BREAKSPIN_HEAVY_KIT = {
  ...defaultKit(ART, SOUNDS),
  release: sweep,

  trail(game, fighter, move, time) {
    const since = time - move.startup;
    if (move.multiHit && since > 0 && since % RING_EVERY === 0) {
      sweep(game, fighter, move);
    }
  },

  impact(game, hit) {
    const scale = hit.move.multiHit ? FLURRY_SIZE : BLOW_SIZE;
    addBurst(game, { sprite: 'breakspinBlow', x: hit.x, y: hit.y, scale });
    fxSparks(game, { x: hit.x, y: hit.y, count: 4, color: ART.hot, speed: 3.2 });
  },
};
