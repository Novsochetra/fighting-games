import { VIEW_WIDTH } from '../../config.js';
import { THOUSAND_CUTS } from '../../data/ultimates/thousand-cuts.js';
import { themeOf } from '../fighters/hero-colors.js';
import { shake } from '../fx/camera-fx.js';
import { addScreenCut } from '../fx/effects.js';
import { severCut } from '../summons/hanging-cuts.js';
import { swingLightCopy } from '../summons/light-copies.js';
import { finishUlt } from './common.js';
import { runPass, startPasses } from './cut-passes.js';
import { cutsFrame, PASSES_END } from './cut-timing.js';
import { runLightRoad, startLightRoad } from './light-road.js';
import { openShadowFan } from './ult-shadows.js';
import { startWheelLeap, wheelThrough } from './wheel-leap.js';

const { passesAt, releaseAt, leapAt, landAt, end } = THOUSAND_CUTS;
// the great slash crosses the field at chest height, rising a little to the right
const SCREEN_CUT_ANGLE = -0.18;
const SCREEN_CUT_HEIGHT = 30;

// every cut he left lands at once, one great slash across the field, and every copy swings with him
function release(game, player) {
  for (const summon of game.summons) {
    if (summon.kind === 'hangingCut') {
      severCut(game, summon, { from: player, move: THOUSAND_CUTS.sever });
    }

    if (summon.kind === 'lightCopy') {
      swingLightCopy(summon);
    }
  }

  const x = game.camera.x + VIEW_WIDTH / 2;
  const color = themeOf(game, player).blade;
  addScreenCut(game, { x, y: player.y - SCREEN_CUT_HEIGHT, angle: SCREEN_CUT_ANGLE, color });
  game.flashTime = 6;
  shake(game, 4, 14);
  game.io.sfx('sever');
}

const MOMENTS = {
  [passesAt]: startPasses,
  [releaseAt]: release,
  [leapAt]: startWheelLeap,
  [landAt]: startLightRoad,
};

const waits = () => {};

// [until this tick, what he does on each tick of it], in order
const PHASES = [
  [passesAt, (_game, player, time) => openShadowFan(player, time, ['ult', 1])],
  [PASSES_END, runPass],
  [leapAt, waits],
  [landAt, wheelThrough],
  [end, runLightRoad],
];

export function runThousandCuts(game, player, time) {
  player.ultFrame = cutsFrame(time);
  MOMENTS[time]?.(game, player);
  PHASES.find(([until]) => time < until)?.[1](game, player, time);
  if (time >= end) {
    Object.assign(player, { cuts: null, leap: null, light: null });
    finishUlt(player);
  }
}
