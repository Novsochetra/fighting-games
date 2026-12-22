import { lastOf } from '../../../lib/lists.js';
import { tileHash } from '../../tiles/tile-cells.js';

const CELL = 4;
// how far a cell's own turn may lie behind its neighbours', and the last of its way it is seen through
const RAGGED = 22;
const THIN = 12;
// water runs into a hole down a slope, so past the hole itself (`HOLE` either side) the rock is bare
// first at its water line: so many px along for each one down
const SLOPE = 3;
const HOLE = 60;

function awayFrom(from, across, y) {
  const slope = 1 + (SLOPE - 1) * Math.min(1, Math.max(0, across / HOLE - 1));

  return across + Math.max(0, y - from.y) * slope;
}

// how far rock laid before the water (`opens`: from a column of the zone and a row, so many px a tick)
// has come out since the floor gave way under the heroes; nothing of it before that
export function openedBy({ opens }, game) {
  const ride = game?.stage?.exit;

  return ride?.phase === 'ride' ? Math.max(0, ride.time - ride.brace) * opens.speed : 0;
}

// what shows only while a floor braces under the heroes before it gives (`braces`): the water going
// round over it, more and more of it
export function bracingShare({ braces }, game) {
  if (!braces) {
    return 1;
  }

  const ride = game?.stage?.exit;

  return ride?.phase === 'ride' && ride.time <= ride.brace ? ride.time / ride.brace : 0;
}

export function cellShare({ x, y }, { from, reach }) {
  const away = awayFrom(from, Math.abs(x - from.x), y) + (tileHash(x, y) % RAGGED);

  return Math.max(0, Math.min(1, (reach - away) / THIN));
}

const isWhole = ({ image, box, from, reach }) => {
  const across = Math.max(Math.abs(from.x - box.x), Math.abs(box.x + image.width - from.x));

  return reach > awayFrom(from, across, box.y + image.height) + RAGGED + THIN;
};

// one row's cells from left to right, those wholly out side by side as one, so a frame costs few blits
function rowRuns(image, { top, from, reach }) {
  const runs = [];
  for (let left = 0; left < image.width; left += CELL) {
    const share = cellShare({ x: left + CELL / 2, y: top + CELL / 2 }, { from, reach });
    const last = lastOf(runs);
    if (share === 1 && last?.share === 1 && last.right === left) {
      last.right = left + CELL;
    } else if (share > 0) {
      runs.push({ left, right: left + CELL, share });
    }
  }

  return runs;
}

// the picture cell by cell outward from where the floor gave, its edge broken and thin, never a
// window with four straight sides
export function drawOpening(context, { image, box, from, reach }) {
  if (isWhole({ image, box, from, reach })) {
    context.drawImage(image, box.x, box.y);

    return;
  }

  const near = { x: from.x - box.x, y: from.y - box.y };
  context.save();
  for (let top = 0; top < image.height; top += CELL) {
    const height = Math.min(CELL, image.height - top);
    for (const { left, right, share } of rowRuns(image, { top, from: near, reach })) {
      const width = Math.min(right, image.width) - left;
      const [x, y] = [box.x + left, box.y + top];
      context.globalAlpha = share;
      context.drawImage(image, left, top, width, height, x, y, width, height);
    }
  }

  context.restore();
}
