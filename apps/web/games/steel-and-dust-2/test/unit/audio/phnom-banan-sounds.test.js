import { describe, expect, it } from 'vitest';
import { buildChain } from '../../../src/audio/context/build-chain.js';
import { BAT_SOUNDS } from '../../../src/audio/live/bat-sounds.js';
import { PB_FALL_SOUNDS } from '../../../src/audio/live/pb-fall-sounds.js';
import { PB_HOIST_SOUNDS } from '../../../src/audio/live/pb-hoist-sounds.js';
import { createFakeAudioContext, nodesOfKind } from './fake-audio-context.js';

const START = 3;
const SOUNDS = Object.entries({ ...PB_FALL_SOUNDS, ...PB_HOIST_SOUNDS });
const WITH_NOISE = [...SOUNDS, ...Object.entries(BAT_SOUNDS)];
// entered at random, the one second noise buffer is sure to last only this long
const SURE_OF_NOISE = 0.26;

function played(sound) {
  const context = createFakeAudioContext({ state: 'running' });
  const chain = buildChain(context);
  context.nodes.length = 0;
  sound({ context, chain }, START);

  return context;
}

const peaksOf = (context) =>
  nodesOfKind(context, 'gain').flatMap((node) =>
    node.gain.events
      .filter(([method]) => method === 'linearRampToValueAtTime')
      .map(([, peak]) => peak),
  );

describe('the sounds of Phnom Banan’s rides and its tub', () => {
  it.each(SOUNDS)('%s is short and quiet', (_, sound) => {
    const context = played(sound);
    const sources = [
      ...nodesOfKind(context, 'oscillator'),
      ...nodesOfKind(context, 'bufferSource'),
    ];

    expect(Math.max(...sources.map((node) => node.stops[0][0]))).toBeLessThan(START + 4);
    expect(Math.max(...peaksOf(context))).toBeLessThanOrEqual(0.2);
  });
});

describe('Phnom Banan’s long noise layers', () => {
  it.each(WITH_NOISE)('%s never runs out of noise', (_, sound) => {
    for (const source of nodesOfKind(played(sound), 'bufferSource')) {
      const lasts = source.stops[0][0] - source.starts[0][0];

      expect(source.loop || lasts <= SURE_OF_NOISE, `a layer of ${lasts} s`).toBe(true);
    }
  });
});
