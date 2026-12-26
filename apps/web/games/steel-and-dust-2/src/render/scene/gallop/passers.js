import { FIELDS, LANDMARKS } from '../../../data/gallop-fields.js';
import { PASSERS, SANDBAR } from '../../../data/gallop-passers.js';
import { STRANDED } from '../../../data/gallop-run.js';
import { trait } from '../ambient/motion.js';

const SALT = 7300;
// room left clear on both sides of the stranded
const CLEAR = 62;

export const wayStart = ({ run }, raft) => raft.x - run.way;

// where along the way something stands that is `ahead` of the stern as its beat begins; null
// before then
export function spotOf({ run }, { beat, ahead }) {
  const mark = run.marks[beat];

  return mark ? mark.way + ahead : null;
}

const fieldAt = ({ marks }, spot) =>
  marks.reduce(
    (field, mark) => (mark.way <= spot - PASSERS.seen ? mark.field : field),
    marks[0].field,
  );

// nothing grows through the sandbar, or before the stranded or a landmark
function isTaken(gallop, spot) {
  const bar = spotOf(gallop, SANDBAR);
  if (bar !== null && spot > bar - 40 && spot < bar + SANDBAR.width + 10) {
    return true;
  }

  return [...STRANDED, ...LANDMARKS].some((person) => {
    const at = spotOf(gallop, person);

    return at !== null && Math.abs(spot - at) < CLEAR;
  });
}

// the pieces of a field in turn, and in turn again from its other end, so two of a kind never stand
// side by side
function kindAt(kinds, step) {
  const i = step % kinds.length;
  const back = Math.floor(step / kinds.length) % 2;

  return kinds[back ? (kinds.length - i) % kinds.length : i];
}

function passerAt(gallop, step) {
  const spot = step * PASSERS.every + trait(SALT + step, 0) * PASSERS.loose;
  const field = fieldAt(gallop.run, spot);
  const thick = PASSERS.thick[field] ?? 1;

  return Array.from({ length: thick }, (_, i) => {
    const kind = kindAt(FIELDS[field], step * thick + i);
    const [far, near] = PASSERS.rows;
    const y = Math.round(far + trait(SALT + step, 4 + i) * (near - far));

    return (
      kind && {
        name: kind[0],
        spot: spot + (i * PASSERS.every) / 2,
        water: y,
        sunk: kind[1],
        feet: kind[2],
      }
    );
  }).filter(Boolean);
}

const landmarksOf = (gallop) =>
  LANDMARKS.map(({ name, sunk, feet, ...mark }) => {
    const spot = spotOf(gallop, mark);

    return spot !== null && { name, spot, water: PASSERS.rows[0], sunk, feet };
  }).filter(Boolean);

export function passersIn(gallop, raft, { from, to }) {
  const start = wayStart(gallop, raft);
  const [near, far] = PASSERS.banks;
  const least = Math.max(from, gallop.lake.from + near) - start;
  const most = Math.min(to, gallop.lake.to - far) - start;
  const standing = landmarksOf(gallop);
  for (let i = Math.floor(least / PASSERS.every); i <= most / PASSERS.every; i++) {
    standing.push(...passerAt(gallop, i).filter(({ spot }) => !isTaken(gallop, spot)));
  }

  return standing
    .filter(({ spot }) => spot >= least && spot <= most)
    .map(({ spot, ...passer }) => ({ ...passer, x: Math.round(start + spot) }))
    .sort((first, second) => first.water - second.water);
}
