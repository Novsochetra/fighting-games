import { groundAt } from '../../../sim/stage/terrain.js';
import { AROUND, CELL, windPath } from './wind-path.js';

// how far past the end of its floor a gust's dust still spills, and how fast it sinks there
const SPILLS = 14;
const LEANS = 2.1;
// a step it rolls over; at a higher one it closes, round, over so many px
const STEP = 5;
const ROUNDS = 14;
// so many cells of floor in a line hold sand enough for a bank of it
const LONG = 30;

const goesOn = (row, next) => row !== null && next !== null && Math.abs(row - next) <= STEP;

function spansOf(path) {
  const spans = [];
  path.forEach((row, i) => {
    if (i && goesOn(path[i - 1], row)) {
      spans[spans.length - 1].to = i + 1;
    } else {
      spans.push({ from: i, to: i + 1 });
    }
  });

  return spans;
}

// a span's end is one only where another floor begins: past the last cell nothing is known, and off a floor it spills, but
// for dust that `tapers`, which is gone by any end of it
const isEnd = (path, i, tapers) => path[i] !== undefined && (Boolean(tapers) || path[i] !== null);

function floorsOf(game, path, tapers) {
  const left = Math.round(game.camera.x) - AROUND * CELL;
  const floors = [];
  for (const { from, to } of spansOf(path)) {
    const isShort = to - from < LONG && from > 0 && to < path.length;
    for (let i = from; i < to; i++) {
      const isDeck = groundAt(game.terrain, left + (i + 0.5) * CELL) > path[i] + STEP;
      floors.push({
        row: path[i],
        isBare: isShort || isDeck,
        from: isEnd(path, from - 1, tapers) ? from * CELL : -Infinity,
        to: isEnd(path, to, tapers) ? to * CELL : Infinity,
      });
    }
  }

  return floors;
}

function closing({ from, to }, along, tapers) {
  const left = Math.min(along - from, to - along);
  if (tapers) {
    return Math.max(0, 1 - left / tapers);
  }

  return left < ROUNDS ? 1 - Math.sqrt(1 - (1 - left / ROUNDS) ** 2) : 0;
}

// what the dust of a gust lies on in a column of the screen: its row, whether little sand lies there (`isBare`, on a short
// ledge or a deck), and how much of its height it has lost where the floor ends at another (`closes`, 0 to 1). Just past
// the end of its last floor it has sunk by so many px (`sinks`) and is seen so far under it (`under`). `tapers`: over so many
// px it thins out before every end of a floor, and none hangs past one
export function floorsUnder(game, side, tapers = 0) {
  const floors = floorsOf(game, windPath(game, side), tapers);
  const floorAt = (x) => {
    const floor = floors[Math.floor(x / CELL) + AROUND];

    return floor?.row === null ? null : (floor ?? null);
  };

  return (x) => {
    const floor = floorAt(x);
    if (floor) {
      return { ...floor, closes: closing(floor, x + AROUND * CELL, tapers), sinks: 0, under: 0 };
    }

    if (tapers) {
      return null;
    }

    for (let past = 1; past <= SPILLS; past++) {
      const near = floorAt(x - past) ?? floorAt(x + past);
      if (near) {
        const sinks = Math.round(past * LEANS);

        return { ...near, closes: 0, sinks, under: Math.round(past / 2) };
      }
    }

    return null;
  };
}
