import { CAGE_AT } from '../../../data/enemies/prism-hunter-places.js';
import { inside } from './duel.js';

const EDGE = 10;
// how far from a hero the next gap is: far enough to have to walk, and near enough to get there in time
const WALKS = [38, 72];
const REACHED = 2;

function gapFor(duel, { x, last, pick }) {
  const far = WALKS[0] + (WALKS[1] - WALKS[0]) * pick();
  const spots = [x - far, x + far]
    .map((spot) => inside(duel, spot, CAGE_AT.gap + EDGE))
    .sort(() => pick() - 0.5);
  const isNew = (spot) => last.every((gap) => Math.abs(gap - spot) > CAGE_AT.gap / REACHED);
  const isWalk = (spot) => Math.abs(spot - x) >= WALKS[0] / REACHED;

  return spots.find((spot) => isNew(spot) && isWalk(spot)) ?? spots.find(isWalk) ?? spots[0];
}

export function rowOfBars(duel, { heroes, last = [], pick = Math.random }) {
  const gaps = heroes.map(({ x }) => gapFor(duel, { x, last, pick }));
  const count = Math.floor((duel.right - duel.left - EDGE * 2) / CAGE_AT.apart) + 1;
  const first = duel.middle - ((count - 1) * CAGE_AT.apart) / 2;
  const isShut = (x) => gaps.every((gap) => Math.abs(x - gap) >= CAGE_AT.gap);

  return {
    gaps,
    bars: Array.from({ length: count }, (_, i) => first + i * CAGE_AT.apart).filter(isShut),
  };
}
