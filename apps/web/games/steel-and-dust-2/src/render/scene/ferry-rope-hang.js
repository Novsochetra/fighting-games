import { LAKE } from '../../data/boats.js';

// a heavy wet rope between a post ashore and the wheel on the ferry. Over a short stretch it hangs in
// one bow, the deeper the longer it is; from where that bow would reach the water on, each end falls
// off in half of it, as far out as `reach`, and goes under on a slant (its foot `under` the surface),
// the rest of it lying on the bottom
const footOf = ({ from, to, rope, sway }) => {
  const span = to.x - from.x;
  const bow = (from.y + to.y) / 2 + (span * span) / rope.hang + sway;

  return Math.min(bow, LAKE.level + rope.under);
};

// a light one (`slack`) hangs in one even bow from end to end and never comes down to the water
const bowed = ({ from, to, rope, sway }) => ({
  from,
  to,
  sag: rope.slack * Math.sqrt(to.x - from.x) + sway,
});

function bowRow({ from, to, sag }, x) {
  const share = (x - from.x) / (to.x - from.x);

  return Math.round(from.y + (to.y - from.y) * share + 4 * sag * share * (1 - share));
}

export function hangOf(stretch) {
  const { from, to, rope } = stretch;
  if (rope.slack) {
    return bowed(stretch);
  }

  return { from, to, foot: footOf(stretch), reach: Math.min((to.x - from.x) / 2, rope.reach) };
}

const fallFrom = (end, along, { foot, reach }) =>
  foot - (foot - end.y) * Math.max(0, 1 - along / reach) ** 2;

export function hangingRow(hang, x) {
  if (hang.sag !== undefined) {
    return bowRow(hang, x);
  }

  const { from, to } = hang;
  const isNearer = x - from.x < to.x - x;
  const end = isNearer ? from : to;

  return Math.round(fallFrom(end, Math.abs(x - end.x), hang));
}

// the columns it goes under the water at, counted from the end it falls off; none while it hangs clear
export function entriesOf(hang) {
  const { from, to, foot = 0, reach } = hang;
  if (foot <= LAKE.level) {
    return [];
  }

  const along = (end) => reach * (1 - Math.sqrt((foot - LAKE.level) / (foot - end.y)));

  return [
    { end: from, side: 1, x: Math.round(from.x + along(from)) },
    { end: to, side: -1, x: Math.round(to.x - along(to)) },
  ];
}
