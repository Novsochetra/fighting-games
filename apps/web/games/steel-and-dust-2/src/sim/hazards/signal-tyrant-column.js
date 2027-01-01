import { lightChips } from '../bosses/signal-tyrant/dust.js';

const DAMAGE = 12;
const DIES_DOWN = 8;

// the columns of a whole row (`inRow`) keep quiet, or one sound would play on top of itself ten times
export function callColumn(game, { x, floor, half, warn, burns, inRow = false }) {
  game.projectiles.push({
    ...{ kind: 'tyrantColumn', side: 'enemy', x, y: floor, floor, half, warn, burns, inRow },
    ...{ direction: 1, speed: 0, time: 0, damage: DAMAGE, hitTargets: new Set() },
  });
}

export const isBurning = ({ time, warn, burns }) => time >= warn && time < warn + burns;
export const warnShare = ({ time, warn }) => Math.min(1, time / warn);

// how wide it stands, 0 to 1: there at once, and thinner as it dies down
export function columnShare({ time, warn, burns }) {
  return time < warn + burns ? 1 : Math.max(0, 1 - (time - warn - burns + 1) / DIES_DOWN);
}

export function burnDown(game, column) {
  const { x, floor, half, time, warn, burns } = column;
  if (time === warn) {
    lightChips(game, { x, y: floor, count: 8, spread: half, up: 2.6 });
    if (!column.inRow) {
      game.io.sfx('tyrantColumnHits', false, { x });
    }
  }

  column.dead = time >= warn + burns + DIES_DOWN;
}
