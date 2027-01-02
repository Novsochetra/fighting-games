import { groan } from './groan.js';
import { click, crunch, metal, thump } from './layers.js';
import { longHiss } from './long-hiss.js';

// iron, water and air under pressure: every sound of his is made of these
export const air = (live, { start, from, to, attack, duration, volume, type = 'bandpass' }) =>
  longHiss(live, { start, type, from, to, resonance: 0.9, attack, duration, volume });

// a valve lets go: sharp at first, and thinner as it goes
export function valve(live, start, { duration, volume }) {
  air(live, { start, from: 3800, to: 1900, attack: 0.008, duration, volume });
  air(live, { start, from: 900, to: 420, attack: 0.01, duration: duration * 0.5, volume });
}

// a joint of his turning under its motor
export function servo(live, start, { from, to, duration, volume }) {
  groan(live, { start, from, to, duration, volume });
  groan(live, { start, from: from * 2.02, to: to * 2.02, duration, volume: volume * 0.35 });
  air(live, { start, from: 1500, to: 2100, attack: duration * 0.3, duration, volume });
}

// a foot, a claw or all of him coming down on planks
export function stomp(live, start, { deep, volume }) {
  thump(live, { start, from: 128, to: deep, duration: 0.42, volume: volume * 1.5 });
  thump(live, { start, from: 240, to: 74, duration: 0.12, volume: volume * 0.8 });
  crunch(live, { start, duration: 0.13, volume: volume * 0.7, frequency: 520 });
  metal(live, { start, frequencies: [117, 181, 259], duration: 0.5, volume: volume * 0.18 });
}

// plates, bolts and chips, one after another
export function clatter(live, start, { count, every, volume }) {
  for (let i = 0; i < count; i++) {
    const at = start + i * every + ((i * 5) % 3) * 0.017;
    const low = 290 + ((i * 97) % 220);
    metal(live, { start: at, frequencies: [low, low * 1.53], duration: 0.16, volume });
    click(live, { start: at, volume, frequency: 2200 });
  }
}

// electricity over water: dry ticks, no two the same way apart
export function crackle(live, start, { count, lasts, volume }) {
  for (let i = 0; i < count; i++) {
    const at = start + (((i * 61) % 97) / 97) * lasts;
    click(live, { start: at, volume: volume * (0.5 + ((i * 37) % 50) / 100), frequency: 4200 });
  }
}

export function thunder(live, start, volume) {
  crackle(live, start, { count: 9, lasts: 0.12, volume: volume * 0.8 });
  thump(live, { start, from: 96, to: 27, duration: 1.1, volume });
  air(live, {
    ...{ start, from: 2600, to: 130, attack: 0.006, duration: 0.5 },
    ...{ volume: volume * 0.9, type: 'lowpass' },
  });
  air(live, {
    ...{ start: start + 0.2, from: 240, to: 70, attack: 0.15, duration: 1.3 },
    ...{ volume: volume * 0.9, type: 'lowpass' },
  });
}
