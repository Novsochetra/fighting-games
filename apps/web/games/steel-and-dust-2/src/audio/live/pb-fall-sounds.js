import { flutter, squeak } from './bat-sounds.js';
import { groan } from './groan.js';
import { click, crunch, thump } from './layers.js';
import { longHiss } from './long-hiss.js';

// the diggers' planks over nothing: a groan, the hollow under them ringing, and dry fibres giving
function plankGroan(live, start) {
  groan(live, { start, from: 98, to: 71, duration: 0.45, volume: 0.035 });
  const hollow = { type: 'bandpass', from: 230, to: 170, resonance: 7 };
  longHiss(live, { start, ...hollow, attack: 0.08, duration: 0.36, volume: 0.16 });
  [0.05, 0.13, 0.2, 0.31].forEach((at, i) => {
    click(live, { start: start + at, volume: 0.035 + i * 0.008, frequency: 1100 - i * 110 });
  });
}

// they break: two hard splits, and splinters after them
function plankSplit(live, start) {
  crunch(live, { start, duration: 0.11, volume: 0.085, frequency: 1500 });
  crunch(live, { start: start + 0.09, duration: 0.16, volume: 0.075, frequency: 850 });
  thump(live, { start, from: 190, to: 70, duration: 0.22, volume: 0.13 });
  for (let i = 0; i < 5; i++) {
    click(live, { start: start + 0.14 + i * 0.065, volume: 0.04, frequency: 2300 - i * 240 });
  }
}

// the air of the drop, rising as they gather speed
function fallWind(live, start) {
  const rush = { type: 'bandpass', from: 260, to: 1150, resonance: 0.9 };
  longHiss(live, { start, ...rush, attack: 0.9, duration: 1.4, volume: 0.2 });
  const whistle = { type: 'highpass', from: 1800, to: 3600, resonance: 0.8 };
  longHiss(live, { start, ...whistle, attack: 1.3, duration: 0.9, volume: 0.024 });
}

// the bats they startle, going up past them
function fallWings(live, start) {
  for (let i = 0; i < 14; i++) {
    const at = start + i * 0.065 + ((i * 5) % 3) * 0.012;
    flutter(live, {
      start: at,
      volume: 0.09 + (i % 4) * 0.025,
      frequency: 620 + ((i * 197) % 560),
    });
  }

  [0.12, 0.34, 0.51, 0.77].forEach((at, i) => {
    squeak(live, { start: start + at, frequency: 5000 + ((i * 1103) % 2600), volume: 0.016 });
  });
}

// down on the island of rubble: their weight, then stones knocking on as the dust goes up
function rubbleLanding(live, start) {
  thump(live, { start, from: 96, to: 33, duration: 0.5, volume: 0.11 });
  [0.07, 0.13, 0.24, 0.29, 0.44, 0.63].forEach((at, i) => {
    const from = 330 - ((i * 67) % 170);
    thump(live, { start: start + at, from, to: from * 0.6, duration: 0.06, volume: 0.04 });
    click(live, { start: start + at, volume: 0.04 - i * 0.004, frequency: 2100 });
  });
  const dust = { type: 'lowpass', from: 1100, to: 240, resonance: 0.7 };
  longHiss(live, { start: start + 0.03, ...dust, attack: 0.04, duration: 0.6, volume: 0.08 });
}

export const PB_FALL_SOUNDS = { plankGroan, plankSplit, fallWind, fallWings, rubbleLanding };
