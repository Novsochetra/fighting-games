import { MOVE_ORDER, TECHNIQUE_ORDER } from '../move-list.js';

// the arcs of his staff are painted in his own strips, so he leaves only the painted spark where a
// blow lands and blue `shadows` of his body where he rushes or dives, in `shadowFrame`, a frame with
// no arc on it
const BURST = 'thundermasterBlow';

const bursts = Object.fromEntries(
  [...MOVE_ORDER, ...TECHNIQUE_ORDER].map((id) => [id, { burst: BURST }]),
);

export const THUNDERMASTER_FIGHT_TRAIL = {
  shadowEvery: 3,
  shadowLife: 9,
  dash: { every: 4 },
  moves: {
    ...bursts,
    L5: { shadows: true, shadowFrame: ['rising_dragon', 4], burst: BURST },
    DA: { shadows: true, shadowFrame: ['dash', 2], burst: BURST },
    C1: { shadows: true, shadowFrame: ['iron_stab', 10], burst: BURST },
    ADK: { shadows: true, shadowFrame: ['plunge', 1], burst: BURST },
    S1: { shadows: true, shadowFrame: ['thunder_lance', 2], burst: BURST },
    AS: { shadows: true, shadowFrame: ['falling_thunder', 3], burst: BURST },
  },
};
