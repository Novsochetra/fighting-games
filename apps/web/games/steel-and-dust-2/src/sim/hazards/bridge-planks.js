import { FALLING_PLANKS } from '../../data/lake-hazards.js';
import { floodAt, surfaceAt } from '../../data/missions/floods.js';
import { waterAt } from '../stage/terrain.js';
import { addSplash } from '../summons/splashes.js';

const { width } = FALLING_PLANKS;
const DOWN = new Set(['falling', 'gone']);

// how far into the drop the first boards are in the water, ahead of their middle
const BOARDS = 6;

const inBridge = (plank, other) =>
  plank.place !== undefined &&
  other.place !== undefined &&
  other.x - plank.x === (other.place - plank.place) * width;

export const bridgeOf = (planks, plank) => planks.filter((other) => inBridge(plank, other));

// a bridge comes down from the end the hero came by: a place he jumped over goes with the one he
// lands on, and one still whole goes once the place before it fell by the tick `since`, so none is
// left in the air
export function pulledDown(planks, plank, since = Infinity) {
  return planks.some(
    (other) =>
      inBridge(plank, other) &&
      (other.place > plank.place
        ? other.state !== 'whole'
        : other.place === plank.place - 1 && DOWN.has(other.state) && !(other.fellAt > since)),
  );
}

export function waterRowUnder(terrain, x) {
  return surfaceAt(terrain, x) ?? waterAt(terrain, x)?.level ?? null;
}

export function splashDown(game, plank, { before, now }) {
  const row = waterRowUnder(game.terrain, plank.x);
  if (row === null || before + BOARDS >= row || now + BOARDS < row) {
    return;
  }

  const flood = floodAt(game.terrain, plank.x);
  for (const x of [plank.x - width / 4, plank.x + width / 4]) {
    if (flood) {
      flood.stirs.push({ kind: 'plunge', x: Math.round(x), time: 0 });
    } else {
      addSplash(game, { x, y: row });
    }
  }

  game.io.sfx('splash', false, { x: plank.x });
}
