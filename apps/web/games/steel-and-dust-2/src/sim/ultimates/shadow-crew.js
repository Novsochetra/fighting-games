import { SHADOW_CREW } from '../../data/ultimates/shadow-crew.js';
import { clamp } from '../../lib/math.js';
import { heroIdOf } from '../coop/heroes.js';
import { arenaBounds } from '../fighters/arena-bounds.js';
import { bodyPoint } from '../fighters/body-point.js';
import { shake } from '../fx/camera-fx.js';
import { addDust } from '../fx/particles.js';
import { groundAt } from '../stage/terrain.js';
import { addBurst } from '../summons/bursts.js';
import { castFireShadow } from '../summons/fire-shadows.js';
import { finishUlt, hitEveryTarget } from './common.js';
import { crewTarget, fireImage, runCrewRush, startCrewRush } from './crew-rush.js';
import {
  crewFrame,
  crewLift,
  crewStrikeAt,
  DIVE_AT,
  KICK_UP_AT,
  LAND_AT,
  SPIN_AT,
  WAVE_AT,
} from './crew-timing.js';

const { rushAt, crew, blackTicks, diveTicks, diveReach } = SHADOW_CREW;
const FLAME_AT = { ahead: 7, up: 22 };
const COMET_AT = { ahead: 20, up: 8 };
const FLAME_EVERY = 12;
const RING_EVERY = 8;
const IMAGE_EVERY = 3;
const WAVE_BEHIND = 12;
const BEAMS_SCALE = 2.4;
// with nobody left standing his shadows strike the air this far either side of him
const EMPTY_REACH = 30;

// slow motion runs one tick in three, which would hold the screen in its black for over a second
function endSlowMotion(game) {
  game.slowMotion = 0;
}

function lightFist(game, player) {
  const at = bodyPoint(player, FLAME_AT);
  addBurst(game, { sprite: 'breakspinFlame', ...at, scale: 1.2 });
}

function callCrew(game, player) {
  player.y = groundAt(game.terrain, player.x);
  crew.forEach((sprite, index) => {
    const direction = index % 2 ? -1 : 1;
    castFireShadow(game, {
      hero: heroIdOf(game, player),
      x: player.x - direction * EMPTY_REACH,
      y: player.y,
      direction,
      sprite,
      strikeAt: crewStrikeAt(index) - SPIN_AT,
      hit: SHADOW_CREW.shadow,
      target: crewTarget(player, index),
      paint: index,
    });
  });
}

function spin(game, player, time) {
  if (time === SPIN_AT) {
    callCrew(game, player);
  }

  if ((time - SPIN_AT) % RING_EVERY === 0) {
    const ring = { sprite: 'breakspinRing', scale: 1, direction: player.facing };
    addBurst(game, { ...ring, ...bodyPoint(player, { up: 24 }) });
  }
}

function kickUp(game, player) {
  hitEveryTarget(game, player, SHADOW_CREW.kickUp);

  const sweep = { sprite: 'breakspinArc', scale: 1.1, direction: player.facing };
  addBurst(game, { ...sweep, ...bodyPoint(player, { ahead: 14, up: 34 }) });
}

function fly(game, player, time) {
  if (time === DIVE_AT) {
    const follow = { fighter: player, at: COMET_AT, loop: [0, 2], whileStrip: 'meteor_slash' };
    const at = bodyPoint(player, COMET_AT);
    addBurst(game, { sprite: 'breakspinComet', ...at, scale: 1, follow });
  }

  if (time > DIVE_AT) {
    const { min, max } = arenaBounds(game, player);
    player.x = clamp(player.x + (player.facing * diveReach) / diveTicks, min, max);
  }

  player.y = groundAt(game.terrain, player.x) - crewLift(time);
  if (time % IMAGE_EVERY === 0) {
    fireImage(player, time / IMAGE_EVERY);
  }
}

function land(game, player) {
  player.y = groundAt(game.terrain, player.x);
  hitEveryTarget(game, player, SHADOW_CREW.landing);
  player.hitstop = blackTicks;

  // the last raider down slows the world, so it waits for the wave
  player.crewRush.slowMotion = game.slowMotion;
  endSlowMotion(game);

  const foot = bodyPoint(player, { ahead: 17, up: 4 });
  // the picture holds one side of the fan alone, so a turned copy lights the other
  for (const direction of [-player.facing, player.facing]) {
    addBurst(game, {
      sprite: 'breakspinBeams',
      ...foot,
      scale: BEAMS_SCALE,
      direction,
      behind: true,
    });
  }

  shake(game, 5, blackTicks);
  game.io.sfx('boom');
}

function burnRoad(game, player) {
  hitEveryTarget(game, player, SHADOW_CREW.wave);
  game.slowMotion = Math.max(game.slowMotion, player.crewRush.slowMotion);

  const at = bodyPoint(player, { ahead: -WAVE_BEHIND });
  addBurst(game, {
    sprite: 'breakspinWave',
    ...at,
    scale: 1.5,
    direction: player.facing,
    behind: true,
  });

  addDust(game, { x: player.x, y: player.y, count: 12 });
  shake(game, 6, 24);
  game.io.sfx('ultEnd');
}

const MOMENTS = {
  1: endSlowMotion,
  [rushAt]: startCrewRush,
  [KICK_UP_AT]: kickUp,
  [LAND_AT]: land,
  [WAVE_AT]: burnRoad,
};

function kindle(game, player, time) {
  if (time % FLAME_EVERY === 0) {
    lightFist(game, player);
  }
}

// [until this tick, what he does on each tick of it], in order
const PHASES = [
  [rushAt, kindle],
  [SPIN_AT, runCrewRush],
  [KICK_UP_AT, spin],
  [KICK_UP_AT + 1, () => {}],
  [LAND_AT, fly],
];

export function runShadowCrew(game, player, time) {
  player.ultFrame = crewFrame(time);
  MOMENTS[time]?.(game, player);
  PHASES.find(([until]) => time < until)?.[1](game, player, time);
  if (time >= SHADOW_CREW.end) {
    player.crewRush = null;
    finishUlt(player);
  }
}
