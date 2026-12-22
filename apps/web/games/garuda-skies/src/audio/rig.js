import { noiseBuffer } from '../../../../packages/audio/src/noise-buffer.js';
import { openContext } from '../../../../packages/audio/src/open-context.js';

const NOISE_SECONDS = 2;

function build(context) {
  const limiter = context.createDynamicsCompressor();
  const effects = context.createGain();
  const music = context.createGain();

  effects.connect(limiter);
  music.connect(limiter);
  limiter.connect(context.destination);

  return { context, effects, music, noise: noiseBuffer(context, NOISE_SECONDS) };
}

export function openRig(window) {
  return openContext(window, build);
}
