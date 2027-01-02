import { SIEGE_BRUTE_COLORS } from '../../../art/siege-colors.js';
import { STACKS } from '../../../data/enemies/siege-brute-beats.js';
import { SIEGE_FX_SIZE } from '../../../data/siege-brute-fx-sprites.js';
import { addBurst } from '../../summons/bursts.js';
import { chips, pound as poundIn } from '../duel-dust.js';

const { glow, light, stone } = SIEGE_BRUTE_COLORS;

export const rubble = (game, at) => chips(game, { ...at, colors: stone });
export const sparks = (game, at) => chips(game, { spread: 6, up: 2, ...at, colors: [glow, light] });
export const pound = (game, at, how) => poundIn(game, at, { ...how, colors: stone });

export const showFx = (game, burst) => addBurst(game, { scale: SIEGE_FX_SIZE, ...burst });

export function smash(game, at, how) {
  showFx(game, { sprite: 'siegeSmash', x: at.x, y: at.floor + 1 });
  pound(game, at, how);
}

export const swingLight = (game, { x, y, facing }) =>
  showFx(game, { sprite: 'siegeTrail', x, y, direction: -facing, behind: true });

export function kickUp(game, { x, y }, apart) {
  for (const side of [-1, 1]) {
    showFx(game, { sprite: 'siegeDust', x: x + side * apart, y: y + 1, direction: side });
  }
}

function stacksOf({ x, y, facing, duel }) {
  const { ahead, up } = STACKS[duel.pose[0]] ?? STACKS.idle;

  return { x: x + facing * ahead, y: y - up };
}

// the fire stays where it is, so never as he runs: it would hang in the air behind him
export function vent(game, boss) {
  const stacks = stacksOf(boss);
  showFx(game, { sprite: 'siegeVent', ...stacks });
  sparks(game, { ...stacks, count: 12, spread: 10, up: 4 });
}

const PUFFS_EVERY = 11;

export function smoke(game, boss) {
  const { facing, duel } = boss;
  if (duel.time % PUFFS_EVERY === 0) {
    showFx(game, {
      sprite: 'siegeSmoke',
      ...stacksOf(boss),
      direction: facing,
      drift: -facing * 0.3,
    });
  }
}
