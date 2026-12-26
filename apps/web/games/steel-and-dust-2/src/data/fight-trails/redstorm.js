import { MOVE_ORDER, TECHNIQUE_ORDER } from '../move-list.js';

// the arcs of his hook are painted in his own strips, so he leaves only the painted burst where a
// blow lands and crimson `shadows` of his body where he rushes or dives, in `shadowFrame`, a frame
// with no arc on it
const BURST = 'redstormBlow';

const bursts = Object.fromEntries(
  [...MOVE_ORDER, ...TECHNIQUE_ORDER].map((id) => [id, { burst: BURST }]),
);

export const REDSTORM_FIGHT_TRAIL = {
  shadowEvery: 3,
  shadowLife: 9,
  dash: { every: 4 },
  moves: {
    ...bursts,
    L5: { shadows: true, shadowFrame: ['rising_dragon', 3], burst: BURST },
    DA: { shadows: true, shadowFrame: ['dash', 2], burst: BURST },
    ADK: { shadows: true, shadowFrame: ['plunge', 1], burst: BURST },
    AS: { shadows: true, shadowFrame: ['jump', 3], burst: BURST },
  },
};
