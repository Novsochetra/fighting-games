import { KRUT_FRAMES } from './krut/calm-frames.js';

// the ticks his frames of yielding begin on: struck, he steadies himself, lets the club's head sink
// under his hands and bows
const BOW_AT = [0, 10, 22, 34, 48, 56, 64, 112];
const BOWED = 6;
const WALK_TICKS = 10;
// when the water breaks over him again, beside the pedestal
export const BREAKS_AT = 10;
// up out of it, one foot on the pedestal and then the other: the tick, how far his soles still are
// under its cap, and how far to its side he is
const CLIMB = [
  [0, 136, -32],
  [BREAKS_AT, 136, -32],
  [46, 72, -32],
  [58, 72, -32],
  [74, 34, -14],
  [82, 34, -14],
  [102, 0, 0],
];
const STEPS_AT = [58, 82];
// he climbs in gold light, as he is smaller there than the giant who went under; on the cap it runs
// off him, down to his feet
const COOLS_AT = 116;
const CLIMB_FRAMES = [0, 58, 82, 108, COOLS_AT, 121, 126, 131, 136];
export const CLIMB_TICKS = 156;
const STONE_FRAMES = 12;
const STONE_TICKS = 6;
export const STONE_LASTS = STONE_FRAMES * STONE_TICKS;

const smooth = (share) => share * share * (3 - 2 * share);

const stepOf = (marks, time) => marks.filter((at) => at <= time).length - 1;

export function climbAt(time) {
  const next = CLIMB.findIndex(([at]) => at > time);
  if (next < 0) {
    return { under: 0, aside: 0, steps: false };
  }

  const [from, to] = [CLIMB[next - 1], CLIMB[next]];
  const share = smooth((time - from[0]) / (to[0] - from[0]));

  return {
    under: Math.round(from[1] + (to[1] - from[1]) * share),
    aside: Math.round(from[2] + (to[2] - from[2]) * share),
    steps: STEPS_AT.includes(time),
  };
}

export const isInGold = ({ phase, time }) => phase === 'climb' && time < COOLS_AT;

const FRAMES = {
  bow: ({ time }) => ['yield', stepOf(BOW_AT, time)],
  wade: ({ time }) => ['walk', Math.floor(time / WALK_TICKS) % 8],
  sink: () => ['yield', BOWED],
  climb: ({ time }) => ['climb', stepOf(CLIMB_FRAMES, time)],
  stone: ({ time }) => ['stone', Math.min(STONE_FRAMES - 1, Math.floor(time / STONE_TICKS))],
  rest: () => ['stone', STONE_FRAMES - 1],
};

const OWN_FRAMES = { krut: KRUT_FRAMES };

export const yieldingFrame = (yielding) =>
  (OWN_FRAMES[yielding.ends] ?? FRAMES)[yielding.phase](yielding);

const ACROSS = new Set(['climb', 'stone', 'rest']);

// across the flood he is drawn as small as the twin beside the door, his soles on the pedestal's
// cap, turned to that twin; null while he is still at the causeway
export function acrossFlood({ phase, time }, { x, row, foot }) {
  if (!ACROSS.has(phase)) {
    return null;
  }

  const { under, aside } = climbAt(phase === 'climb' ? time : Infinity);

  return { x: x + aside, y: row + under, facing: 1, line: under > 0 ? foot : null };
}
