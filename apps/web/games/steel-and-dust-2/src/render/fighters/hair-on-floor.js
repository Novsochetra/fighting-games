import { ENEMY_ATLAS } from '../../data/enemies/atlas/index.js';
import { ENEMY_SPRITES } from '../../data/enemies/enemy-sprites.js';
import { enemySpriteFrame } from '../../sim/enemy-animation.js';
import { PIXEL } from '../fx/fine-pixels.js';

const FAR = 400;
// where her hair comes down to the floor it ends in a few locks, one beside the other: how wide each is above
// that, over how many rows it runs out to a point, how far that point is bent along the stone, away from her, and
// how many rows short of it the lock is
const LOCKS = [
  { wide: 14, deep: 13, bends: 6, ends: 0 },
  { wide: 9, deep: 10, bends: 4, ends: 2 },
  { wide: 17, deep: 14, bends: 8, ends: 0 },
  { wide: 11, deep: 12, bends: 5, ends: 1 },
  { wide: 8, deep: 10, bends: 4, ends: 3 },
  { wide: 15, deep: 14, bends: 7, ends: 0 },
];
const ROUND = LOCKS.reduce((sum, { wide }) => sum + wide, 0);
const ROUNDS = 3;
const LONGEST = Math.max(...LOCKS.map(({ deep, ends }) => deep + ends));
// her chin under the middle of her face, in world pixels: no floor cuts into her above it
const CHIN = 14;
// a lock keeps its width for the most of its way
const TAPERS = 0.75;
const LINE = 2 * PIXEL;

export function inside(context, rects, draw) {
  context.save();
  context.beginPath();
  rects.forEach(({ left, top, width, height }) => context.rect(left, top, width, height));
  context.clip();
  draw();
  context.restore();
}

function rowOf({ wide, deep, bends }, { left, side }, row) {
  const down = (row + 0.5) / deep;
  const width = Math.max(1, Math.round(wide * (1 - down) ** TAPERS));
  const middle = left + wide / 2 + side * bends * down * down;

  return { left: Math.round(middle - width / 2), width };
}

// every lock of them, from the one farthest to the left of `x`: where it is still whole, and its rows from there
export function locksAt(x, under) {
  let left = Math.round(x) - (ROUND * ROUNDS) / 2;

  return Array.from({ length: LOCKS.length * ROUNDS }, (_, i) => {
    const lock = LOCKS[i % LOCKS.length];
    const side = left + lock.wide / 2 < x ? -1 : 1;
    const top = under - lock.ends - lock.deep;
    const whole = { left, top: top - FAR, width: lock.wide, height: FAR };
    const rows = Array.from({ length: lock.deep }, (_row, row) => ({
      ...rowOf(lock, { left, side }, row),
      ...{ top: top + row, height: 1 },
    }));
    left += lock.wide;

    return { whole, rows };
  });
}

// the outline of a lock down to its point: as wide as the next row of it is bent, so it never breaks
function edgesOf({ rows }) {
  return rows.flatMap((row, i) => {
    const next = rows[i + 1] ?? { left: row.left, width: 0 };
    const [right, nextRight] = [row, next].map(({ left, width }) => left + width);
    const near = Math.min(row.width, Math.max(LINE, next.left - row.left));
    const far = Math.min(row.width, Math.max(LINE, right - nextRight));

    return [
      { ...row, width: near },
      { ...row, left: right - far, width: far },
    ];
  });
}

function hangsTo(fighter) {
  const [strip, index] = enemySpriteFrame(fighter);
  const { strips, feetY } = ENEMY_SPRITES[fighter.def.sprite];
  const [, , , height, , top] = ENEMY_ATLAS[fighter.def.sprite][strips[strip].row][index];

  return (top + height - feetY) * fighter.scale * PIXEL;
}

// the hair of one who floats is longer than she is high: the locks it ends in on the floor, none while it hangs free
function locksOnFloor({ fighter, ground }) {
  if (!fighter.def.floats || ground === undefined || fighter.y + hangsTo(fighter) <= ground) {
    return null;
  }

  const under = Math.max(Math.round(ground) + 1, Math.round(fighter.y) + CHIN + LONGEST);

  return locksAt(fighter.x, under);
}

export function drawHairOnFloor(painter, options, draw) {
  const locks = locksOnFloor(options);
  if (locks) {
    const rects = locks.flatMap(({ whole, rows }) => [whole, ...rows]);
    inside(painter.context, rects, draw);
  } else {
    draw();
  }
}

// the dark line of her hair closed round the point of each lock; `draw` draws all of her in it
export function drawLockEdges(painter, options, draw) {
  const locks = locksOnFloor(options);
  if (locks) {
    inside(painter.context, locks.flatMap(edgesOf), draw);
  }
}
