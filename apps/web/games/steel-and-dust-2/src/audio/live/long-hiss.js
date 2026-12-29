import { biquad, envelopeGain, noise } from './nodes.js';

// `hiss` of layers.js for a layer of more than a fifth of a second: the noise buffer is one second
// long and is entered at random, so without the loop a longer layer is cut off where it runs out
export function longHiss(live, { start, type, from, to, resonance, attack, duration, volume }) {
  const destination = live.chain.effectsBus;
  const envelope = envelopeGain(live, {
    destination,
    start,
    attack,
    peak: volume,
    decay: duration,
  });
  const length = attack + duration;
  const filter = biquad(live, {
    type,
    from,
    to,
    resonance,
    start,
    duration: length,
    destination: envelope,
  });

  noise(live, { start, duration: length, destination: filter }).loop = true;
}
