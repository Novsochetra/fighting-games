import { applyHit } from '../combat/apply-hit.js';
import { isOutOfReach } from '../combat/boxes.js';
import { bodyPoint } from '../fighters/body-point.js';
import { hazardAttacker } from './hazard-attacker.js';

const SPEED = 7;
const CHEST = { up: 34 };
const NEAR = 14;
// harder than his armor takes, so it brings him down wherever he is
const HOME_HIT = { damage: 16, knockback: [1.2, -2], knockdown: true, hitstop: 10, hitstun: 20 };

const FEATHERS = new Set(['krutFeather', 'krutFeatherStuck']);
export const isFeather = ({ kind, side }) => FEATHERS.has(kind) && side === 'enemy';

// up out of sight or gone into the storm there is nothing to hit; on a perch no blow reaches him but
// his own feather does
const canFind = (boss) =>
  Boolean(boss) && boss.state !== 'ko' && (!isOutOfReach(boss) || Boolean(boss.move?.onHighPerch));

// struck by a hero, a feather flies back at the one it came from, wherever it was struck
export function sendBack(game, feather, attacker) {
  Object.assign(feather, {
    kind: 'krutFeatherBack',
    side: 'player',
    time: 0,
    y: feather.kind === 'krutFeatherStuck' ? feather.y - 22 : feather.y,
    direction: attacker.facing,
    angle: 0,
    speed: SPEED,
    vy: 0,
    hitTargets: new Set(),
  });
}

function strikeHome(game, feather, boss) {
  feather.dead = true;
  if (boss.move?.onHighPerch) {
    Object.assign(boss, { move: null, state: 'idle' });
  }

  applyHit(game, {
    attacker: hazardAttacker(feather, 'sword'),
    target: boss,
    move: HOME_HIT,
    x: feather.x,
    y: feather.y,
  });
}

function aimAt(feather, { x, y }) {
  const dx = x - feather.x;
  const dy = y - feather.y;
  const angle = Math.atan2(dy, Math.abs(dx));

  Object.assign(feather, {
    direction: dx < 0 ? -1 : 1,
    angle,
    speed: Math.cos(angle) * SPEED,
    vy: Math.sin(angle) * SPEED,
  });

  return Math.hypot(dx, dy);
}

export function flyBack(game, feather) {
  const { boss } = game;
  if (canFind(boss) && aimAt(feather, bodyPoint(boss, CHEST)) < NEAR) {
    strikeHome(game, feather, boss);
  }

  feather.y += feather.vy;
}
