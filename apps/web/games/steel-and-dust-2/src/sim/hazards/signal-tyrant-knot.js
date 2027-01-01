import { COLORS } from '../../art/colors.js';
import { startMove } from '../fighters/actions.js';
import { shake } from '../fx/camera-fx.js';
import { addFloatText } from '../fx/effects.js';
import { lightChips } from '../bosses/signal-tyrant/dust.js';

const HALF = 15;
const LASTS = 400;
const SNAPS = { damage: 30, freeze: 8 };

export const isKnot = ({ kind }) => kind === 'tyrantKnot';
export const knotBox = ({ x, y }) => ({
  ...{ x: x - HALF, y: y - HALF },
  ...{ width: HALF * 2, height: HALF * 2 },
});

export function hangKnot(game, { x, y, boss }) {
  const knot = {
    ...{ kind: 'tyrantKnot', side: 'enemy', x, y, boss, direction: 1, speed: 0 },
    ...{ time: 0, damage: 0, hitTargets: new Set() },
  };
  game.projectiles.push(knot);

  return knot;
}

export function holdKnot(game, knot) {
  knot.dead = knot.dead || knot.time > LASTS;
}

export function strikeKnot(game, knot) {
  const { boss, x, y } = knot;
  knot.dead = true;
  for (const shot of game.projectiles) {
    shot.dead = shot.dead || shot.kind === 'tyrantWave';
  }

  boss.hp = Math.max(1, boss.hp - SNAPS.damage);
  boss.hitstop = SNAPS.freeze;
  lightChips(game, { x, y, count: 22, up: 3 });
  addFloatText(game, { x, y: y - 12, text: 'snap!', color: COLORS.gold });
  shake(game, 6, 20);
  game.io.sfx('tyrantSnaps', false, { x });
  startMove(game, boss, 'tyrantStruck');
}
