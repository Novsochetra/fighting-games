import { HERO_MOVE_SPRITES } from '../../data/hero-sprites.js';
import { heroIdOf } from '../coop/heroes.js';
import { footingAt } from '../stage/terrain.js';
import { strikeArea, strikeTarget } from './strike.js';

// ticks it takes to run in on its blow, how far it comes, and how long it holds the strike
export const RUN_IN_TICKS = 7;
export const HOLD_TICKS = 8;
const RUN_IN = 30;
const REACH = 18;
const AREA = { width: 34, height: 34 };
const FIRST_AFTER = 12;
const NEXT_AFTER = 7;
const SHADOW_BLOW = {
  damage: 5,
  knockback: [2.6, -2.4],
  knockdown: true,
  hitstop: 4,
  hitstun: 22,
  burn: 60,
  blow: 0.9,
};

// a shadow of him made of fire: it runs in, strikes one of his blows and burns out. With a `target`
// it finds that raider wherever it is; without one it strikes what stands ahead of it
export function castFireShadow(
  game,
  { hero, x, y, direction, sprite, strikeAt, hit, target, paint },
) {
  game.summons.push({
    kind: 'fireShadow',
    weapon: 'fists',
    hero,
    x,
    y,
    direction,
    sprite,
    strikeAt,
    hit,
    target,
    paint,
    side: 'player',
    hitTargets: new Set(),
    time: 0,
  });
}

function followTarget(game, shadow) {
  const { target, direction } = shadow;
  const ground = footingAt(game.terrain, target.x);
  shadow.x = target.x - direction * REACH * target.scale;
  shadow.y = Math.min(target.y, ground);
}

// how far short of its blow it still is, in pixels
export function runInLeft({ time, strikeAt }) {
  return (Math.min(RUN_IN_TICKS, Math.max(0, strikeAt - time)) / RUN_IN_TICKS) * RUN_IN;
}

function strike(game, shadow) {
  if (shadow.target) {
    strikeTarget(game, shadow, { target: shadow.target });
    return;
  }

  const left = shadow.direction > 0 ? shadow.x : shadow.x - AREA.width;
  strikeArea(game, shadow, { x: left, y: shadow.y - AREA.height, ...AREA });
}

export function updateFireShadow(game, shadow) {
  if (shadow.target && shadow.time <= shadow.strikeAt) {
    followTarget(game, shadow);
  }

  if (shadow.time === shadow.strikeAt) {
    strike(game, shadow);
  }

  shadow.done = shadow.time >= shadow.strikeAt + HOLD_TICKS;
}

export function castComboShadows(game, fighter, move) {
  const sprite = move.sprite ?? HERO_MOVE_SPRITES[move.id];
  for (let i = 0; i < move.shadows; i++) {
    castFireShadow(game, {
      hero: heroIdOf(game, fighter),
      x: fighter.x + fighter.facing * 6,
      y: fighter.y,
      direction: fighter.facing,
      sprite,
      strikeAt: FIRST_AFTER + i * NEXT_AFTER,
      hit: SHADOW_BLOW,
      paint: i + 1,
    });
  }
}
