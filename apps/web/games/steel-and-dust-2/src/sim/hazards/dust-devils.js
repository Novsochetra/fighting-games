import { FX_COLORS } from '../../art/fx-colors.js';
import { clamp, randomBetween } from '../../lib/math.js';
import { clearOfStorm } from '../bosses/storm-front.js';
import { screenEdges } from '../fighters/arena-bounds.js';
import { nudge } from '../fighters/terrain-motion.js';
import { groundAt } from '../stage/terrain.js';
import { dustColor } from '../fx/particles.js';
import { heroNear } from '../coop/heroes.js';

// frames 0-2 of its strip grow it, 3-5 spin while it lives, 6-7 blow it away
export const DEVIL_GROW = 18;
export const DEVIL_FADE = 12;
const LIFE = 300;
const DAMAGE = 10;
const TOP_SPEED = 0.9;
const STEER = 0.025;
// it pulls slower than the hero walks, so walking away gets out; standing still does not
const PULL = 0.5;
const PULL_REACH = 72;
const BEHIND_HERO = 96;
const MARGIN = 16;
// the devil rises where his push sends it, in his own units (body-point.js)
const PUSHED_OUT = 30;

// `look`: another strip than the storm's own funnel (the road's column of blown sand, whose second is its `B`); `inSight` keeps it out
// of a boss's dust front
function raiseDevil(game, boss, { x, look, inSight, hitTargets = new Set() }) {
  game.projectiles.push({
    kind: 'dustDevil',
    look,
    inSight,
    x,
    y: groundAt(game.terrain, x),
    direction: 1,
    speed: 0,
    vx: 0,
    side: boss.side,
    time: 0,
    endAt: LIFE,
    damage: DAMAGE,
    hitTargets,
  });
}

function withinReach(game, { inSight }, x) {
  const { left, right } = inSight ? clearOfStorm(game) : screenEdges(game);

  return clamp(x, left + MARGIN, right - MARGIN);
}

// one rises in front of him; with two, the second rises on the far side of the hero. Of two that are
// `devilsTogether` the one blows out with the other, so neither comes over a hero whom the other has thrown
export function raiseDustDevils(game, boss, move) {
  const { devilLook: look, devilsInSight: inSight } = move;
  const devil = { look, inSight, ...(move.devilsTogether && { hitTargets: new Set() }) };
  raiseDevil(game, boss, { ...devil, x: boss.x + boss.facing * PUSHED_OUT * boss.scale });
  if (move.devils > 1) {
    const x = heroNear(game, boss.x).x + boss.facing * BEHIND_HERO;
    raiseDevil(game, boss, { ...devil, look: look && `${look}B`, x: withinReach(game, devil, x) });
  }

  game.io.sfx('gust', false, { x: boss.x });
}

export const isSpinning = (devil) => devil.time >= DEVIL_GROW && devil.time < devil.endAt;

function canBePulled(hero) {
  return !hero.airborne && hero.state !== 'ko' && hero.state !== 'down' && hero.hitstop === 0;
}

function pullHero(game, devil) {
  const hero = heroNear(game, devil.x);
  const dx = devil.x - hero.x;
  if (canBePulled(hero) && Math.abs(dx) < PULL_REACH && Math.abs(dx) > 4) {
    nudge(game.terrain, hero, Math.sign(dx) * PULL);
  }
}

function driftAfterHero(game, devil) {
  const target = Math.sign(heroNear(game, devil.x).x - devil.x) * TOP_SPEED;
  devil.vx += clamp(target - devil.vx, -STEER, STEER);
  devil.x = withinReach(game, devil, devil.x + devil.vx);
}

function kickUpSand(game, devil) {
  const side = Math.random() < 0.5 ? -1 : 1;
  game.particles.push({
    kind: 'dust',
    x: devil.x + side * randomBetween(6, 16),
    y: devil.y - randomBetween(0, 4),
    vx: side * randomBetween(0.3, 0.9),
    vy: -randomBetween(0.2, 0.8),
    life: 18,
    maxLife: 18,
    size: 2,
    color: devil.look ? dustColor(game) : FX_COLORS.mirageDust,
  });
}

// it drifts after the hero and pulls them in; once it has thrown someone, or its time is up, it
// blows itself out
export function spinDustDevil(game, devil) {
  if (devil.hitTargets.size > 0 && devil.endAt > devil.time) {
    devil.endAt = devil.time;
  }

  devil.dead = devil.time >= devil.endAt + DEVIL_FADE;
  devil.y = groundAt(game.terrain, devil.x);
  if (!isSpinning(devil)) {
    return;
  }

  driftAfterHero(game, devil);
  pullHero(game, devil);
  if (devil.time % 3 === 0) {
    kickUpSand(game, devil);
  }
}
