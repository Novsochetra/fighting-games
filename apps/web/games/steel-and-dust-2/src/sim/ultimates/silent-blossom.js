import { VIEW_WIDTH } from '../../config.js';
import { fxLength } from '../../data/fx-sprites.js';
import { SILENT_BLOSSOM } from '../../data/ultimates/silent-blossom.js';
import { shake } from '../fx/camera-fx.js';
import { addBurst } from '../summons/bursts.js';
import { cutFromAllSides, passThrough, vanish } from './blossom-cuts.js';
import {
  blossomFrame,
  CUTS_AT,
  FLICK_AT,
  isGone,
  LAND_ALL_AT,
  PASS_AT,
  SETTLE_AT,
  STILL_AT,
} from './blossom-timing.js';
import { middleOf } from './blow-rush.js';
import { endSlowMotion, finishUlt, hitEveryTarget, ultTargets } from './common.js';
import { keepThemUp, roadUnder } from './keep-up.js';
import { openShadowFan } from './ult-shadows.js';

const { goneAt, cutsTicks, reckoning, end } = SILENT_BLOSSOM;
const WHITE_TICKS = 5;
const TREMBLE_TICKS = 8;
const NET_UP = 62;
// px a tick the wind takes the petals of a raider's last cut
const PETAL_DRIFT = 1.6;

// a burst plays its strip out once it is held no more, and its first tick counts twice: it moves on
// in the tick it is added too
const heldFor = (sprite, ticks) => ticks - fxLength(sprite) + 2;

const screenMiddle = (game) => game.camera.x + VIEW_WIDTH / 2;

function holdThem(game, ticks) {
  for (const target of ultTargets(game)) {
    Object.assign(target, { hitstop: ticks, hitShake: 0 });
  }
}

// the dark end of the picture is on his side, and the moon behind them
function growTree(game, player) {
  holdThem(game, LAND_ALL_AT - STILL_AT);
  addBurst(game, {
    sprite: 'blossomroninTree',
    x: screenMiddle(game),
    y: roadUnder(game, player),
    direction: player.facing,
    behind: true,
    hold: heldFor('blossomroninTree', LAND_ALL_AT - STILL_AT),
  });
  game.io.sfx('heavyBlossomroninCharge');
}

function flick(game, player) {
  const y = roadUnder(game, player) - NET_UP;
  addBurst(game, {
    sprite: 'blossomroninCuts',
    x: screenMiddle(game),
    y,
    hold: heldFor('blossomroninCuts', cutsTicks),
  });
  for (const target of ultTargets(game)) {
    target.hitShake = TREMBLE_TICKS;
  }

  shake(game, 3, cutsTicks);
  game.io.sfx('sever');
}

function landEveryCut(game, player) {
  for (const target of ultTargets(game)) {
    const at = { ...middleOf(target), direction: player.facing };
    addBurst(game, { sprite: 'blossomroninBlast', ...at });
    addBurst(game, { sprite: 'blossomroninGone', ...at, drift: PETAL_DRIFT * player.facing });
  }

  hitEveryTarget(game, player, reckoning);
  player.blowRush.still = false;
  game.flashTime = WHITE_TICKS;
  shake(game, 6, 24);
  game.io.sfx('ultEnd');
}

const MOMENTS = {
  1: endSlowMotion,
  [goneAt]: vanish,
  [STILL_AT]: growTree,
  [FLICK_AT]: flick,
  [LAND_ALL_AT]: landEveryCut,
};

// [until this tick, what he does on each tick of it], in order
const PHASES = [
  [goneAt, (_game, player, time) => openShadowFan(player, time, player.ultFrame)],
  [CUTS_AT, () => {}],
  [PASS_AT, cutFromAllSides],
  [SETTLE_AT, passThrough],
  [STILL_AT, keepThemUp],
];

export function runSilentBlossom(game, player, time) {
  player.ultFrame = blossomFrame(time);
  player.vanished = isGone(time);
  MOMENTS[time]?.(game, player);
  PHASES.find(([until]) => time < until)?.[1](game, player, time);
  if (time >= end) {
    player.blowRush = null;
    finishUlt(player);
  }
}
