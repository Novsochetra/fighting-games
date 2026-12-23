import { LAKE } from '../../data/boats.js';

// the scraps of red cloth the raiders tied on their rope, in px from its near post, each in its own
// pictures of the wind: the columns of each row that are cloth, from the knot down
const RAGS = [92, 236, 318, 470, 596, 684];
const FLUTTER = [
  [
    [0, 2],
    [0, 3],
    [1, 4],
    [1, 4],
    [2, 3],
    [2, 2],
  ],
  [
    [0, 2],
    [0, 3],
    [0, 4],
    [1, 3],
    [1, 3],
    [1, 2],
  ],
  [
    [0, 2],
    [1, 3],
    [1, 4],
    [2, 4],
    [3, 3],
    [3, 2],
  ],
];
const FLUTTER_TICKS = 9;
// a drop gathers on the rope at its lowest and falls to the water, one at a time
const DRIP = { every: 96, hangs: 40, pull: 0.07 };
// clear of a post or of the wheel a rag rides over
const CLEAR = 14;

function drawRag(painter, { x, y, tick, inks }) {
  const rows = FLUTTER[Math.floor((tick + x * 5) / FLUTTER_TICKS) % FLUTTER.length];
  rows.forEach(([from, width], row) => {
    painter.use(inks.rag[row < 1 ? 0 : 1 + (row >> 2)]).rect(x + from, y + 1 + row, width, 1);
  });
}

function drawDrip(painter, { from, to, rowAt, tick, inks }) {
  const middle = Math.round((from.x + to.x) / 2);
  const age = (tick + from.x) % DRIP.every;
  const fallen = Math.max(0, age - DRIP.hangs);
  const row = rowAt(middle) + 2 + Math.round((DRIP.pull * fallen * fallen) / 2);

  painter.use(inks.drip);
  if (row < LAKE.surface) {
    painter.rect(middle, row, 1, fallen ? 2 : 1);
  } else if (row < LAKE.surface + 14) {
    painter.rect(middle - 2, LAKE.surface, 2, 1).rect(middle + 1, LAKE.surface, 2, 1);
  }
}

// what hangs on one stretch of the rope: `rowAt` is the row it lies on in each column
export function drawRopeRags(painter, { near, from, to, rowAt, tick, inks }) {
  for (const x of RAGS.map((at) => near + at)) {
    if (x > from.x + CLEAR && x < to.x - CLEAR) {
      drawRag(painter, { x, y: rowAt(x), tick, inks });
    }
  }

  if (to.x - from.x > CLEAR * 4) {
    drawDrip(painter, { from, to, rowAt, tick, inks });
  }
}
