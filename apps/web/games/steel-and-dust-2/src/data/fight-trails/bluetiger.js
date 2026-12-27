import { MOVE_ORDER, TECHNIQUE_ORDER } from '../move-list.js';

// the arcs of his nunchaku are painted in his own strips, so he leaves only the painted burst where a
// blow lands and blue `shadows` of his body where he dashes, rushes or dives, a move's in
// `shadowFrame`, a frame with no arc on it
const BURST = 'bluetigerBlow';

const bursts = Object.fromEntries(
  [...MOVE_ORDER, ...TECHNIQUE_ORDER].map((id) => [id, { burst: BURST }]),
);

export const BLUETIGER_FIGHT_TRAIL = {
  shadowEvery: 3,
  shadowLife: 9,
  dash: { every: 4 },
  moves: {
    ...bursts,
    L5: { shadows: true, shadowFrame: ['rising_dragon', 4], burst: BURST },
    C1: { shadows: true, shadowFrame: ['dash', 2], burst: BURST },
    K3: { shadows: true, shadowFrame: ['crescent_kick', 5], burst: BURST },
    DA: { shadows: true, shadowFrame: ['spin_slash', 4], burst: BURST },
    ADK: { shadows: true, shadowFrame: ['plunge', 1], burst: BURST },
    S1: { shadows: true, shadowFrame: ['dash', 2], burst: BURST },
    AS: { shadows: true, shadowFrame: ['comet_kick', 2], burst: BURST },
  },
};
