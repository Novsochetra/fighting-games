import { lampOf } from '../../../sim/stage/lamps.js';
import { trait } from './motion.js';

const OWN_LIGHT = Object.freeze({ warm: 1, cold: 0 });
const LOW = 0.86;

// a flame that struggles: it drops and leaps every few ticks and never on a beat
const flutter = (tick, seed) =>
  0.25 +
  0.5 * trait(Math.floor((tick + seed * 5) / 4) + seed * 131, 1) +
  0.25 * trait(Math.floor(tick / 9) + seed * 17, 2);

// how one of a zone's lamps burns on a tick, as shares: its own `warm` light, and the pale one (`cold`)
// it shrinks to while her light is near. One going out gutters too, but keeps its own colour
export function lampGlow({ lit, troubled }, { tick, seed = 0 }) {
  const struggle = Math.max(troubled, lit < 1 ? 1 : 0);
  const flicker = 1 - struggle + struggle * flutter(tick, seed);

  return {
    warm: lit * (1 - LOW * troubled) * flicker,
    cold: lit * troubled * (0.4 + 0.6 * flutter(tick + 2, seed + 3)),
  };
}

const seedOf = (place) => (place === 'gate' ? 7 : place);

// what a light or a flame of a zone's scene burns at: all of its own, or as its zone's lamp does
export function glowOf({ lamp: place }, { game, zoneLeft, tick }) {
  const lamp = place === undefined ? null : lampOf(game, { left: zoneLeft, place });

  return lamp ? lampGlow(lamp, { tick, seed: seedOf(place) }) : OWN_LIGHT;
}

// a loop as its lamp leaves it. Her half of a pair (`cold`) comes as the lamp's own light goes. One with
// smaller ones to shrink to (`dim`: [up to which share of it, their frames], the smallest first) is whole
// at every size: amber thinned out over blue stone goes grey
export function byLamp(loop, air) {
  const { warm, cold } = glowOf(loop, air);
  if (!loop.dim) {
    return { loop, share: loop.cold ? cold : warm };
  }

  const [, frames] = loop.dim.find(([most]) => warm <= most) ?? [1, loop.frames];

  return { loop: { ...loop, frames }, share: 1 };
}
