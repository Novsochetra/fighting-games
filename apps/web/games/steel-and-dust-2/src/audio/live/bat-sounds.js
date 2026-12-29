import { envelopeGain, oscillator } from './nodes.js';
import { click, crunch, hiss } from './layers.js';
import { longHiss } from './long-hiss.js';

// one small bat's call: a thin note that falls off fast, high over everything else
export function squeak(live, { start, frequency, volume }) {
  const destination = envelopeGain(live, {
    destination: live.chain.effectsBus,
    start,
    attack: 0.004,
    peak: volume,
    decay: 0.06,
  });
  const falls = { from: frequency, to: frequency * 0.62 };

  oscillator(live, { wave: 'sine', ...falls, start, duration: 0.07, destination });
}

export function flutter(live, { start, volume, frequency }) {
  const wing = { type: 'bandpass', from: frequency, to: frequency * 0.6, resonance: 1.2 };
  hiss(live, { start, ...wing, attack: 0.008, duration: 0.045, volume });
}

// wings beating somewhere up in the dark, more and more of them, and the first thin calls
function batsStir(live, start) {
  for (let i = 0; i < 12; i++) {
    const at = start + 1.15 * Math.sqrt(i / 12);
    flutter(live, { start: at, volume: 0.03 + i * 0.006, frequency: 700 + ((i * 173) % 500) });
  }

  [0.18, 0.55, 0.74, 0.98, 1.1].forEach((at, i) => {
    squeak(live, { start: start + at, frequency: 5200 + ((i * 937) % 2400), volume: 0.012 });
  });
}

// hundreds pouring over: a soft rush of air with the beat of wings running through it
function batsCross(live, start) {
  const rush = { type: 'bandpass', from: 420, to: 760, resonance: 0.6 };
  longHiss(live, { start, ...rush, attack: 0.7, duration: 2, volume: 0.13 });
  const air = { type: 'highpass', from: 2600, to: 1500, resonance: 0.7 };
  longHiss(live, { start, ...air, attack: 0.9, duration: 1.6, volume: 0.035 });
  for (let i = 0; i < 22; i++) {
    const at = start + 0.1 + i * 0.105 + ((i * 7) % 5) * 0.011;
    flutter(live, {
      start: at,
      volume: 0.05 + (i % 3) * 0.015,
      frequency: 520 + ((i * 211) % 640),
    });
  }

  [0.3, 0.62, 0.86, 1.2, 1.44, 1.9].forEach((at, i) => {
    squeak(live, { start: start + at, frequency: 4800 + ((i * 1231) % 3000), volume: 0.015 });
  });
}

// a clay pot breaking, and the smoke welling up out of it
function smokePot(live, start) {
  crunch(live, { start, duration: 0.09, volume: 0.16, frequency: 1700 });
  click(live, { start: start + 0.03, volume: 0.09, frequency: 3600 });
  const welling = { type: 'lowpass', from: 420, to: 1300, resonance: 0.6 };
  longHiss(live, { start: start + 0.04, ...welling, attack: 0.12, duration: 0.7, volume: 0.15 });
}

export const BAT_SOUNDS = { batsStir, batsCross, smokePot };
