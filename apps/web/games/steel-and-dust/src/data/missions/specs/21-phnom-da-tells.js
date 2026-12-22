import { hideIn } from '../ambushes.js';

// a pond heron on the cover, gone before the raider under it leaps
export const HERON_TELL = {
  sprite: 'heron',
  period: 120,
  twitch: 8,
  glintRange: 120,
  burst: 'leaves',
  flush: 'heron-flight',
  flushTicks: 5,
  flushRise: 0.6,
  flees: true,
};

export const hide = (kinds, at) => hideIn(kinds, { cover: at, tell: HERON_TELL });
