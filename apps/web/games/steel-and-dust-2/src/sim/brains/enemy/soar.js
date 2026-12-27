import { clamp, randomBetween } from '../../../lib/math.js';
import { heroNear } from '../../coop/heroes.js';
import { roomToFly } from '../../bosses/krut/room.js';
import { groundAt } from '../../stage/terrain.js';

// how far from the hero he likes to hang, and for how long at one spot
const GAP = [84, 150];
const STAYS = [70, 130];
const TURNS = 0.09;
const SLOWS = 0.04;
// he lifts a little as he passes over a hero, and no more: his crown stays under their health
const OVER_HERO = 12;
const NEAR = 40;

function pickSpot(game, boss, hero) {
  const { min, max } = roomToFly(game, boss.def.halfWidth * boss.scale);
  const side = (boss.x >= hero.x ? 1 : -1) * (Math.random() < 0.25 ? -1 : 1);
  const gap = randomBetween(...GAP);
  const there = hero.x + side * gap;

  return there > min && there < max ? there : clamp(hero.x - side * gap, min, max);
}

function spotOf(game, boss, hero) {
  const { ai } = boss;
  if (!ai.soar || game.tickCount >= ai.soar.until) {
    ai.soar = {
      x: pickSpot(game, boss, hero),
      until: game.tickCount + Math.round(randomBetween(...STAYS)),
    };
  }

  return ai.soar.x;
}

export function soar(boss, { game, pace }) {
  const hero = heroNear(game, boss.x);
  const { rise, highest = 0 } = boss.def.flies;
  const fastest = boss.def.speed * pace;
  const want = clamp((spotOf(game, boss, hero) - boss.x) * SLOWS, -fastest, fastest);
  const lift = Math.abs(hero.x - boss.x) < NEAR ? OVER_HERO : 0;

  boss.vx += clamp(want - boss.vx, -TURNS, TURNS);
  boss.state = 'walk';
  boss.walkDirection = Math.sign(boss.vx * boss.facing) || 1;
  boss.hover = Math.max(highest, groundAt(game.terrain, boss.x) - rise - lift);
}
