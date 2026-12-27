import { CRIMSON_STORM } from '../../data/ultimates/crimson-storm.js';
import { applyHit } from '../combat/apply-hit.js';
import { playUltStrike } from '../combat/hit-sound.js';
import { shake } from '../fx/camera-fx.js';
import { footingAt } from '../stage/terrain.js';
import { addBurst } from '../summons/bursts.js';
import { endSlowMotion, finishUlt, hitEveryTarget, ultTargets } from './common.js';
import { moveAlong, rushSpot, rushTarget } from './rush-spot.js';
import { lightCuts, runCrossings, startCrossings } from './storm-crossings.js';
import { biteAll, haul, stormTargets } from './storm-pull.js';
import { struckTogether } from './storm-reach.js';
import {
  BITE_AT,
  CROSS_AT,
  CUT_AT,
  FALL_AT,
  HAUL_AT,
  HAULED_AT,
  KNEEL_AT,
  STORM_BLOWS,
  stormBlowAt,
  stormFrame,
  whirlFrame,
} from './storm-timing.js';
import { leaveUltShadow, openShadowFan } from './ult-shadows.js';

const { throwAt, blow: BLOW, reckoning } = CRIMSON_STORM;
// px from a raider he strikes it from, and how far on he goes with nobody there
const REACH = 24;
const STEP_ON = 10;
const STEP_TICKS = 3;
const FLASH_TICKS = 6;

function headFor(game, player, index) {
  const { storm } = player;
  const target = rushTarget(storm, index);
  storm.from = { x: player.x, y: player.y };
  storm.spot = rushSpot(game, player, { target, reach: REACH, stepOn: STEP_ON });
  player.facing = storm.spot.facing;
}

function throwChain(game, player) {
  player.storm = { targets: stormTargets(game, player), from: null, spot: null, crossings: [] };
  headFor(game, player, 0);
  game.io.sfx('heavyRedstormRelease');
}

function strike(game, player, target) {
  const x = target ? target.x : player.x + player.facing * REACH;
  playUltStrike(game, BLOW, x);
  for (const struck of struckTogether(game, player, target)) {
    const at = { x: struck.x, y: struck.y - 20 * struck.scale };
    applyHit(game, { attacker: player, target: struck, move: BLOW, ...at });
  }

  const y = target ? target.y - 20 * target.scale : player.y - 24;
  player.blowBursts.push({
    sprite: 'redstormBlast',
    x,
    y,
    facing: player.facing,
    born: game.tickCount,
  });
}

function runBlows(game, player, time) {
  const blow = stormBlowAt(time);
  if (time === blow.start) {
    headFor(game, player, STORM_BLOWS.indexOf(blow));
  }

  const since = time - blow.start;
  if (since < STEP_TICKS) {
    moveAlong(player, player.storm, (since + 1) / STEP_TICKS);
    leaveUltShadow(player);
  }

  if (time === blow.strikeAt) {
    strike(game, player, player.storm.spot.target);
  }
}

function holdThem(game, player) {
  player.y = footingAt(game.terrain, player.x);
  for (const target of ultTargets(game)) {
    Object.assign(target, { hitstop: FALL_AT - KNEEL_AT, hitShake: 0 });
  }
}

function turnCrimson(game) {
  game.flashTime = FLASH_TICKS;
  game.io.sfx('chargeMax');
}

function letThemFall(game, player) {
  for (const { x, y, scale } of ultTargets(game)) {
    addBurst(game, { sprite: 'redstormBlast', x, y: y - 20 * scale, scale: 1.4 });
  }

  hitEveryTarget(game, player, reckoning);
  shake(game, 6, 24);
  game.io.sfx('ultEnd');
}

const MOMENTS = {
  1: endSlowMotion,
  [throwAt]: throwChain,
  [BITE_AT]: biteAll,
  [CROSS_AT]: startCrossings,
  [KNEEL_AT]: holdThem,
  [CUT_AT]: turnCrimson,
  [FALL_AT]: letThemFall,
};

// [until this tick, what he does on each tick of it], in order
const PHASES = [
  [
    throwAt,
    (_game, player, time) => openShadowFan(player, time, ['storm_shade', whirlFrame(time)]),
  ],
  [HAUL_AT, () => {}],
  [HAULED_AT, haul],
  [CROSS_AT, runBlows],
  [KNEEL_AT, runCrossings],
  [CUT_AT, () => {}],
  [FALL_AT, lightCuts],
];

export function runCrimsonStorm(game, player, time) {
  player.ultFrame = stormFrame(time);
  MOMENTS[time]?.(game, player);
  PHASES.find(([until]) => time < until)?.[1](game, player, time);
  if (time >= CRIMSON_STORM.end) {
    player.storm = null;
    finishUlt(player);
  }
}
