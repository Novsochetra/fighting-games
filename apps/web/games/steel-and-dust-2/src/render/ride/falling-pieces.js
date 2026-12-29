import { VIEW_HEIGHT } from '../../config.js';
import { trait } from '../scene/ambient/motion.js';

const MARGIN = 30;
const BOARD = { cell: 44, kinds: 4, turns: 8, ticks: 5 };
const STONE = { cell: 22, kinds: 6, turns: 4, ticks: 4 };
// a piece weighs what it weighs: against the heroes it gains or it lags, never the same as they
const PACES = [-3.4, 2.4];
const KEEPS_OFF = 0.7;

// boards and stones that broke away with the floor start under it; those the fall shakes loose come
// later, from over the screen or from under it, as they are quicker or slower than the heroes
export function pieceAt(i, elapsed, { floor, loose }) {
  const wanted = PACES[0] + trait(i, 1) * (PACES[1] - PACES[0]);
  const pace = Math.abs(wanted) < KEEPS_OFF ? Math.sign(wanted || 1) * KEEPS_OFF : wanted;
  const late = i % 3 !== 0;
  const age = elapsed - (late ? 14 + trait(i, 2) * loose : 0);
  if (age < 0) {
    return null;
  }

  const above = pace > 0 ? -MARGIN : VIEW_HEIGHT + MARGIN;
  const y = (late ? above : floor + trait(i, 3) * 26) + pace * age;

  return y < -MARGIN * 1.5 || y > VIEW_HEIGHT + MARGIN * 1.5
    ? null
    : { y, age, lane: trait(i, 4) * 2 - 1 };
}

const turnOf = (i, age, { turns, ticks }) => {
  const turned = Math.floor(age / (ticks + Math.floor(trait(i, 5) * 4)));

  return (((i % 2 ? turned : -turned) % turns) + turns) % turns;
};

// a bout of pieces across `wide` either side of the way down: `first` tells one bout from another
export function drawPieces(context, { sheets, elapsed, floor, middle, bout }) {
  const { first, count, wide, loose } = bout;
  for (let i = first; i < first + count; i++) {
    const piece = pieceAt(i, elapsed, { floor, loose });
    const isBoard = i % 5 < 2;
    const { cell, kinds, ...turning } = isBoard ? BOARD : STONE;
    const sheet = isBoard ? sheets.boards : sheets.stones;
    if (!piece || !sheet?.ready) {
      continue;
    }

    const column = turnOf(i, piece.age, turning);
    const row = Math.floor(trait(i, 6) * kinds);
    const x = Math.round(middle + piece.lane * (wide + piece.age * 0.2) - cell / 2);
    const y = Math.round(piece.y - cell / 2);
    context.drawImage(sheet.image, column * cell, row * cell, cell, cell, x, y, cell, cell);
  }
}
