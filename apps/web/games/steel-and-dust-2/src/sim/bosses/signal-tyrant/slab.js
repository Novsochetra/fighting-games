import { groundAt } from '../../stage/terrain.js';

const PIECES = 12;
// the cracks at its two ends, which would swallow a hero who runs for his life
const CRACK = 9;
// how far down its low end is, in the two pictures of it on its way, and for how long it lies so
const DROPS = [0, 5, 10];
const TIPS_IN = 6;
const LIES_TIPPED = 124;

const isSlab = ({ kind }, slab) => kind === slab.kind;

// the dig from wall to wall, its lower steps too
function pavedOver(terrain, { from, to }, row) {
  const wall = (x, step) => (groundAt(terrain, x) > row ? wall(x + step, step) : x);

  return { from: wall(from, -1), to: wall(to, 1), y: row };
}

// a run's own copy of the slab, and a row of narrow steps nobody sees that carry whoever stands on it while it
// leans. For this fight the dig counts as paved, so no hero's ultimate runs down in it
export function ownSlab(game, { slab: place, dig }) {
  const { terrain } = game;
  const found = terrain.platforms.find((platform) => isSlab(platform, place));
  const slab = { ...found, row: found.y };
  const width = slab.width / PIECES;
  const stepAt = (x, wide) => ({ x, y: slab.y, width: wide, kind: 'slabStep', tread: true });
  const steps = Array.from({ length: PIECES }, (_, i) => stepAt(slab.x + i * width, width));
  const rims = [stepAt(slab.x - CRACK, CRACK), stepAt(slab.x + slab.width, CRACK)];
  const platforms = terrain.platforms.map((platform) => (platform === found ? slab : platform));
  const paved = pavedOver(terrain, dig, slab.row);
  game.terrain = { ...terrain, paved, platforms: [...platforms, ...steps, ...rims] };

  return { slab, steps, time: null, side: 1 };
}

export const isOnSlab = ({ slab }, x) => x > slab.x + 6 && x < slab.x + slab.width - 6;

const leanAt = (time) => {
  if (time === null || time >= LIES_TIPPED) {
    return 0;
  }

  const back = LIES_TIPPED - time;

  return time < TIPS_IN || back < TIPS_IN ? 1 : 2;
};

function lay({ slab, steps, side }, lean) {
  const drop = DROPS[lean];
  slab.y = slab.row + Math.ceil(drop / 2);
  slab.art = lean ? `${slab.kind}${side < 0 ? 'Left' : 'Right'}${lean}` : undefined;
  steps.forEach((step, i) => {
    const along = (i + 0.5) / PIECES - 0.5;
    step.y = slab.row + Math.round(along * side * drop);
  });
}

export function tipSlab(tipping, side) {
  Object.assign(tipping, { time: 0, side });
}

export function turnSlab(tipping) {
  if (tipping.time === null) {
    return;
  }

  tipping.time++;
  const lean = leanAt(tipping.time);
  lay(tipping, lean);
  if (!lean) {
    tipping.time = null;
  }
}
