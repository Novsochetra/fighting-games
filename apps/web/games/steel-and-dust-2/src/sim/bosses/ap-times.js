import { AP_KINDLE, AP_LASH, AP_LIGHTS, AP_STONES, AP_WISPS } from '../../data/ap.js';
import { clamp, easeOutCubic } from '../../lib/math.js';

// when each thing the Ap has loosed strikes, and how far it has come, for the rules it strikes by
// (hazards/ap-rules.js) and for how it is drawn (render/fx/ap-hazards.js)

export const STONE_DROPS = AP_STONES.rise + AP_STONES.hang;
export const STONE_LANDS = STONE_DROPS + AP_STONES.fall;

export const isStoneFalling = ({ time }) => time > STONE_DROPS && time <= STONE_LANDS + 1;

export function stoneHeight(time) {
  if (time < AP_STONES.rise) {
    return easeOutCubic(time / AP_STONES.rise) * AP_STONES.high;
  }

  const falling = clamp((time - STONE_DROPS) / AP_STONES.fall, 0, 1);

  return AP_STONES.high * (1 - falling * falling);
}

export const isDarting = (light) => light.time >= light.flaresAt + AP_LIGHTS.flare;
export const isFlaring = (light) => light.time >= light.flaresAt && !isDarting(light);

export const lashTip = ({ time, reach }) => reach * easeOutCubic(Math.min(1, time / AP_LASH.sweep));

export const isLashing = ({ time }) => time < AP_LASH.life - 3;

// the ring closes to where her light will reach when she kindles
export const ringSize = (time) =>
  AP_KINDLE.from - (AP_KINDLE.from - AP_KINDLE.to) * Math.min(1, time / AP_KINDLE.closes);

// a wisp leaves her lips the way she looks, clear of her profile, and only then goes over in an arc to its spot
// on the floor, slow to climb at first
export function wispAt({ from, to, direction }, time) {
  const { clears, flight, rise } = AP_WISPS;
  const x = from.x + direction * clears.pace * clamp(time, 0, clears.ticks);
  const share = clamp((time - clears.ticks) / (flight - clears.ticks), 0, 1) ** clears.eases;

  return {
    x: x + (to.x - x) * share,
    y: from.y + (to.y - 4 - from.y) * share - rise * 4 * share * (1 - share),
  };
}
