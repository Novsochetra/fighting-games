import { FX_COLORS } from '../../art/fx-colors.js';
import { headInAt, leapAt } from '../../sim/bosses/false-naga-leap.js';
import { isInOpenPool, pavingOf, waterOverIt } from '../../sim/bosses/false-naga-places.js';

// in ticks: the shadow's lead on its head, and the first tick, counted with that lead, that shows it
const AHEAD = 7;
const COMES = 12;
const HALF = 26;
// each row of it: how far down, and how far short of its widest at each end
const ROWS = [
  [0, 7],
  [1, 2],
  [2, 0],
  [3, 5],
];
// on the open pool it is broken up by the ripples: [aside, down, how long]
const RIPPLES = [
  [-20, 1, 9],
  [-9, -1, 13],
  [-6, 3, 8],
  [6, 1, 12],
  [15, -1, 6],
];

function shadeStone(painter, { from, to, y, short }) {
  const ends = { left: from + short, right: to - short };
  if (ends.right > ends.left) {
    painter.rect(ends.left, y, ends.right - ends.left, 1);
  }
}

// what of it lies over the slabs at the paving's ends is on their tops
function topsUnder(game, { left, right }) {
  const paving = pavingOf(game);
  const slabs = game.terrain.platforms.filter(
    (deck) => deck.x < right && deck.x + deck.width > left && deck.x < paving.right,
  );
  const inner = {
    left: Math.max(
      paving.left,
      ...slabs.filter(({ x }) => x < left).map((deck) => deck.x + deck.width),
    ),
    right: Math.min(paving.right, ...slabs.filter(({ x }) => x >= left).map(({ x }) => x)),
  };

  return [
    { ...inner, row: paving.row },
    ...slabs.map(({ x, width, y }) => ({
      left: x,
      right: Math.min(x + width, paving.right),
      row: y,
    })),
  ];
}

function drawOnStones(painter, game, shadow) {
  painter.alpha(0.6).use(FX_COLORS.falseNagaDeep);
  for (const { left, right, row } of topsUnder(game, shadow)) {
    const from = Math.max(shadow.left, left);
    const to = Math.min(shadow.right, right);
    ROWS.forEach(([down, short]) => shadeStone(painter, { from, to, y: row + down, short }));
  }
}

function drawOnPool(painter, game, middle) {
  painter.alpha(0.5).use(FX_COLORS.falseNagaDeep);
  const row = Math.round(waterOverIt(game, middle));
  for (const [aside, down, long] of RIPPLES) {
    painter.rect(middle + aside, row + 2 + down, long, 1);
  }
}

// its shadow runs over the paving ahead of it, and shows where it will be: whole on the stones, in
// their own shade, and in pieces on the water
export function drawLeapShadow(painter, game, { pool, moveTime }) {
  const time = moveTime + AHEAD;
  if (time < COMES || time > headInAt(pool.leap)) {
    return;
  }

  const middle = Math.round(leapAt(game, pool.leap, time).x);
  if (isInOpenPool(game, middle)) {
    drawOnPool(painter, game, middle);
  } else {
    drawOnStones(painter, game, { left: middle - HALF, right: middle + HALF });
  }

  painter.alpha(1);
}
