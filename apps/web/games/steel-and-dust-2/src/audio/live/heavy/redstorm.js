import { click, hiss, metal, thump } from '../layers.js';

// the links of the chain running through his hand, closer together as he pulls it tight
const LINKS = [
  [0, 1900],
  [0.045, 2300],
  [0.08, 2050],
  [0.11, 2500],
];

function heavyRedstormCharge(live, start) {
  LINKS.forEach(([at, frequency]) => {
    metal(live, {
      start: start + at,
      frequencies: [frequency, frequency * 1.52],
      duration: 0.05,
      volume: 0.02,
    });
    click(live, { start: start + at, volume: 0.02, frequency: 4200 });
  });

  const swing = { type: 'bandpass', from: 380, to: 1500, resonance: 1.4 };
  hiss(live, { start: start + 0.02, ...swing, attack: 0.1, duration: 0.06, volume: 0.05 });
}

// the hook let go: a heavy blade through the air and the chain snapping taut behind it
function heavyRedstormRelease(live, start) {
  const cut = { type: 'bandpass', from: 3000, to: 700, resonance: 1.3 };
  hiss(live, { start, ...cut, attack: 0.004, duration: 0.13, volume: 0.045 });
  metal(live, {
    start: start + 0.05,
    frequencies: [1240, 1870, 2710],
    duration: 0.12,
    volume: 0.02,
  });
  thump(live, { start, from: 130, to: 60, duration: 0.09, volume: 0.05 });
}

export const REDSTORM_HEAVY_SOUNDS = { heavyRedstormCharge, heavyRedstormRelease };
