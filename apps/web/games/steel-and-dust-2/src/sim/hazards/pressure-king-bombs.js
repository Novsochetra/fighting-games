import { COLORS } from '../../art/colors.js';
import { KING_COLORS } from '../../art/king-colors.js';
import { BOMBS_AT } from '../../data/enemies/pressure-king-beats.js';
import { kingSpots } from '../../data/enemies/pressure-king-spots.js';
import { bits, hotSparks } from '../bosses/pressure-king/dust.js';
import { applyHit } from '../combat/apply-hit.js';
import { knifeBox, overlaps } from '../combat/boxes.js';
import { startMove } from '../fighters/actions.js';
import { bodyPoint } from '../fighters/body-point.js';
import { shake } from '../fx/camera-fx.js';
import { addFloatText, addRing } from '../fx/effects.js';
import { hazardAttacker } from './hazard-attacker.js';

const DAMAGE = 13;
// half of a bomb, and how far over its floor its middle is as it lies
const HALF = 8;
const ARC = 46;
const HOPS = { ticks: 14, up: 8 };
const STRIKES_FOR = 4;
export const BURSTS_FOR = 18;
const NEAR = 12;
const HOME = { slowest: 5, gathers: 0.5, fastest: 12 };
const TRAIL = 4;
const HOME_HIT = { damage: 14, knockback: [0, 0], hitstop: 14, hitstun: 20 };

export const isKingBomb = ({ kind, side, lasts, fuse, time }) =>
  kind === 'kingBomb' && side === 'enemy' && time < lasts + fuse;

// a wide box: whatever the hero swings near it strikes it
export const bombBox = ({ x, y }) => ({
  ...{ x: x - HALF - 7, y: y - HALF - 9 },
  ...{ width: (HALF + 7) * 2, height: (HALF + 8) * 2 },
});

export function lobBomb(game, { from, to, lasts, fuse, frame, dock }) {
  game.projectiles.push({
    ...{ kind: 'kingBomb', side: 'enemy', ...from, from, to, lasts, fuse, frame, dock },
    ...{ direction: 1, speed: 0, time: 0, damage: DAMAGE, hitTargets: new Set() },
  });
}

export const hasBurst = ({ time, lasts, fuse }) => time >= lasts + fuse;

export const burnt = ({ time, lasts, fuse }) => Math.min(1, time / (lasts + fuse));

function burst(game, { to: { x, floor } }) {
  addRing(game, { x, y: floor - 8, color: KING_COLORS.light });
  hotSparks(game, { x, y: floor - 8, count: 18, speed: 3.6 });
  bits(game, { x, y: floor, count: 9, spread: 14, up: 3.6 });
  shake(game, 4, 14);
  game.io.sfx('kingBursts', false, { x });
}

function isShot(game, bomb) {
  const box = bombBox(bomb);

  return game.projectiles.some(
    (shot) =>
      shot.side === 'player' && shot.kind !== 'kingBombBack' && overlaps(box, knifeBox(shot)),
  );
}

function placeOnWay(game, bomb) {
  const { from, to, time, lasts } = bomb;
  const row = to.floor - HALF;
  const share = Math.min(1, time / lasts);
  bomb.x = from.x + (to.x - from.x) * share;
  if (time < lasts) {
    bomb.y = from.y + (row - from.y) * share * share - ARC * 4 * share * (1 - share);
    return;
  }

  const hop = Math.min(1, (time - lasts) / HOPS.ticks);
  bomb.y = row - HOPS.up * 4 * hop * (1 - hop);
  if (time === lasts) {
    bits(game, { x: to.x, y: to.floor, count: 4, spread: 6, up: 1.8 });
    game.io.sfx('kingBombLands', false, { x: to.x });
  }
}

export function flyBomb(game, bomb) {
  if (hasBurst(bomb)) {
    if (bomb.time === bomb.lasts + bomb.fuse) {
      burst(game, bomb);
    }

    bomb.dead = bomb.time >= bomb.lasts + bomb.fuse + BURSTS_FOR;
    return;
  }

  placeOnWay(game, bomb);
  if (isShot(game, bomb)) {
    strikeBomb(game, bomb);
  }
}

// struck by a hero it flies back into the window it came from, wherever it was struck
export function strikeBomb(game, bomb) {
  Object.assign(bomb, { kind: 'kingBombBack', side: 'player', time: 0, pace: HOME.slowest });
  addRing(game, { x: bomb.x, y: bomb.y, color: KING_COLORS.glow, big: true });
  hotSparks(game, { x: bomb.x, y: bomb.y, count: 20, speed: 4 });
  addFloatText(game, { x: bomb.x, y: bomb.y - 22, text: 'sent back!', color: COLORS.gold });
  shake(game, 4, 12);
  game.io.sfx('kingSentBack', false, { x: bomb.x });
}

function strikeHome(game, bomb, boss) {
  bomb.dead = true;
  startMove(game, boss, 'kingStruck');
  // the blow holds him still for a moment, and he is seen to reel in it
  boss.duel.pose = ['hurt', 0];

  addRing(game, { x: bomb.x, y: bomb.y, color: KING_COLORS.glow, big: true });
  hotSparks(game, { x: bomb.x, y: bomb.y, count: 34, speed: 4.6 });
  shake(game, 7, 24);
  game.flashTime = 5;
  game.io.sfx('kingHome', false, { x: bomb.x });

  applyHit(game, {
    ...{ attacker: hazardAttacker(bomb, 'sword'), target: boss, move: HOME_HIT },
    ...{ x: bomb.x, y: bomb.y },
  });
}

export function flyBombHome(game, bomb) {
  const { boss } = game;
  if (!boss?.duel || boss.state === 'ko') {
    bomb.dead = true;
    return;
  }

  const [ahead, up] = kingSpots(boss.duel.pose).window;
  const window = bodyPoint(boss, { ahead, up });
  const [dx, dy] = [window.x - bomb.x, window.y - bomb.y];
  const far = Math.hypot(dx, dy);
  bomb.pace = Math.min(HOME.fastest, bomb.pace + HOME.gathers);
  bomb.direction = dx < 0 ? -1 : 1;
  if (far <= Math.max(NEAR, bomb.pace)) {
    strikeHome(game, bomb, boss);
    return;
  }

  bomb.trail = [...(bomb.trail ?? []), { x: bomb.x, y: bomb.y }].slice(-TRAIL);
  bomb.x += (dx / far) * bomb.pace;
  bomb.y += (dy / far) * bomb.pace;
}

const isBursting = (bomb) => hasBurst(bomb) && bomb.time < bomb.lasts + bomb.fuse + STRIKES_FOR;

export const KING_BOMB_RULES = {
  kingBomb: {
    range: 400,

    area: ({ to }) => ({
      ...{ x: to.x - BOMBS_AT.half, y: to.floor - BOMBS_AT.tall },
      ...{ width: BOMBS_AT.half * 2, height: BOMBS_AT.tall },
    }),

    hit: { knockback: [2.6, -4.2], knockdown: true, hitstop: 8, hitstun: 22 },
    enemyWeapon: 'hammer',
    armed: isBursting,
  },
  kingBombBack: { range: 400, area: bombBox, hit: null, enemyWeapon: 'none' },
};
