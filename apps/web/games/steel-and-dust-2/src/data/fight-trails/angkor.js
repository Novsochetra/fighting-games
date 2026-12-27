import { MOVE_ORDER, TECHNIQUE_ORDER } from '../move-list.js';

// the arcs of his dav are painted in his own strips, so he leaves only the painted burst where a blow
// lands and pale gold `shadows` of his body where he rushes or dives, in `shadowFrame`, a frame with
// no arc on it
const BURST = 'angkorBlow';

const bursts = Object.fromEntries(
  [...MOVE_ORDER, ...TECHNIQUE_ORDER].map((id) => [id, { burst: BURST }]),
);

// each stab's needles leave the middle of his blade, which is low, high, then between; the last ones
// go through two rings
const low = { ahead: 26, up: 13.5 };
const high = { ahead: 21, up: 22 };
const middle = { ahead: 26, up: 19 };
const STABS = {
  sprite: 'angkorNeedles',
  again: 6,
  turns: [low, high, middle, low, high, { ...middle, sprite: 'angkorLance' }],
};

export const ANGKOR_FIGHT_TRAIL = {
  shadowEvery: 3,
  shadowLife: 10,
  dash: { every: 4 },
  moves: {
    ...bursts,
    L5: { shadows: true, shadowFrame: ['rising_dragon', 0], burst: BURST },
    C1: { shadows: true, shadowFrame: ['dav_rush', 1], burst: BURST },
    DA: { shadows: true, shadowFrame: ['dash', 3], burst: BURST },
    ADK: { shadows: true, shadowFrame: ['plunge', 1], burst: BURST },
    S1: { shadows: true, shadowFrame: ['dav_rush', 1], burst: BURST },
    S3: { sweep: STABS },
    AS: { shadows: true, shadowFrame: ['dav_wheel', 0], burst: BURST },
  },
};
