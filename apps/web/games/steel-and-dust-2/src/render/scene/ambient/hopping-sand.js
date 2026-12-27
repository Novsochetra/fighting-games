import { VIEW_WIDTH } from '../../../config.js';
import { groundAt, waterAt } from '../../../sim/stage/terrain.js';
import { scrollX, trait } from './motion.js';

const SALT = 21500;
const MARGIN = 16;
const CYCLE = VIEW_WIDTH + MARGIN * 2;
// a hop's ticks and its height: the least, and how much more some grains have
const TICKS = [16, 18];
const RISES = [2, 5];
// near its ends a grain skims the floor, and is two pixels long there
const SKIMS = 0.18;
// no grain is seen so near a step, up or down whose face it would have to run
const [BESIDE, STEP] = [4, 3];
// a floor further than this from the walk line is not the one the sand is on
const REACH = 20;

const levels = (terrain, x) => [
  groundAt(terrain, x),
  ...terrain.platforms
    .filter((deck) => x >= deck.x && x <= deck.x + deck.width)
    .map((deck) => deck.y),
];

// the floor nearest the walk line in a column of the road; null over water, by a step and where the walk line is broken
function floorAt(terrain, x, walk) {
  const nearest = (column) =>
    levels(terrain, column).reduce((best, row) =>
      Math.abs(row - walk) < Math.abs(best - walk) ? row : best,
    );
  const row = nearest(x);
  const isStep = [-BESIDE, BESIDE].some((off) => Math.abs(nearest(x + off) - row) > STEP);

  return isStep || waterAt(terrain, x) || Math.abs(row - walk) > REACH ? null : row;
}

// how much of the sand is up: a slow swell with a quicker one on it
const gustAt = (tick) => 0.55 + 0.3 * Math.sin(tick * 0.004) + 0.15 * Math.sin(tick * 0.011 + 1.3);

// where grain `i` is in its hop. Whether it is up at all is settled as it leaves the floor, so none goes out in the air
function hopOf(i, tick) {
  const seed = i + SALT;
  const ticks = TICKS[0] + Math.floor(trait(seed, 1) * TICKS[1]);
  const at = tick + Math.floor(trait(seed, 2) * ticks);
  const share = (at % ticks) / ticks;
  const rise = RISES[0] + trait(seed, 3) * RISES[1];

  return {
    isUp: trait(seed + Math.floor(at / ticks), 4) < gustAt(at - (at % ticks)),
    high: Math.round(4 * rise * share * (1 - share)),
    long: share < SKIMS || share > 1 - SKIMS ? 2 : 1,
  };
}

export function drawHoppingSand(painter, { effect, tick, cameraX, colors, game }) {
  const terrain = game?.terrain ?? { heights: null, platforms: [] };
  for (let i = 0; i < effect.count; i++) {
    const { isUp, high, long } = hopOf(i, tick);
    const speed = effect.wind * (0.6 + trait(i + SALT, 5) * 0.8);
    const drifted = trait(i + SALT, 6) * CYCLE + tick * speed;
    const x = Math.round(scrollX(drifted, { cameraX, drift: effect.drift, margin: MARGIN }));
    const row = isUp ? floorAt(terrain, Math.round(cameraX) + x, effect.walk) : null;
    if (row !== null) {
      painter.use(colors.sandDrift[i % colors.sandDrift.length]).rect(x, row - 1 - high, long, 1);
    }
  }
}
