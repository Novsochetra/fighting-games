import { click, hiss, metal } from './layers.js';
import { envelopeGain, oscillator } from './nodes.js';

// what the False Naga is heard with: no instrument and no tune, only noise, iron and a hum
// (audio/live/false-naga-sounds.js, false-naga-state-sounds.js)

const STEAM = { type: 'highpass', from: 2600, to: 1500, resonance: 0.7 };
// two motors that never quite agree
const MOTORS = [1, 1.018];

// a machine under load: low, and rising till what it gathers for is there
export function hum(live, { start, from, to, duration, volume }) {
  const attack = duration * 0.8;
  const envelope = envelopeGain(live, {
    destination: live.chain.effectsBus,
    start,
    attack,
    peak: volume / MOTORS.length,
    decay: duration - attack,
  });
  for (const pace of MOTORS) {
    const pitch = { wave: 'triangle', from: from * pace, to: to * pace };
    oscillator(live, { ...pitch, start, duration, destination: envelope });
  }

  const rumble = { type: 'lowpass', from: from * 3, to: to * 5, resonance: 2 };
  hiss(live, { start, ...rumble, attack, duration: duration - attack, volume: volume * 0.6 });
}

export const steam = (live, { start, duration, volume, attack = 0.02 }) =>
  hiss(live, { start, ...STEAM, attack, duration, volume });

export function scrape(live, { start, from = 900, to = 2400, duration = 0.3, volume = 0.08 }) {
  const edge = { type: 'bandpass', from, to, resonance: 7 };
  hiss(live, { start, ...edge, attack: duration * 0.6, duration: duration * 0.4, volume });
}

// iron let go: too short and too many notes at once to be one
export const clang = (live, { start, low = 190, duration = 0.12, volume = 0.05 }) =>
  metal(live, { start, frequencies: [low, low * 1.53, low * 2.77], duration, volume });

export function rattle(live, { start, count, every, volume }) {
  for (let i = 0; i < count; i++) {
    click(live, { start: start + i * every, volume, frequency: 1100 + (i % 3) * 420 });
  }
}
