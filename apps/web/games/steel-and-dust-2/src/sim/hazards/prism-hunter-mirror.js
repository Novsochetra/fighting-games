import { COLORS } from '../../art/colors.js';
import { lightChips } from '../bosses/prism-hunter/chips.js';
import { crackMirror } from '../bosses/prism-hunter/mirrors.js';
import { startMove } from '../fighters/actions.js';
import { shake } from '../fx/camera-fx.js';
import { addFloatText } from '../fx/effects.js';

const HALF = { wide: 11, tall: 16 };
const LASTS = 200;
const TURNED_BACK = { damage: 30, freeze: 8 };

// a mirror of his shot that hangs where a blade reaches it, until he fires
export const isMirror = ({ kind }) => kind === 'hunterMirror';
export const mirrorBox = ({ x, y }) => ({
  ...{ x: x - HALF.wide, y: y - HALF.tall },
  ...{ width: HALF.wide * 2, height: HALF.tall * 2 },
});

export function hangMirror(game, { x, y, boss, place, legs }) {
  game.projectiles.push({
    ...{ kind: 'hunterMirror', side: 'enemy', x, y, boss, place, legs, direction: 1, speed: 0 },
    ...{ time: 0, damage: 0, hitTargets: new Set() },
  });
}

export function dropMirrors(game) {
  for (const shot of game.projectiles) {
    shot.dead = shot.dead || isMirror(shot);
  }
}

// it is his own while he shoots: once he does anything else it is no target any more
export function holdMirror(game, mirror) {
  mirror.dead = mirror.dead || mirror.time > LASTS || mirror.boss.move?.id !== 'hunterShot';
}

export function strikeMirror(game, { boss, x, y, place, legs }) {
  dropMirrors(game);
  crackMirror(game, boss.duel.mirrors[place]);
  boss.duel.returned = legs;
  boss.hp = Math.max(1, boss.hp - TURNED_BACK.damage);
  boss.hitstop = TURNED_BACK.freeze;
  lightChips(game, { x, y, count: 16, up: 3 });
  lightChips(game, { x: boss.x, y: boss.y - 70, count: 16, spread: 14, up: 3 });
  addFloatText(game, { x, y: y - 20, text: 'cracked!', color: COLORS.gold });
  shake(game, 6, 20);
  game.io.sfx('hunterTurnedBack', false, { x });
  startMove(game, boss, 'hunterStruck');
}
