import { VIEW_WIDTH } from '../../config.js';
import { THOUSAND_CUTS } from '../../data/ultimates/thousand-cuts.js';
import { randomBetween } from '../../lib/math.js';
import { themeOf } from '../fighters/hero-colors.js';
import { shake } from '../fx/camera-fx.js';
import { addScreenCut } from '../fx/effects.js';
import { swingCarving } from '../summons/carvings.js';
import { severCut } from '../summons/hanging-cuts.js';
import { runBladeWave } from './blade-wave.js';
import { finishUlt } from './common.js';
import { runPass, startPasses } from './cut-passes.js';
import { passFrame, PASSES_END } from './cut-timing.js';
import { runLeap } from './temple-leap.js';

const { poseTicks, passesAt, releaseAt, leapAt, chopAt, end } = THOUSAND_CUTS;
const BLAZE_FRAMES = [2, 3, 4];
const BLAZE_TICKS = 6;
// ticks after the chop until each frame of him over the blade gives way to the next: the blade driven
// in, kneeling on it, lifting his head, drawing it out; the last, standing, holds to the end
const PLANT_ENDS = [11, 24, 34, 43];
const MOTE_EVERY = 3;
// the great slash crosses the field at chest height, rising a little to the right
const SCREEN_CUT_ANGLE = -0.18;
const SCREEN_CUT_HEIGHT = 30;

function plantedFrame(since) {
  const frame = PLANT_ENDS.findIndex((plantEnd) => since < plantEnd);

  return ['blade_plant', 1 + (frame < 0 ? PLANT_ENDS.length : frame)];
}

// his frames: raising the dav (0-1) and its blade blazing (2-4) through the cut-in, the passes in
// his own sword strips, the dav lowered while he waits, the leap (5) and the drop with the dav over
// his head, then the dav driven into the road, where he kneels on it and stands up
export function cutsFrame(time) {
  if (time < poseTicks * 2) {
    return ['ult', Math.floor(time / poseTicks)];
  }

  if (time < passesAt) {
    return ['ult', BLAZE_FRAMES[Math.floor(time / BLAZE_TICKS) % BLAZE_FRAMES.length]];
  }

  if (time < leapAt) {
    return passFrame(time);
  }

  if (time < chopAt) {
    return time < (leapAt + chopAt) / 2 ? ['ult', 5] : ['blade_plant', 0];
  }

  return plantedFrame(time - chopAt);
}

// gold rises off him while the dav's blade blazes
function blaze(game, player) {
  const theme = themeOf(game, player);
  game.particles.push({
    kind: 'mote',
    x: player.x + randomBetween(-16, 16),
    y: player.y - randomBetween(0, 40),
    vx: 0,
    vy: -randomBetween(0.6, 1.3),
    life: 26,
    maxLife: 26,
    color: game.tickCount % 2 ? theme.blade : theme.spark,
  });
}

// every cut he left lands at once, one great slash across the field, and every carving swings with
// him
function release(game, player) {
  for (const summon of game.summons) {
    if (summon.kind === 'hangingCut') {
      severCut(game, summon, { from: player, move: THOUSAND_CUTS.sever });
    }

    if (summon.kind === 'carving') {
      swingCarving(summon);
    }
  }

  const x = game.camera.x + VIEW_WIDTH / 2;
  const color = themeOf(game, player).blade;
  addScreenCut(game, { x, y: player.y - SCREEN_CUT_HEIGHT, angle: SCREEN_CUT_ANGLE, color });
  game.flashTime = 6;
  shake(game, 4, 14);
  game.io.sfx('sever');
}

function runPasses(game, player, time) {
  if (time === passesAt) {
    startPasses(game, player);
  }

  if (time >= passesAt && time < PASSES_END) {
    runPass(game, player, time);
  }

  if (time === releaseAt) {
    release(game, player);
  }
}

export function runThousandCuts(game, player, time) {
  player.ultFrame = cutsFrame(time);
  if (time >= poseTicks * 2 && time < passesAt && time % MOTE_EVERY === 0) {
    blaze(game, player);
  }

  runPasses(game, player, time);
  if (time >= leapAt && time <= chopAt) {
    runLeap(game, player, time);
  }

  if (time >= leapAt) {
    runBladeWave(game, player, time);
  }

  if (time >= end) {
    Object.assign(player, { cuts: null, leap: null, wave: null });
    finishUlt(player);
  }
}
