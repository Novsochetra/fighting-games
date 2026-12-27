import { MOVE_ORDER, TECHNIQUE_ORDER } from '../move-list.js';

// the arcs of his sword are painted in his own strips, so he leaves only the painted cut where a blow
// lands and pink `shadows` of his body where he rushes or dives, in `shadowFrame`, a frame with no arc
// on it
const BURST = 'blossomroninBlow';

const bursts = Object.fromEntries(
  [...MOVE_ORDER, ...TECHNIQUE_ORDER].map((id) => [id, { burst: BURST }]),
);

export const BLOSSOMRONIN_FIGHT_TRAIL = {
  shadowEvery: 3,
  shadowLife: 9,
  // he skids leaning further ahead than the stance he comes out of it in, so a shadow of the skid would
  // stand in front of him
  dash: { every: 4, untilSkid: true },
  moves: {
    ...bursts,
    L5: { shadows: true, shadowFrame: ['rising_dragon', 4], burst: BURST },
    C1: { shadows: true, shadowFrame: ['dash', 2], burst: BURST },
    K3: { shadows: true, shadowFrame: ['dash', 2], burst: BURST },
    DA: { shadows: true, shadowFrame: ['dash', 2], burst: BURST },
    ADK: { shadows: true, shadowFrame: ['plunge', 1], burst: BURST },
    S1: { shadows: true, shadowFrame: ['dash', 2], burst: BURST },
    AS: { shadows: true, shadowFrame: ['falling_petal', 1], burst: BURST },
  },
};
