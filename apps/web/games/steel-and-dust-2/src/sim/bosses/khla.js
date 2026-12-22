import { BOSS_ULT_COLORS } from '../../art/boss-colors.js';
import { arenaBounds } from '../fighters/arena-bounds.js';
import { bodyPoint, bodySize } from '../fighters/body-point.js';
import { floorUnder } from '../fighters/terrain-motion.js';
import { shake } from '../fx/camera-fx.js';
import { addFloatText } from '../fx/effects.js';
import { addDust } from '../fx/particles.js';
import { markPounce } from '../hazards/pounce-mark.js';
import { floorBelow } from '../stage/terrain.js';
import { addBurst } from '../summons/bursts.js';
import { heroNear, heroesOf, inFight } from '../coop/heroes.js';

// its open jaws on the roaring frames, in its own units (body-point.js), and the roar's rings
export const MOUTH = { ahead: 30, up: 35 };
const RING_SIZE = 1;
const STARS_UP = 38;
const CAN_BE_STUNNED = new Set([
  'idle',
  'walk',
  'run',
  'dash',
  'attack',
  'hurt',
  'squat',
  'charge',
]);
// it springs up off the screen's top, waits on the ledge there out of sight, and drops from it
// onto its spot from above and to one side
const SPRING_VY = -12;
const LEDGE_Y = -90;
const DIVE_FROM = { behind: 60, up: 170 };

export function warnOfRoar(game, boss, move) {
  const hero = heroNear(game, boss.x);
  const color = BOSS_ULT_COLORS[boss.kind].title;
  addFloatText(game, { x: hero.x, y: hero.y - 48, text: move.roar.text ?? 'Jump!', color });
}

export function roarRing(game, boss, move, time) {
  const from = bodyPoint(boss, boss.def?.mouth ?? MOUTH);
  addBurst(game, {
    sprite: boss.def?.ringLook ?? 'howl',
    ...from,
    scale: bodySize(boss, RING_SIZE),
  });
  if (time === move.roar.rings[0] && !move.roar.at) {
    game.io.sfx('roar', false, { x: boss.x });
  }
}

export function canBeStunned(boss, hero, reach) {
  return (
    inFight(hero) &&
    Math.abs(hero.x - boss.x) <= reach &&
    !hero.airborne &&
    !(hero.invincible > 0) &&
    CAN_BE_STUNNED.has(hero.state)
  );
}

function stun(game, hero, ticks) {
  hero.move = null;
  hero.hitboxActive = false;
  hero.trail.length = 0;
  Object.assign(hero, { state: 'hurt', stateTime: ticks, vx: 0 });
  addBurst(game, { sprite: 'stars', x: hero.x, y: hero.y - STARS_UP, scale: 1 });
}

export function roar(game, boss, move) {
  const { reach, stun: ticks } = move.roar;
  game.io.sfx('roar', false, { x: boss.x });
  shake(game, 4, 20);
  for (const hero of heroesOf(game).filter((each) => canBeStunned(boss, each, reach))) {
    stun(game, hero, ticks);
  }
}

// it leaves the ground straight up and is soon out of sight
export function springUp(game, boss) {
  Object.assign(boss, { vx: 0, vy: SPRING_VY, airborne: true });
  addDust(game, { x: boss.x, y: floorUnder(game.terrain, boss), count: 10 });
  game.io.sfx('jump', false, { x: boss.x });
}

export function holdOnLedge(_game, boss) {
  Object.assign(boss, { y: LEDGE_Y, vx: 0, vy: 0, airborne: true });
}

// the spot under the hero is marked as it settles to spring, and kept till it lands there
export function markDive(game, boss, move) {
  const bounds = arenaBounds(game, boss);
  const x = Math.min(bounds.max, Math.max(bounds.min, heroNear(game, boss.x).x));
  const y = floorBelow(game.terrain, x, -Infinity);
  // it comes down out of the side of the arena with more room, so it never starts past a wall
  const side = x > (bounds.min + bounds.max) / 2 ? 1 : -1;

  // one already waiting overhead (a lion on its lintel) drops from where it is
  const from = move.skyDive.fromHere
    ? { x: boss.x, y: boss.y }
    : { x: x - side * DIVE_FROM.behind, y: y - DIVE_FROM.up };

  boss.ai.dive = { to: { x, y }, from };
  boss.facing = move.skyDive.fromHere ? Math.sign(x - boss.x) || boss.facing : side;

  markPounce(game, { x, y, side: boss.side, life: move.startup - move.skyDive.markAt });
}

// it falls ever faster along a straight line onto its spot, landing as its blow strikes
export function diveDown(game, boss, move, time) {
  const { from, to } = boss.ai.dive;
  const share = (time + 1 - move.skyDive.at) / (move.startup - move.skyDive.at);
  const fall = share * share;
  Object.assign(boss, {
    x: from.x + (to.x - from.x) * share,
    y: Math.min(to.y - 0.1, from.y + (to.y - from.y) * fall),
    vx: 0,
    vy: share >= 1 ? 1 : 0,
    airborne: true,
  });

  if (time === move.skyDive.at) {
    game.io.sfx('swingAxeBig', false, { x: boss.x });
  }
}

export function landHeavily(game, boss) {
  addDust(game, { x: boss.x, y: floorUnder(game.terrain, boss), count: 14 });
  shake(game, 5, 14);
  game.io.sfx('heavy', false, { x: boss.x });
}

const during = (span, time) => Boolean(span) && time >= span[0] && time < span[1];

// the Kulen Tiger's beats, read with the other bosses' in move-cues.js
export const KHLA_CUES = [
  [(move, time) => time === move.roar?.warnAt, warnOfRoar],
  [(move, time) => Boolean(move.roar?.rings?.includes(time)), roarRing],
  [(move, time) => time === move.roar?.at, roar],
  [(move, time) => time === move.springAt, springUp],
  [(move, time) => during(move.ledge, time), holdOnLedge],
  [(move, time) => time === move.skyDive?.markAt, markDive],
  [(move, time) => during(move.skyDive && [move.skyDive.at, move.startup], time), diveDown],
  [(move, time) => Boolean(move.landing) && time === move.startup, landHeavily],
];
