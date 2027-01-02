import { COLORS } from '../../art/colors.js';
import { DARTS } from '../../data/enemies/prism-hunter-beats.js';
import { DARTS_AT } from '../../data/enemies/prism-hunter-places.js';
import { VIEW_HEIGHT } from '../../config.js';
import { glassChips, stoneChips } from '../bosses/prism-hunter/chips.js';
import { addFloatText } from '../fx/effects.js';
import { floorBelow } from '../stage/terrain.js';
import { addBurst } from '../summons/bursts.js';

const DAMAGE = 11;
const STICKS = 14;
const FLIGHT_TALL = 24;
// by turns a little higher and lower, as they hang
const STEPS = 7;

export const isDart = ({ kind }) => kind === 'hunterDart';

export function hangDart(game, { x, waits, place }) {
  const y = DARTS_AT.top + (place % 2) * STEPS;
  const floor = Math.min(VIEW_HEIGHT, floorBelow(game.terrain, x, y));
  game.projectiles.push({
    ...{ kind: 'hunterDart', side: 'enemy', x, y, from: y, floor, waits, direction: 1, speed: 0 },
    ...{ time: 0, damage: DAMAGE, hitTargets: new Set() },
  });
}

const fallen = ({ time, waits }) => (time - waits) / DARTS.falls;

export const isFalling = (dart) => fallen(dart) > 0 && fallen(dart) <= 1;
export const isStuck = (dart) => fallen(dart) > 1;
export const warnShare = ({ time, waits }) => Math.min(1, time / (waits + DARTS.falls));

export const dartBox = ({ x, y }) => ({
  ...{ x: x - DARTS_AT.half, y: y - FLIGHT_TALL },
  ...{ width: DARTS_AT.half * 2, height: FLIGHT_TALL },
});

export function dropDart(game, dart) {
  const share = Math.min(1, Math.max(0, fallen(dart)));
  dart.y = dart.from + (dart.floor - dart.from) * share ** 1.6;
  if (dart.time === dart.waits + 1) {
    game.io.sfx('hunterDartFalls', false, { x: dart.x });
  }

  if (dart.time === dart.waits + DARTS.falls) {
    addBurst(game, { sprite: 'hunterStab', x: dart.x, y: dart.floor });
    stoneChips(game, { x: dart.x, y: dart.floor, count: 6, spread: 6, up: 2 });
    game.io.sfx('hunterDartLands', false, { x: dart.x });
  }

  dart.dead = dart.dead || dart.time > dart.waits + DARTS.falls + STICKS;
}

export function strikeDart(game, dart) {
  const { x, y } = dart;
  dart.dead = true;
  addBurst(game, { sprite: 'hunterShatter', x, y: y - 10 });
  glassChips(game, { x, y: y - 8, count: 10, spread: 5, up: 2.6 });
  addFloatText(game, { x, y: y - 18, text: 'broken!', color: COLORS.gold });
  game.io.sfx('hunterDartBreaks', false, { x });
}
