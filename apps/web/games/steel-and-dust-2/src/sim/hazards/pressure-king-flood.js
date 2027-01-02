import { FLOOD } from '../../data/enemies/pressure-king-beats.js';
import { KING_AT } from '../../data/enemies/pressure-king-spots.js';
import { shareOver, smoothstep } from '../../lib/math.js';
import { heroesOf } from '../coop/heroes.js';
import { shake } from '../fx/camera-fx.js';
import { addDrops } from '../fx/sea-spray.js';

const DAMAGE = 16;
// how deep it lies on the dock, and how far over it its charge leaps
export const DEEP = 10;
const LEAPS = 4;
const FLASH = 7;
const BOLTS_APART = 118;
const WADES_EVERY = 10;
const DRAINS = FLOOD.over - FLOOD.drains;

// the lake comes in over the whole dock and stays for the length of the move
export function letWaterIn(game, { left, right, floor, boss }) {
  game.projectiles.push({
    ...{ kind: 'kingFlood', side: 'enemy', x: (left + right) / 2, y: floor, left, right, floor },
    ...{ claw: boss.x + boss.facing * KING_AT.clawUp[0], drainsAt: FLOOD.drains },
    ...{ direction: 1, speed: 0, time: 0 },
    ...{ damage: DAMAGE, hitTargets: new Set() },
  });
}

// beaten, or with every hero down, he lets go of it at once
export function drainFlood(game) {
  for (const flood of game.projectiles.filter(({ kind }) => kind === 'kingFlood')) {
    flood.drainsAt = Math.min(flood.drainsAt, flood.time);
  }
}

export const depthOf = ({ time, drainsAt }) =>
  DEEP *
  smoothstep(shareOver([FLOOD.rises, FLOOD.stands], time)) *
  (1 - smoothstep(shareOver([drainsAt, drainsAt + DRAINS], time)));

const isStill = ({ time, drainsAt }, beat) => beat < drainsAt && time < drainsAt;

export const isLive = (flood) =>
  FLOOD.strikes.some(
    (beat) => isStill(flood, beat) && flood.time >= beat && flood.time < beat + FLOOD.shocks,
  );

// how near the next bolt is, 0 to 1, or null between two of them
export function chargeOf(flood) {
  const next = FLOOD.strikes.find(
    (beat) => isStill(flood, beat) && flood.time >= beat - FLOOD.warn && flood.time < beat,
  );

  return next === undefined ? null : 1 - (next - flood.time) / FLOOD.warn;
}

// where the lightning comes down: on the claw he holds up, and into the water on both sides of him
export const boltsOf = ({ claw, left, right }) =>
  [claw - BOLTS_APART, claw + BOLTS_APART].filter((x) => x > left + 20 && x < right - 20);

function strike(game, flood) {
  flood.hitTargets.clear();
  flood.struckAt = flood.time;
  game.flashTime = FLASH;
  shake(game, 7, 20);
  for (const x of boltsOf(flood)) {
    addDrops(game, { x, level: flood.floor - DEEP, count: 8 });
  }

  game.io.sfx('kingThunder', false, { x: flood.claw });
}

function splashRound(game, flood) {
  for (const hero of heroesOf(game)) {
    const isIn = hero.y > flood.floor - DEEP / 2 && Math.abs(hero.vx) > 0.5;
    if (isIn && flood.time % WADES_EVERY === 0) {
      addDrops(game, { x: hero.x, level: flood.floor - depthOf(flood), count: 2 });
    }
  }
}

export function lieFlood(game, flood) {
  if (FLOOD.strikes.includes(flood.time) && isStill(flood, flood.time)) {
    strike(game, flood);
  }

  if (depthOf(flood) > DEEP / 2) {
    splashRound(game, flood);
  }

  flood.dead = flood.time >= flood.drainsAt + DRAINS;
}

export const KING_FLOOD_RULE = {
  range: FLOOD.over + 60,

  area: ({ left, right, floor }) => ({
    ...{ x: left, y: floor - DEEP - LEAPS },
    ...{ width: right - left, height: DEEP + LEAPS + 2 },
  }),

  hit: { knockback: [0.8, -5], knockdown: true, hitstop: 10, hitstun: 26 },
  enemyWeapon: 'none',
  armed: isLive,
};
