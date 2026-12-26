import { findLast } from '../../lib/lists.js';
import { pavingOf } from '../bosses/false-naga-places.js';
import { dropsUp, poolSplash, ringAt } from '../bosses/false-naga-water.js';
import { shake } from '../fx/camera-fx.js';
import { SLAB, ownPlatforms, stoneShot } from './false-naga-decks.js';
import { markAfter } from './false-naga-slab.js';

// the freed water lays the same two slabs across the right pool, a step under the paving
const LAID = { wide: 32, down: 8 };
export const SLAB_COUNT = 2;
// a slab on its way back, as [tick, world pixels under its place]: up out of the water, a little over
// its place, down on it, and once more up and down as it settles
const COMES = [
  [0, 34],
  [30, -7],
  [38, -7],
  [45, 0],
  [48, -2],
  [52, 0],
];
const BREAKS_OUT = 12;
const LANDS = 45;
export const SLAB_COMES = 53;

// the slabs come back one after the other, a way to the door
export function setSlab(game, boss, i) {
  const { right, row } = pavingOf(game);
  const x = right + LAID.wide * (i + 0.5);
  const art = boss.pool.slabs?.[i] ?? SLAB;
  const at = { x, y: row + LAID.down };
  ringAt(game, x);
  game.projectiles.push(
    stoneShot(boss, { kind: 'falseNagaSlab', art, comes: true, ...at, place: at, direction: 1 }),
  );
}

export function slabUnder(time) {
  const next = markAfter(COMES, time);
  const [from, under] = COMES[next - 1];
  const [until, underTo] = COMES[next];
  const share = Math.min(1, (time - from) / (until - from));

  return Math.round(under + (underTo - under) * share * (2 - share));
}

// it comes up out of the water end first and is level before it is laid down
const TILTS_UP = [
  [0, 5],
  [16, 3],
  [26, 1],
  [36, 0],
];

export const slabTiltUp = (time) => findLast(TILTS_UP, ([at]) => at <= time)[1];

export function bringSlab(game, slab) {
  const { place, time } = slab;
  slab.y = place.y + slabUnder(time);
  if (time === BREAKS_OUT) {
    poolSplash(game, place.x, { vol: 0.7, scale: 0.8 });
  }

  if (time === LANDS) {
    settle(game, place);
  }

  if (time >= SLAB_COMES - 1) {
    ownPlatforms(game).push({
      x: place.x - LAID.wide / 2,
      y: place.y,
      width: LAID.wide,
      kind: SLAB,
      art: slab.art,
    });
    slab.dead = true;
  }
}

function settle(game, { x, y }) {
  for (const side of [-1, 1]) {
    dropsUp(game, { x: x + side * 13, y: y + 12 }, 0.3);
  }

  shake(game, 2, 8);
  game.io.sfx('falseNagaStone', false, { x });
}
