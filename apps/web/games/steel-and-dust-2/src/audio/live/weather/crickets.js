import { randomBetween } from '../../../lib/math.js';
import { envelopeGain, oscillator } from '../nodes.js';

const CHIRP_SECONDS = [0.45, 1.3];
// one chirp is a few strokes of the wing in a row
const STROKES = [0, 0.032, 0.064];
const PITCH = [4200, 4900];
const LOUD = 0.016;

export function chirpNow(weather, { level, now }) {
  if (level <= 0 || now < weather.nextChirp) {
    return false;
  }

  weather.nextChirp = now + randomBetween(...CHIRP_SECONDS) / Math.max(0.35, level);

  return true;
}

export function playChirp(live, { destination, start, level }) {
  const pitch = randomBetween(...PITCH);
  for (const wait of STROKES) {
    const envelope = envelopeGain(live, {
      destination,
      start: start + wait,
      attack: 0.004,
      peak: LOUD * level,
      decay: 0.018,
    });
    oscillator(live, {
      wave: 'sine',
      from: pitch,
      to: pitch,
      start: start + wait,
      duration: 0.026,
      destination: envelope,
    });
  }
}
