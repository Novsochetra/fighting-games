import { trait } from '../ambient/motion.js';

const LIKENESS_ROWS = 10;
const RING_ENDS = 17;

// one dash on a pool's water, cut to the pool; `pool`: its ends on the screen and the row its water begins on. The
// water's `colors` are what stirs it shows (`WADE_COLORS`, or a zone's own `wade`)
export function dash({ context, pool }, { x, row, width, color }) {
  const left = Math.max(pool.left, Math.round(x));
  const right = Math.min(pool.right, Math.round(x + width));
  if (right > left) {
    context.fillStyle = color;
    context.fillRect(left, pool.row + row, right - left, 1);
  }
}

export function drawLikeness(water, { x, wide, tick }) {
  const color = water.colors.likeness;

  for (let row = 1; row <= LIKENESS_ROWS; row++) {
    const lap = Math.floor(tick / 9 + row * 1.7);
    if (trait(lap * 13 + row, 5) > 0.12 + row * 0.06) {
      const shift = Math.round(Math.sin(tick * 0.05 + row * 1.4) * (1 + row * 0.12));
      const width = wide - Math.floor(row / 3);
      dash(water, { x: x - width / 2 + shift, row, width, color });
    }
  }
}

// `age` in steps of a gait
export function drawRing(water, { x, wide, age }) {
  if (age > RING_ENDS) {
    return;
  }

  const { foam, pale, ring, gold } = water.colors;
  const reach = Math.round(wide / 2 + 1 + age * 0.9);
  const deep = 1 + Math.round(age * 0.22);
  const side = Math.max(2, Math.round(reach * 0.34));
  const near = age < 6 ? pale : ring;

  dash(water, { x: x - reach, row: Math.max(0, deep - 1), width: side, color: near });
  dash(water, { x: x + reach - side, row: Math.max(0, deep - 1), width: side, color: gold });
  if (age < 12) {
    dash(water, { x: x - reach + side, row: deep, width: reach - side - 1, color: near });
    dash(water, { x: x + 1, row: deep, width: reach - side - 1, color: age < 6 ? foam : near });
  }
}

export function drawTread(water, { x, wide, age }) {
  if (age >= 3) {
    return;
  }

  const { foam, pale } = water.colors;
  const high = age < 1.5 ? 2 : 1;
  for (const [side, out] of [
    [-1, 1],
    [1, 0],
  ]) {
    const at = x + side * (wide / 2 + 1 + age) - out;
    dash(water, { x: at, row: -high, width: 1, color: foam });
    dash(water, { x: at + side, row: -high - 2, width: 1, color: pale });
  }

  dash(water, { x: x - wide / 2 - 2, row: 0, width: wide + 4, color: foam });
}

// `way`: 1 to the right, -1 to the left
export function drawPush(water, { x, wide, way = 1 }) {
  const { foam, pale } = water.colors;
  const lay = (ahead, { row, width, color }) =>
    dash(water, { x: way > 0 ? x + ahead : x - ahead - width, row, width, color });

  lay(wide / 2 - 1, { row: 0, width: 4, color: foam });
  lay(wide / 2, { row: -1, width: 2, color: pale });
  lay(-wide / 2 - 7, { row: 1, width: 6, color: pale });
}

export function drawWake(water, { x, tick }) {
  const { ring, gold } = water.colors;

  for (let i = 0; i < 9; i++) {
    const back = 6 + i * 9 + ((tick >> 3) % 9);
    const row = 1 + Math.floor(back / 13) + (i % 2) * 3;
    const width = Math.max(2, 13 - Math.floor(back / 9) - (i % 3));
    dash(water, { x: x - back - width, row, width, color: i % 4 === 3 ? gold : ring });
  }
}
