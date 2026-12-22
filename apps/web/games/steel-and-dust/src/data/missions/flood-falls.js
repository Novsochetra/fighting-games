import { smoothstep } from '../../lib/math.js';

// a water that stands at least this many px over the next one does not slide down to it: it goes in
// `count` short falls, each a smooth tongue into a trough and a wave that stands at its foot
export const FALLS = { count: 3, least: 12 };

// one fall: how far along it is, and how much of its drop is behind it there
const TONGUE = { at: 0.36, down: 0 };
const TROUGH = { at: 0.66, down: 1.18 };
const CREST = { at: 0.82, down: 0.7 };
const TAIL = { at: 1, down: 1 };
const SHAPE = [{ at: 0, down: 0 }, TONGUE, TROUGH, CREST, TAIL];

function downOne(along) {
  const next = Math.max(
    1,
    SHAPE.findIndex(({ at }) => at >= along),
  );
  const [from, to] = [SHAPE[next - 1], SHAPE[next]];

  return from.down + (to.down - from.down) * smoothstep((along - from.at) / (to.at - from.at));
}

// how much of the whole drop is behind the water `along` its way down, 0 to 1
export function fallenAt(along) {
  const fall = Math.min(FALLS.count - 1, Math.floor(along * FALLS.count));

  return (fall + downOne(along * FALLS.count - fall)) / FALLS.count;
}

export const CRESTS = Array.from(
  { length: FALLS.count },
  (_, fall) => (fall + CREST.at) / FALLS.count,
);

export const inFalls = (first, second) => Math.abs(first - second) >= FALLS.least;
