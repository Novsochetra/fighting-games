// which boards of the deck are lit on each beat, from the middle one out, and how long a beat lasts
const BEATS = [[0], [-1, 0, 1], [-1, 1], []];
const BEAT_TICKS = 16;
// a board's end thins out in whole pixels
const FRAYS = 4;

function lightBoard(painter, { from, to, floor, colors }) {
  for (let x = from; x < to; x++) {
    const inside = Math.min(x - from, to - 1 - x);
    if (inside >= FRAYS || (x + inside) % 2 === 0) {
      painter.use(colors.board).rect(x, floor + 1, 1, 1);
    }

    if (inside >= FRAYS + 2 || (inside >= 2 && x % 2)) {
      painter.use(colors.boardShade).rect(x, floor + 2, 1, 1);
    }
  }
}

// the deck that waits is lit on its own boards (`boards`: the joints between them, from its left end), where a ring laid
// over it would lie there as a slab
export function drawLitBoards(painter, { x, floor, tick, boards, colors }) {
  const middle = Math.floor((boards.length - 1) / 2);
  for (const out of BEATS[Math.floor(tick / BEAT_TICKS) % BEATS.length]) {
    const [left, right] = [boards[middle + out], boards[middle + out + 1]];
    if (right !== undefined && left !== undefined) {
      const from = Math.round(x) + left + 1;
      lightBoard(painter, { from, to: Math.round(x) + right, floor, colors });
    }
  }
}
