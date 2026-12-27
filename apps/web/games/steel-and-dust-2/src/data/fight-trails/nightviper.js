import { MOVE_ORDER, TECHNIQUE_ORDER } from '../move-list.js';

// the arcs of her swords are painted in her own strips, so she leaves only the painted burst where a
// blow lands and violet `shadows` of her body where she rushes or dives, in `shadowFrame`, a frame
// with no arc on it
const BURST = 'nightviperBlow';

const bursts = Object.fromEntries(
  [...MOVE_ORDER, ...TECHNIQUE_ORDER].map((id) => [id, { burst: BURST }]),
);

export const NIGHTVIPER_FIGHT_TRAIL = {
  shadowEvery: 3,
  shadowLife: 9,
  dash: { every: 4 },
  moves: {
    ...bursts,
    L5: { shadows: true, shadowFrame: ['rising_dragon', 4], burst: BURST },
    K3: { shadows: true, shadowFrame: ['twin_lunge', 3], burst: BURST },
    C1: { shadows: true, shadowFrame: ['thrust', 4], burst: BURST },
    DA: { shadows: true, shadowFrame: ['dash', 2], burst: BURST },
    ADK: { shadows: true, shadowFrame: ['plunge', 1], burst: BURST },
    S1: { shadows: true, shadowFrame: ['thrust', 4], burst: BURST },
    AS: { shadows: true, shadowFrame: ['plunge', 2], burst: BURST },
  },
};
