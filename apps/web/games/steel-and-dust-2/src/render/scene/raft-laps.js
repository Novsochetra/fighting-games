import { RAFT_COLORS } from '../../art/lake-colors.js';
import { trait } from './ambient/motion.js';

const { pale, ring, gold } = RAFT_COLORS;
// the water it laps on is cut in cells this wide; a lap lies in under half of them, for so many ticks
const CELL = 9;
const LASTS = 70;
const LAPPED = 0.42;
// its hull is rounded up out of the water at either end
const INSET = 10;

function lapIn(cell, tick) {
  const age = tick / LASTS + trait(cell, 1);
  const own = cell * 31 + Math.floor(age);
  if (trait(own, 2) > LAPPED) {
    return null;
  }

  const isOpen = age % 1 > 0.15 && age % 1 < 0.85;
  const width = 2 + Math.floor(trait(own, 3) * 7);

  return {
    x: cell * CELL + Math.floor(trait(own, 4) * 4),
    width: isOpen ? width : Math.ceil(width / 2),
    light: trait(own, 5) < 0.4 ? gold : pale,
  };
}

// water laps a hull hauled along by hand here and there: an even row of dashes, like the froth of a boat with an
// engine, reads on it as a seam. The laps keep their place on the water, and the hull slides by them
export function drawRaftLaps(painter, { place, waterline, tick }) {
  const [from, to] = [place.x + INSET, place.x + place.width - INSET];
  for (let cell = Math.floor(from / CELL); cell * CELL < to; cell++) {
    const lap = lapIn(cell, tick);
    if (lap && lap.x >= from && lap.x + lap.width <= to) {
      painter.use(lap.light).rect(lap.x, waterline + 1, lap.width, 1);
      painter.use(ring).rect(lap.x + 2, waterline + 2, lap.width, 1);
    }
  }
}
