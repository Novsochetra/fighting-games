import { hiss, metal, thump } from '../layers.js';

// a long blade drawn slowly along the mouth of its sheath: a thin scrape that climbs, then a ring
function heavyBlossomroninCharge(live, start) {
  const scrape = { type: 'bandpass', from: 1400, to: 4200, resonance: 2.2 };
  hiss(live, { start, ...scrape, attack: 0.09, duration: 0.07, volume: 0.035 });
  metal(live, {
    start: start + 0.12,
    frequencies: [2380, 3610, 5240],
    duration: 0.22,
    volume: 0.014,
  });
}

// the cut: air split by a thin edge, a short clean ring and hardly any weight
function heavyBlossomroninRelease(live, start) {
  const air = { type: 'bandpass', from: 4600, to: 900, resonance: 1.1 };
  hiss(live, { start, ...air, attack: 0.003, duration: 0.14, volume: 0.05 });
  metal(live, {
    start: start + 0.015,
    frequencies: [1980, 3020, 4410],
    duration: 0.16,
    volume: 0.016,
  });
  thump(live, { start, from: 120, to: 58, duration: 0.07, volume: 0.04 });
}

export const BLOSSOMRONIN_HEAVY_SOUNDS = { heavyBlossomroninCharge, heavyBlossomroninRelease };
