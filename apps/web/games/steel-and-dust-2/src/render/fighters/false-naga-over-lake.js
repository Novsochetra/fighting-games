import { VIEW_HEIGHT } from '../../config.js';
import { ENEMY_SPRITES } from '../../data/enemies/enemy-sprites.js';
import { isInOpenPool, pavingOf, waterLines } from '../../sim/bosses/false-naga-places.js';
import { enemyAnimation } from '../../sim/enemy-animation.js';
import { clipped } from './false-naga-waters.js';

const SIDES = 100;
// behind the paving the stones hide it from this far under the paving's top
export const STONES = 10;
const PEDESTAL = 16;
// where the blade of its tail lies, so far behind it (`from`, `to`) and so `high` over the paving; its
// `tip` stands over the row its drawings hang at, and less than `least` of it over the paving is a splinter
const BLADE = { from: 31, to: 56, high: 26, tip: 20, least: 12 };

export const isInOpen = (game, { x, pool }) => isInOpenPool(game, x) || Boolean(pool.leap);

// behind the paving its coil is out of sight, and what of it reaches past its end is in the open
export function clipOverPaving(painter, game, { x, isOpen, stones = STONES }, draw) {
  if (isOpen) {
    draw();

    return;
  }

  const { right, row } = pavingOf(game);
  const over = (context) => {
    context.rect(x - SIDES, 0, right - x + SIDES, row + stones);
    context.rect(right, 0, SIDES, stones ? VIEW_HEIGHT : row);
  };
  clipped(painter, over, draw);
}

const standsAcross =
  ({ from, to }) =>
  ({ x, width }) =>
    x < to && x + width > from;

function bladeOf({ x, facing }) {
  const [near, far] = [BLADE.from, BLADE.to].map((behind) => x - facing * behind);

  return { from: Math.min(near, far), to: Math.max(near, far) };
}

// a pedestal before its lying blade leaves only tips of it on both sides, loose on the stones, and so
// does the paving as it goes down: then none of it is seen till it lifts its tail
function hidesBlade(game, fighter) {
  const [strip] = enemyAnimation(fighter, ENEMY_SPRITES[fighter.def.sprite]);
  const shown = pavingOf(game).row - fighter.y + BLADE.tip;
  const isBehind = game.terrain.platforms.some(standsAcross(bladeOf(fighter)));

  return strip !== 'slap' && (isBehind || shown < BLADE.least);
}

function clipOffBlade(painter, game, fighter, draw) {
  if (isInOpen(game, fighter) || !hidesBlade(game, fighter)) {
    draw();

    return;
  }

  const { row } = pavingOf(game);
  const blade = bladeOf(fighter);
  const beside = (context) => {
    context.rect(fighter.x - SIDES, 0, SIDES * 2, row - BLADE.high);
    context.rect(fighter.x - SIDES, row - BLADE.high, blade.from - fighter.x + SIDES, VIEW_HEIGHT);
    context.rect(blade.to, row - BLADE.high, fighter.x + SIDES - blade.to, VIEW_HEIGHT);
  };
  clipped(painter, beside, draw);
}

// the pedestals on the paving stand before it, as the paving does
function clipBesidePedestals(painter, game, draw) {
  const { left, right, row } = pavingOf(game);
  const stands = game.terrain.platforms
    .filter(({ x }) => x < right)
    .map(({ x, width }) => ({ from: x, to: x + width }))
    .sort((one, two) => one.from - two.from);
  const beside = (context) => {
    context.rect(left - SIDES, 0, right - left + SIDES * 2, row - PEDESTAL);
    let from = left - SIDES;
    for (const stand of [...stands, { from: right + SIDES, to: right + SIDES }]) {
      context.rect(from, row - PEDESTAL, stand.from - from, PEDESTAL);
      from = stand.to;
    }
  };
  clipped(painter, beside, draw);
}

// what of it is over the stones, drawn once more over whatever was laid on the whole scene
export function clipOverStones(painter, game, fighter, draw) {
  clipBesidePedestals(painter, game, () =>
    clipOffBlade(painter, game, fighter, () =>
      clipOverPaving(painter, game, { x: fighter.x, isOpen: false, stones: 0 }, draw),
    ),
  );
}

export function clipOverLake(painter, game, fighter, draw) {
  const { right, row } = pavingOf(game);
  const isOpen = isInOpen(game, fighter);
  const over = (context) =>
    waterLines(game).forEach(({ from, to, line }) => {
      context.rect(from, 0, to - from, isOpen || from >= right ? line : row + STONES);
    });
  clipOffBlade(painter, game, fighter, () => clipped(painter, over, draw));
}
