import { click, hiss, metal, thump } from '../layers.js';

// the chain picking up speed round his hand, each turn quicker than the last
const TURNS = [0, 0.06, 0.105, 0.14];

function heavyBluetigerCharge(live, start) {
  TURNS.forEach((at, index) => {
    const turn = { type: 'bandpass', from: 900 + index * 200, to: 420, resonance: 1.6 };
    hiss(live, { start: start + at, ...turn, attack: 0.01, duration: 0.05, volume: 0.03 });
    click(live, { start: start + at, volume: 0.014, frequency: 3900 + index * 300 });
  });
}

// the nunchaku let go: a flat stick through the air, the short rattle of its chain, a dull knock
function heavyBluetigerRelease(live, start) {
  const air = { type: 'bandpass', from: 1900, to: 420, resonance: 1.2 };
  hiss(live, { start, ...air, attack: 0.004, duration: 0.12, volume: 0.055 });
  metal(live, {
    start: start + 0.02,
    frequencies: [1240, 1930, 2710],
    duration: 0.07,
    volume: 0.014,
  });
  thump(live, { start, from: 150, to: 62, duration: 0.09, volume: 0.065 });
}

export const BLUETIGER_HEAVY_SOUNDS = { heavyBluetigerCharge, heavyBluetigerRelease };
