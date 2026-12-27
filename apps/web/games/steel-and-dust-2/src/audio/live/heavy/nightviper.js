import { hiss, metal, thump } from '../layers.js';

// one blade drawn along the other: a thin rasp that climbs
const RASP = [0, 0.05, 0.095];

function heavyNightviperCharge(live, start) {
  RASP.forEach((at, index) => {
    const scrape = { type: 'bandpass', from: 2400 + index * 500, to: 4200, resonance: 2.2 };
    hiss(live, { start: start + at, ...scrape, attack: 0.02, duration: 0.05, volume: 0.026 });
  });
  metal(live, {
    start: start + 0.13,
    frequencies: [2620, 3910],
    duration: 0.09,
    volume: 0.012,
  });
}

// both swords let go, one just after the other
const CUTS = [0, 0.045];

function heavyNightviperRelease(live, start) {
  CUTS.forEach((at) => {
    const air = { type: 'bandpass', from: 4200, to: 1100, resonance: 1.4 };
    hiss(live, { start: start + at, ...air, attack: 0.003, duration: 0.09, volume: 0.045 });
  });
  metal(live, {
    start: start + 0.05,
    frequencies: [2140, 3230, 4410],
    duration: 0.1,
    volume: 0.012,
  });
  thump(live, { start, from: 140, to: 64, duration: 0.07, volume: 0.045 });
}

export const NIGHTVIPER_HEAVY_SOUNDS = { heavyNightviperCharge, heavyNightviperRelease };
