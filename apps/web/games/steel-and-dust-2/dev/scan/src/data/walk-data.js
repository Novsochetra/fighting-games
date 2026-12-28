import { VIEW_HEIGHT } from '../../../../src/config.js';
import { heightAt, walkedStretches } from './columns.js';

const isOnLine = ([ax, ay], [bx, by], [cx, cy]) => (bx - ax) * (cy - by) === (cx - bx) * (by - ay);

function addPoint(line, point) {
  if (line.length > 1 && isOnLine(line.at(-2), line.at(-1), point)) {
    line.pop();
  }

  line.push(point);
}

function roadLines(terrain, { from, to }) {
  const lines = [[]];
  let former = null;
  for (let x = from; x < to; x++) {
    const y = heightAt(terrain, x);
    if (y >= VIEW_HEIGHT) {
      lines.push([]);
      former = null;
      continue;
    }

    if (former !== null && Math.abs(y - former) > 1) {
      addPoint(lines.at(-1), [x, former]);
    }

    addPoint(lines.at(-1), [x, y]);
    former = y;
  }

  return lines.filter((line) => line.length > 1);
}

const deckLine = ({ x, y, width }) => [
  [Math.round(x), Math.round(y)],
  [Math.round(x + width), Math.round(y)],
];

export function walkData(mission, terrain) {
  const road = walkedStretches(mission).flatMap((stretch) => roadLines(mission.terrain, stretch));

  return [...road, ...terrain.platforms.map(deckLine)];
}
