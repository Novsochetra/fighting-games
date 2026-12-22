const INSET = 0.1;
const BEAT_TICKS = 8;
// how a fleck slips back and breaks on each beat: px toward the stern, px shorter
const BEATS = [
  [0, 0],
  [1, 2],
  [3, 1],
];
// a hull's flecks on silt, never a ruled line: [how far from the bow, how long, rows down], the longest
// at the bow, a few more and fainter toward the stern; no two boats alongside share a set
const FLECKS = [
  [
    [0, 16, 0],
    [0.24, 6, 1],
    [0.47, 9, 0],
    [0.8, 4, 1],
  ],
  [
    [0.02, 12, 1],
    [0.17, 9, 0],
    [0.58, 5, 1],
  ],
  [
    [0, 19, 0],
    [0.39, 5, 1],
    [0.63, 7, 0],
    [0.88, 3, 0],
  ],
];

const setOf = ({ berth = 0, side = 0, kind }) => FLECKS[(berth + side + kind.length) % 3];

export function flecksOf({ boat, place, width, tick, waterline }) {
  const hull = Math.round(width * (1 - INSET * 2));
  const left = place.x + Math.round(width * INSET);

  return setOf(boat).map(([share, long, down], i) => {
    const [slip, broken] = BEATS[(Math.floor(tick / BEAT_TICKS) + i) % BEATS.length];
    const back = Math.round(share * hull) + slip;
    const across = Math.max(2, long - broken);

    return {
      x: place.turned ? left + back : left + hull - back - across,
      y: waterline - 1 + down,
      width: across,
      share,
    };
  });
}

export function drawFlecks(painter, { foam, ...hull }) {
  painter.use(foam);
  for (const { x, y, width, share } of flecksOf(hull)) {
    painter.alpha(0.9 - share * 0.45).rect(x, y, width, 1);
    painter.alpha(0.5 - share * 0.3).rect(x + 2, y + 1, Math.max(1, width - 5), 1);
  }

  painter.alpha(1);
}

const CHURNS = 13;
const BUBBLES = 9;
const BUBBLE_TICKS = 15;

export function drawFounderFoam(painter, { place, width, tick, foam, waterline }) {
  painter.use(foam);
  for (let i = 0; i < CHURNS; i++) {
    const beat = (Math.floor(tick / 7) + i * 5) % 6;
    const long = 4 + ((i * 7) % 11) - beat;
    const x = place.x - 5 + Math.round(((i + ((i * 0.37) % 1)) / CHURNS) * (width + 6));
    painter.alpha(0.85 - beat * 0.1).rect(x + beat, waterline - 1 + (i % 3), Math.max(2, long), 1);
  }

  for (let i = 0; i < BUBBLES; i++) {
    const age = (tick + i * 11) % BUBBLE_TICKS;
    const x = place.x + Math.round((0.12 + ((i * 0.29) % 0.76)) * width);
    painter
      .alpha(0.8 * (1 - age / BUBBLE_TICKS))
      .rect(x + (age >> 3), waterline - 1 - (age >> 2), 1, 1);
  }

  painter.alpha(1);
}
