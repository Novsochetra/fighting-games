import { randomBetween } from '../../lib/math.js';
import { SOUND_DEFINITIONS } from './definitions.js';
import { orderTakes } from './order-takes.js';
import { synthesizeTake } from './synthesize.js';

const SLICE_MS = 8;
const NEXT_SLICE_MS = 30;

const browserClock = {
  now: () => performance.now(),
  later: (callback, milliseconds) => setTimeout(callback, milliseconds),
};

const pitchesOf = ({ takes }) => Array.from({ length: takes }, () => randomBetween(0.94, 1.06));

function bufferOf(context, samples) {
  const buffer = context.createBuffer(1, samples.length, context.sampleRate);
  buffer.getChannelData(0).set(samples);

  return buffer;
}

// combat sounds are synthesized once (a few takes each) and then played as one buffer: building
// 15-20 live nodes for every hit of a fast combo made phones stutter and crackle
export function createBank(context, clock = browserClock) {
  const { sampleRate } = context;
  const built = {};
  const missing = () => Object.keys(SOUND_DEFINITIONS).filter((key) => !built[key]);

  function keep({ key, takes }) {
    built[key] ??= takes.map((samples) => bufferOf(context, samples));

    return built[key];
  }

  function get(key) {
    const definition = SOUND_DEFINITIONS[key];
    if (built[key] || !definition) {
      return built[key] ?? null;
    }

    const takes = pitchesOf(definition).map((pitch, take) =>
      synthesizeTake(key, { pitch, take, sampleRate }),
    );

    return keep({ key, takes });
  }

  // a few sounds at a time, so the title screen hitches as little as it can
  function warmHere() {
    const started = clock.now();
    for (const key of missing()) {
      get(key);
      if (clock.now() - started > SLICE_MS) {
        clock.later(warmHere, NEXT_SLICE_MS);
        return;
      }
    }
  }

  function warm() {
    const orders = missing().map((key) => ({ key, pitches: pitchesOf(SOUND_DEFINITIONS[key]) }));
    orderTakes({ orders, sampleRate }, { onMade: keep, onFail: warmHere });
  }

  return { get, warm, builtCount: () => Object.keys(built).length };
}
