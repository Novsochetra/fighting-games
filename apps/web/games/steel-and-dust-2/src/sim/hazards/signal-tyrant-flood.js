import { lightChips } from '../bosses/signal-tyrant/dust.js';

const DAMAGE = 12;
const DIES_DOWN = 8;

export function fillDig(game, { dig, warn, burns }) {
  const x = (dig.from + dig.to) / 2;
  const half = (dig.to - dig.from) / 2;
  game.projectiles.push({
    ...{ kind: 'tyrantFlood', side: 'enemy', x, y: dig.floor, floor: dig.floor, half, warn, burns },
    ...{ direction: 1, speed: 0, time: 0, damage: DAMAGE, hitTargets: new Set() },
  });
}

export function burnDig(game, flood) {
  const { x, floor, half, time, warn, burns } = flood;
  if (time === warn) {
    lightChips(game, { x, y: floor, count: 26, spread: half, up: 3.4 });
    game.io.sfx('tyrantFloods', false, { x });
  }

  flood.dead = time >= warn + burns + DIES_DOWN;
}
