import { envelopeGain, oscillator } from './nodes.js';

// old wood under load: a low voice that swells, sags and dies
export function groan(live, { start, from, to, duration, volume }) {
  const destination = envelopeGain(live, {
    destination: live.chain.effectsBus,
    start,
    attack: duration * 0.35,
    peak: volume,
    decay: duration * 0.65,
  });

  oscillator(live, { wave: 'sawtooth', from, to, start, duration, destination });
}
