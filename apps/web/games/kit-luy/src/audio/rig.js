import { noiseBuffer } from '../../../../packages/audio/src/noise-buffer.js';
import { openContext } from '../../../../packages/audio/src/open-context.js';
import { MASTER_GAIN } from '../data/sounds.js';

export const NOISE_SECONDS = 1;

function build(context) {
  const out = context.createGain();

  out.gain.value = MASTER_GAIN;
  out.connect(context.destination);

  return { context, out, noise: noiseBuffer(context, NOISE_SECONDS), hasRun: false };
}

export function openRig(window) {
  return openContext(window, build);
}
