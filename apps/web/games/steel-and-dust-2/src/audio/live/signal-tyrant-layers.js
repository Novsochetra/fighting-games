import { click, crunch, metal, thump } from './layers.js';
import { groan } from './groan.js';
import { longHiss } from './long-hiss.js';

// a machine that talks by radio: clean low air for its light, dry ticks for its current, iron for its feet
export const light = (live, { start, from, to, attack, duration, volume, type = 'bandpass' }) =>
  longHiss(live, { start, type, from, to, resonance: 1.4, attack, duration, volume });

// current jumping: ticks that never fall quite even
export function crackle(live, start, { count, every, volume }) {
  for (let i = 0; i < count; i++) {
    const at = start + i * every + ((i * 5) % 4) * 0.011;
    click(live, { start: at, volume: volume * (1 - i / (count * 1.5)), frequency: 2600 });
    thump(live, {
      ...{ start: at, from: 420 - ((i * 71) % 160), to: 130, duration: 0.04 },
      volume: volume * 0.6,
    });
  }
}

// two low voices a hair apart beat against each other, as a great coil does
export function hum(live, { start, from, to, duration, volume }) {
  groan(live, { start, from, to, duration, volume });
  groan(live, { start, from: from * 1.016, to: to * 1.016, duration, volume: volume * 0.8 });
}

export function step(live, start, { deep, volume }) {
  thump(live, { start, from: 128, to: deep, duration: 0.42, volume: volume * 1.5 });
  crunch(live, { start, duration: 0.16, volume: volume * 0.55, frequency: 700 });
  metal(live, { start, frequencies: [118, 187], duration: 0.3, volume: volume * 0.14 });
}
