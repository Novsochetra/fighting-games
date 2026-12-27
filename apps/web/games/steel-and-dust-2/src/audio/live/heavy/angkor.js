import { hiss, metal, thump } from '../layers.js';

// one long blade drawn back through the air, ringing as it stops
function heavyAngkorCharge(live, start) {
  const draw = { type: 'bandpass', from: 1500, to: 3600, resonance: 2 };
  hiss(live, { start, ...draw, attack: 0.12, duration: 0.07, volume: 0.04 });
  metal(live, { start: start + 0.13, frequencies: [1760, 2640], duration: 0.16, volume: 0.014 });
}

// its whole weight let go: the air it pushes, a low blow under it and the blade's ring
function heavyAngkorRelease(live, start) {
  const air = { type: 'bandpass', from: 3000, to: 700, resonance: 1.3 };
  hiss(live, { start, ...air, attack: 0.004, duration: 0.14, volume: 0.06 });
  thump(live, { start, from: 120, to: 52, duration: 0.11, volume: 0.06 });
  metal(live, { start: start + 0.02, frequencies: [2093, 3136], duration: 0.18, volume: 0.016 });
}

export const ANGKOR_HEAVY_SOUNDS = { heavyAngkorCharge, heavyAngkorRelease };
