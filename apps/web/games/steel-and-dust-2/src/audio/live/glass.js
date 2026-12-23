import { envelopeGain, oscillator } from './nodes.js';
import { hiss } from './layers.js';

// a wet finger on the rim of a glass: a pure tone that swells out of nothing, a hair out of tune with
// itself, and slides as it dies
export function glass(live, { start, from, to = from, swell, duration, volume }) {
  const destination = envelopeGain(live, {
    destination: live.chain.effectsBus,
    start,
    attack: swell,
    peak: volume,
    decay: duration,
  });
  for (const drift of [1, 1.006, 2.76]) {
    oscillator(live, {
      wave: 'sine',
      from: from * drift,
      to: to * drift,
      start,
      duration: swell + duration,
      destination,
      glide: swell + duration,
    });
  }
}

export const breath = (live, { start, from, to, swell, duration, volume }) =>
  hiss(live, {
    ...{ start, type: 'bandpass', from, to },
    resonance: 1.6,
    attack: swell,
    duration,
    volume,
  });
