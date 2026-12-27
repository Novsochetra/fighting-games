import { GROUND_Y, VIEW_WIDTH } from '../../../config.js';
import { currentZone } from '../../../sim/stage/mission.js';
import { groundAt } from '../../../sim/stage/terrain.js';
import { isCalmAt } from '../../../sim/stage/wind.js';

export const CELL = 4;
// so many cells to either side are evened out, so what flies goes up and down a step in a line
export const AROUND = 8;

// where something that has blown so far is on the screen, from the side the wind comes from
export const blownTo = (far, side) => (side > 0 ? far : VIEW_WIDTH - far);

const over =
  (x) =>
  ({ x: from, width }) =>
    x >= from && x <= from + width;

// a stone that came down through a roof lies out of the wind, in the hole it fell through
const isOpen = ({ kind }) => kind !== 'fallenBlock';

// the row a gust blows along at a spot of the road: the ground, or where it blows only over a height
// (`above`) the lowest footing up there, a roof or a bridge as well; null where it pushes nobody
function windRow(game, x, side) {
  const above = currentZone(game)?.wind?.above;
  const ground = groundAt(game.terrain, x);
  const decks = above === undefined ? [] : game.terrain.platforms.filter(over(x)).filter(isOpen);
  const lowest = GROUND_Y - (above ?? -Infinity);
  const rows = [ground, ...decks.map(({ y }) => y)].filter((y) => y <= lowest);
  const row = rows.length ? Math.max(...rows) : null;

  return row === null || isCalmAt(game, { x, y: row }, side) ? null : row;
}

// the gust's way across the screen, a row for each cell of it and a few beyond its left end
export function windPath(game, side) {
  const from = Math.round(game.camera.x) - AROUND * CELL;
  const count = Math.ceil(VIEW_WIDTH / CELL) + 2 * AROUND + 1;

  return Array.from({ length: count }, (_, i) => windRow(game, from + (i + 0.5) * CELL, side));
}

// at a spot on the screen: the row, and how much of the dust is there (`share`), which thins out where
// the wind's ground ends; `around`: over how many cells to either side it is evened out
export function pathAt(path, x, around = AROUND) {
  const cell = Math.floor(x / CELL) + AROUND;
  const near = path.slice(Math.max(0, cell - around), Math.max(0, cell + around + 1));
  const rows = near.filter((row) => row !== null);
  if (!rows.length) {
    return { row: GROUND_Y, share: 0 };
  }

  const row = Math.round(rows.reduce((sum, each) => sum + each, 0) / rows.length);

  return { row, share: rows.length / near.length };
}
