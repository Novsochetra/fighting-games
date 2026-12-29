import { COLORS } from '../../art/colors.js';
import { GRAVITY_WARDEN_COLORS } from '../../art/warden-colors.js';
import { smoothstep } from '../../lib/math.js';
import { applyHit } from '../combat/apply-hit.js';
import { knifeBox, overlaps } from '../combat/boxes.js';
import { startMove } from '../fighters/actions.js';
import { screenEdges } from '../fighters/arena-bounds.js';
import { bodyPoint } from '../fighters/body-point.js';
import { shake } from '../fx/camera-fx.js';
import { addFloatText, addRing } from '../fx/effects.js';
import { addSparks } from '../fx/particles.js';
import { pebbles } from '../bosses/gravity-warden/dust.js';
import { groundAt } from '../stage/terrain.js';
import { hazardAttacker } from './hazard-attacker.js';

const DAMAGE = 16;
const SMALL_DAMAGE = 9;
// half of the ball, and the rows it hangs under the top of the picture at the highest of its way
const HALF = 21;
const TOP = 72;
// it crosses the court high up, then comes down slowly, in reach of a blow for the last half second and more
const CROSSES = 0.52;
const HOPS = { ticks: 46, aside: 62, up: 40 };
const CHEST = { ahead: 6, up: 48 };
const NEAR = 12;
const HOME = { slowest: 5, gathers: 0.5, fastest: 12 };
const TRAIL = 3;
const HOME_HIT = { damage: 24, knockback: [0, 0], hitstop: 14, hitstun: 20 };

const { glow, light } = GRAVITY_WARDEN_COLORS;

export const isSun = ({ kind, side }) => kind === 'wardenSun' && side === 'enemy';

// a wide box: whatever the hero swings near it strikes it
export const sunBox = ({ x, y }) => ({
  ...{ x: x - HALF - 8, y: y - HALF - 6 },
  ...{ width: (HALF + 8) * 2, height: (HALF + 8) * 2 },
});

export function throwSun(game, { from, to, lasts, splits }) {
  game.projectiles.push({
    ...{ kind: 'wardenSun', side: 'enemy', ...from, from, to, lasts, splits },
    ...{ floor: groundAt(game.terrain, to), direction: 1, speed: 0, time: 0 },
    ...{ damage: DAMAGE, hitTargets: new Set() },
  });
}

function hopOut(game, { x, floor }) {
  const { left, right } = screenEdges(game);
  const spots = [x - HOPS.aside, x + HOPS.aside].filter((to) => to > left && to < right);
  for (const to of spots) {
    const from = { x, y: floor - 12 };
    game.projectiles.push({
      ...{ kind: 'wardenSpark', side: 'enemy', ...from, from, to, lasts: HOPS.ticks },
      ...{ floor: groundAt(game.terrain, to), direction: 1, speed: 0, time: 0 },
      ...{ damage: SMALL_DAMAGE, hitTargets: new Set() },
    });
  }
}

export const sunShare = ({ time, lasts }) => Math.min(1, time / lasts);
export const hasBurst = ({ time, lasts }) => time >= lasts;
// it is gone a moment after, its blow struck and its light spread
export const BURSTS_FOR = 14;

function burst(game, ball, { big }) {
  addRing(game, { x: ball.x, y: ball.floor - 8, color: glow, big });
  addSparks(game, { x: ball.x, y: ball.floor - 8, count: big ? 26 : 10, color: light, speed: 3.4 });
  pebbles(game, { x: ball.x, y: ball.floor, count: big ? 12 : 4, spread: big ? 26 : 8, up: 3 });
  shake(game, big ? 5 : 2, big ? 18 : 8);
  game.io.sfx(big ? 'wardenBurst' : 'wardenSpark', false, { x: ball.x });
}

function isShot(game, ball) {
  const box = sunBox(ball);

  return game.projectiles.some(
    (shot) =>
      shot.side === 'player' && shot.kind !== 'wardenSunBack' && overlaps(box, knifeBox(shot)),
  );
}

export function flySun(game, ball) {
  if (hasBurst(ball)) {
    ball.dead = ball.time >= ball.lasts + BURSTS_FOR;
    return;
  }

  const { from, to, floor } = ball;
  const share = sunShare(ball);
  const crossed = smoothstep(share / CROSSES);
  const sinks = Math.max(0, (share - CROSSES * 0.8) / (1 - CROSSES * 0.8));
  ball.x = from.x + (to - from.x) * crossed;
  ball.y = from.y + (TOP - from.y) * smoothstep(share * 3) + (floor - HALF - TOP) * sinks ** 1.15;
  if (isShot(game, ball)) {
    strikeSun(game, ball);
  } else if (ball.time === ball.lasts - 1) {
    burst(game, ball, { big: true });
    if (ball.splits) {
      hopOut(game, ball);
    }
  }
}

export function hopSpark(game, ball) {
  if (hasBurst(ball)) {
    ball.dead = ball.time >= ball.lasts + BURSTS_FOR;
    return;
  }

  const { from, to, floor } = ball;
  const share = sunShare(ball);
  ball.x = from.x + (to - from.x) * share;
  ball.y = from.y + (floor - 6 - from.y) * share - HOPS.up * 4 * share * (1 - share);
  if (ball.time === ball.lasts - 1) {
    burst(game, ball, { big: false });
  }
}

// struck by a hero it flies back into the chest it came from, wherever it was struck
export function strikeSun(game, ball) {
  Object.assign(ball, { kind: 'wardenSunBack', side: 'player', time: 0, pace: HOME.slowest });
  addRing(game, { x: ball.x, y: ball.y, color: glow, big: true });
  addSparks(game, { x: ball.x, y: ball.y, count: 24, color: light, speed: 4 });
  addFloatText(game, { x: ball.x, y: ball.y - 26, text: 'sent back!', color: COLORS.gold });
  shake(game, 4, 12);
  game.io.sfx('wardenSentBack', false, { x: ball.x });
}

function strikeHome(game, ball, boss) {
  ball.dead = true;
  startMove(game, boss, 'wardenStruck');
  // the blow holds him still for a moment, and he is seen to reel in it
  boss.duel.pose = ['hurt', 0];

  addRing(game, { x: ball.x, y: ball.y, color: glow, big: true });
  addSparks(game, { x: ball.x, y: ball.y, count: 34, color: light, speed: 4.6 });
  shake(game, 7, 24);
  game.flashTime = 5;
  game.io.sfx('wardenHome', false, { x: ball.x });

  applyHit(game, {
    ...{ attacker: hazardAttacker(ball, 'sword'), target: boss, move: HOME_HIT },
    ...{ x: ball.x, y: ball.y },
  });
}

export function flyHome(game, ball) {
  const { boss } = game;
  if (!boss || boss.state === 'ko') {
    ball.dead = true;
    return;
  }

  const chest = bodyPoint(boss, CHEST);
  const [dx, dy] = [chest.x - ball.x, chest.y - ball.y];
  const far = Math.hypot(dx, dy);
  ball.pace = Math.min(HOME.fastest, ball.pace + HOME.gathers);
  ball.direction = dx < 0 ? -1 : 1;
  if (far <= Math.max(NEAR, ball.pace)) {
    strikeHome(game, ball, boss);
    return;
  }

  ball.trail = [...(ball.trail ?? []), { x: ball.x, y: ball.y }].slice(-TRAIL);
  ball.x += (dx / far) * ball.pace;
  ball.y += (dy / far) * ball.pace;
}
