import { blip, click, crunch, hiss, thump } from './layers.js';

// a brick tower going over on its foot: stone grinding on stone, deeper as it goes, mortar cracking
// over it ever faster
function towerGroan(live, start) {
  const grind = { type: 'bandpass', from: 420, to: 150, resonance: 2.4 };
  hiss(live, { start, ...grind, attack: 0.12, duration: 0.85, volume: 0.13 });
  blip(live, { start, frequency: 74, duration: 0.8, volume: 0.08, wave: 'sawtooth' });
  thump(live, { start: start + 0.3, from: 66, to: 34, duration: 0.6, volume: 0.24 });
  [0.02, 0.2, 0.34, 0.45, 0.53, 0.6, 0.65, 0.7].forEach((at, i) => {
    click(live, { start: start + at, volume: 0.05 + i * 0.006, frequency: 1300 - i * 90 });
  });
}

// all of it hitting the banks at once: a blow felt more than heard, the wall bursting over it, then
// bricks raining down and dust breathing out long after
function towerFall(live, start) {
  thump(live, { start, from: 104, to: 22, duration: 1.7, volume: 0.52 });
  thump(live, { start: start + 0.07, from: 170, to: 48, duration: 0.5, volume: 0.26 });
  crunch(live, { start, duration: 0.75, volume: 0.3, frequency: 420 });
  crunch(live, { start: start + 0.12, duration: 0.5, volume: 0.16, frequency: 1100 });
  const breath = { type: 'lowpass', from: 900, to: 220, resonance: 0.6 };
  hiss(live, { start: start + 0.05, ...breath, attack: 0.08, duration: 1.7, volume: 0.1 });
  for (let i = 0; i < 13; i++) {
    const at = start + 0.18 + i * 0.075 + (i % 3) * 0.02;
    click(live, { start: at, volume: 0.075 - i * 0.004, frequency: 1700 - (i % 5) * 230 });
  }
}

export const TOPPLE_SOUNDS = { towerGroan, towerFall };
