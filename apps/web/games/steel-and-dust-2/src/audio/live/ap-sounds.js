import { AP_MOODS } from './ap-moods.js';
import { breath, glass } from './glass.js';
import { blip, click, hiss, thump } from './layers.js';

// she comes down out of the trees: a long glass note, and air let out slowly under it
function apArrives(live, start) {
  glass(live, { start, from: 294, to: 440, swell: 0.7, duration: 1.4, volume: 0.05 });
  glass(live, { start: start + 0.5, from: 659, swell: 0.6, duration: 1.2, volume: 0.025 });
  breath(live, { start, from: 500, to: 1400, swell: 0.8, duration: 1, volume: 0.05 });
}

function apBreath(live, start) {
  breath(live, { start, from: 700, to: 3200, swell: 0.5, duration: 0.14, volume: 0.1 });
  glass(live, { start, from: 523, to: 784, swell: 0.45, duration: 0.2, volume: 0.035 });
}

function apSwoop(live, start) {
  breath(live, { start, from: 3400, to: 500, swell: 0.03, duration: 0.6, volume: 0.14 });
  glass(live, { start, from: 988, to: 392, swell: 0.02, duration: 0.6, volume: 0.05 });
}

// her hair lifting: dry strands sliding over each other
function apHair(live, start) {
  breath(live, { start, from: 1800, to: 4200, swell: 0.4, duration: 0.16, volume: 0.07 });
  for (let i = 0; i < 5; i++) {
    click(live, { start: start + 0.08 + i * 0.08, volume: 0.02, frequency: 3200 + i * 300 });
  }
}

function apLash(live, start) {
  breath(live, { start, from: 5200, to: 900, swell: 0.015, duration: 0.24, volume: 0.17 });
  thump(live, { start, from: 190, to: 80, duration: 0.14, volume: 0.1 });
}

function apGasp(live, start) {
  breath(live, { start, from: 900, to: 2600, swell: 0.12, duration: 0.24, volume: 0.09 });
  glass(live, { start: start + 0.05, from: 880, swell: 0.1, duration: 0.4, volume: 0.03 });
}

function apWisp(live, start) {
  [1047, 1319, 1568].forEach((from, i) => {
    glass(live, {
      ...{ start: start + i * 0.05, from, to: from * 0.8 },
      ...{ swell: 0.01, duration: 0.4, volume: 0.03 },
    });
  });
}

// a small light bursting: a drop on glass
function apBurst(live, start) {
  blip(live, { start, frequency: 1760, duration: 0.18, volume: 0.05, wave: 'sine' });
  glass(live, { start, from: 1175, to: 880, swell: 0.004, duration: 0.3, volume: 0.03 });
  breath(live, { start, from: 4000, to: 1500, swell: 0.005, duration: 0.14, volume: 0.05 });
}

const apPop = (live, start) =>
  blip(live, { start, frequency: 1319, duration: 0.14, volume: 0.04, wave: 'sine' });

function apDim(live, start) {
  glass(live, { start, from: 784, to: 262, swell: 0.03, duration: 0.5, volume: 0.05 });
}

// the ring closing: a tone that climbs for as long as it takes, three quarters of a second
function apOut(live, start) {
  glass(live, { start, from: 330, to: 988, swell: 0.7, duration: 0.08, volume: 0.05 });
  breath(live, { start, from: 400, to: 2400, swell: 0.7, duration: 0.08, volume: 0.05 });
}

function apKindle(live, start) {
  thump(live, { start, from: 150, to: 60, duration: 0.3, volume: 0.2 });
  [523, 784, 1175].forEach((from) => {
    glass(live, { start, from, swell: 0.006, duration: 0.8, volume: 0.035 });
  });
  breath(live, { start, from: 3600, to: 900, swell: 0.01, duration: 0.4, volume: 0.1 });
}

// a stone coming loose and going up: a low hum with grit in it
function apLift(live, start) {
  glass(live, { start, from: 98, to: 196, swell: 0.4, duration: 0.5, volume: 0.09 });
  hiss(live, {
    ...{ start, type: 'lowpass', from: 300, to: 900, resonance: 1.2 },
    ...{ attack: 0.2, duration: 0.5, volume: 0.06 },
  });
}

export const AP_SOUNDS = {
  apArrives,
  apBreath,
  apSwoop,
  apHair,
  apLash,
  apGasp,
  apWisp,
  apBurst,
  apPop,
  apDim,
  apOut,
  apKindle,
  apLift,
  ...AP_MOODS,
};
