import { click, crunch, metal, thump } from './layers.js';
import { longHiss } from './long-hiss.js';

// low stone and air, never a pure tone alone: he is a machine as heavy as a hill
export const air = (live, { start, from, to, attack, duration, volume, type = 'bandpass' }) =>
  longHiss(live, { start, type, from, to, resonance: 0.9, attack, duration, volume });

export function knocks(live, start, { count, every, volume }) {
  for (let i = 0; i < count; i++) {
    const at = start + i * every + ((i * 7) % 3) * 0.013;
    const from = 300 - ((i * 53) % 140);
    thump(live, { start: at, from, to: from * 0.6, duration: 0.07, volume });
    click(live, { start: at, volume: volume * 0.7, frequency: 1700 });
  }
}

export function blow(live, start, { deep, volume }) {
  thump(live, { start, from: 118, to: deep, duration: 0.55, volume: volume * 1.6 });
  thump(live, { start, from: 210, to: 60, duration: 0.16, volume: volume * 0.8 });
  crunch(live, { start, duration: 0.2, volume: volume * 0.6, frequency: 620 });
  metal(live, { start, frequencies: [92, 141, 203], duration: 0.7, volume: volume * 0.16 });
  air(live, {
    start,
    from: 900,
    to: 160,
    attack: 0.02,
    duration: 0.6,
    volume: 0.09,
    type: 'lowpass',
  });
}
