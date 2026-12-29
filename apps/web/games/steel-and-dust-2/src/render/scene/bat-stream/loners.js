import { VIEW_WIDTH } from '../../../config.js';
import { drawCell } from './stream-art.js';

const LOOSE_BEATS = 6;
// wings up, down to level and up again
const GREAT_BEAT = [0, 1, 2, 3, 4, 4, 3, 2, 1];
const PAST = 80;

// the bats that fly alone, each written [ticks after the start of its part, the row of `bats-loose`, how
// high, px a tick]: a few before the stream, and the last ones after it
const FIRST = [
  [2, 2, 40, 2.6],
  [8, 1, 74, 3.6],
  [20, 0, 52, 4.4],
  [30, 2, 24, 2.8],
  [34, 1, 108, 3.9],
  [44, 0, 92, 5],
  [50, 1, 38, 4.2],
  [58, 0, 128, 5.4],
];
const LAST = [
  [4, 0, 70, 4.6],
  [16, 1, 44, 3.7],
  [28, 0, 116, 4.8],
  [38, 1, 90, 3.8],
  [46, 2, 30, 2.8],
  [54, 0, 56, 5],
];

// the great ones cross one after another along the top of the picture and its foot, as if between the
// viewer and the fight, and leave the height the fighters stand at free
const GREAT_EVERY = 58;
const GREAT_ROWS = [58, 206, 44, 70, 200, 52];

const shuffled = (index, seed) => ((index * 7 + seed * 5) % 11) / 11;

function flightOf([starts, row, y, speed], { ticks, seed, index }) {
  const gone = ticks - starts - Math.round(shuffled(index, seed) * 8);
  const x = Math.round(VIEW_WIDTH + 6 - gone * speed);
  const wave = Math.sin(gone * 0.11 + index * 1.7) * 5 + Math.sin(gone * 0.05 + seed) * 4;
  const beat = Math.floor((gone + index * 5) / 3) % LOOSE_BEATS;

  return { gone, row, x, y: Math.round(y + (shuffled(index, seed + 3) - 0.5) * 22 + wave), beat };
}

export function looseBats(part, { ticks, seed }) {
  const list = part === 'first' ? FIRST : LAST;

  return list
    .map((bat, index) => flightOf(bat, { ticks, seed, index }))
    .filter(({ gone, x }) => gone >= 0 && x > -PAST);
}

export function greatBats({ since, end, seed }) {
  const bats = [];
  const last = Math.floor(since / GREAT_EVERY);
  for (let i = Math.max(0, last - 3); i <= last; i++) {
    const starts = i * GREAT_EVERY + Math.round(shuffled(i, seed) * 14);
    const gone = since - starts;
    const speed = 8.5 + shuffled(i, seed + 2) * 3;
    const x = Math.round(VIEW_WIDTH + 8 - gone * speed);
    if (gone >= 0 && starts < end - 30 && x > -PAST) {
      const y = GREAT_ROWS[(i + seed) % GREAT_ROWS.length] - Math.round(gone * 0.25);
      bats.push({ x, y, frame: GREAT_BEAT[Math.floor((since + i * 4) / 2) % GREAT_BEAT.length] });
    }
  }

  return bats;
}

export function drawLoose(context, art, { bats, x = 0 }) {
  const { sheet, cell, nose } = art.spec.loose;
  for (const bat of bats) {
    const spot = { x: x + bat.x - nose[0], y: bat.y - nose[1] };
    drawCell(context, art.sheets[sheet], { cell, column: bat.beat, row: bat.row, ...spot });
  }
}

export function drawGreat(context, art, bats) {
  const { sheet, cell, nose } = art.spec.great;
  for (const bat of bats) {
    const spot = { x: bat.x - nose[0], y: bat.y - nose[1] };
    drawCell(context, art.sheets[sheet], { cell, column: bat.frame, ...spot });
  }
}
