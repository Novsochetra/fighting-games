import { BOMB_AT } from '../../data/enemies/siege-brute-beats.js';
import { rubble, showFx } from '../bosses/siege-brute/dust.js';
import { shake } from '../fx/camera-fx.js';
import { groundAt } from '../stage/terrain.js';

const DAMAGE = 12;
const HIGH = 64;

// `to` is where its mark lies from the moment it leaves his tank
export function lobBomb(game, { from, x }) {
  const to = { x, y: groundAt(game.terrain, x) };
  game.projectiles.push({
    ...{
      kind: 'siegeBomb',
      side: 'enemy',
      ...from,
      from,
      to,
      direction: Math.sign(x - from.x) || 1,
    },
    ...{ speed: 0, time: 0, damage: DAMAGE, hitTargets: new Set() },
  });
}

export const isBurning = ({ time }) => time >= BOMB_AT.warn && time < BOMB_AT.warn + BOMB_AT.burns;
export const warnShare = ({ time }) => Math.min(1, time / BOMB_AT.warn);

function burst(game, bomb) {
  const { x, y } = bomb.to;
  showFx(game, { sprite: 'siegeBlast', x, y });
  rubble(game, { x, y, count: 10, spread: BOMB_AT.half, up: 3 });
  shake(game, 4, 12);
  game.io.sfx('siegeBursts', false, { x });
}

export function flyBomb(game, bomb) {
  const { from, to, time } = bomb;
  const share = warnShare(bomb);
  bomb.x = from.x + (to.x - from.x) * share;
  bomb.y = from.y + (to.y - from.y) * share - HIGH * 4 * share * (1 - share);
  if (time === BOMB_AT.warn) {
    burst(game, bomb);
  }

  bomb.dead = time >= BOMB_AT.warn + BOMB_AT.burns;
}
