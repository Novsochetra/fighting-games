import { createTrack } from '../../synth/track.js';
import { PAINTS } from './paints.js';

const JOIN_SECONDS = 0.4;
const LOUDNESS = 0.18;

// the end of the track folded under its start, so the loop has no seam to hear
export function seamless(samples, joined) {
  const length = samples.length - joined;
  const looped = samples.slice(0, length);
  for (let i = 0; i < joined; i++) {
    const turn = ((i / joined) * Math.PI) / 2;
    looped[i] = samples[i] * Math.sin(turn) + samples[length + i] * Math.cos(turn);
  }

  return looped;
}

// brought to one loudness, whatever its peaks, so the levels alone say how loud each is heard
export function levelled(samples) {
  let energy = 0;
  for (let i = 0; i < samples.length; i++) {
    energy += samples[i] * samples[i];
  }

  const scale = LOUDNESS / Math.max(1e-6, Math.sqrt(energy / samples.length));
  for (let i = 0; i < samples.length; i++) {
    samples[i] = Math.max(-1, Math.min(1, samples[i] * scale));
  }

  return samples;
}

export function bake(context, name) {
  const { paint, seconds, rate, once } = PAINTS[name];
  const joined = once ? 0 : Math.round(JOIN_SECONDS * rate);
  const track = createTrack(Math.round(seconds * rate) + joined, rate);
  paint(track);

  const samples = levelled(once ? track.samples : seamless(track.samples, joined));
  const buffer = context.createBuffer(1, samples.length, rate);
  buffer.getChannelData(0).set(samples);

  return buffer;
}
