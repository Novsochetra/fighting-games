import { COLORS } from '../../../art/colors.js';
import { GRAVITY_WARDEN_COLORS } from '../../../art/warden-colors.js';
import { END } from '../../../data/enemies/gravity-warden-beats.js';
import { shareOver, smoothstep } from '../../../lib/math.js';
import { shake } from '../../fx/camera-fx.js';
import { addRing, showBanner } from '../../fx/effects.js';
import { addSparks } from '../../fx/particles.js';
import { releaseLoot } from '../../items/held-loot.js';
import { beginTick, duelOf } from './duel.js';
import { glideTo, levelSpot, sinkDown } from './place.js';
import { RING_PIECES } from './ring.js';
import { settle } from './settle.js';
import { pebbles } from './dust.js';

const { glow, light } = GRAVITY_WARDEN_COLORS;
const ROLLS = 38;
const FLOATS = 74;
const LIES = 6;
const DRIFTS = { share: 0.14, most: 5 };

function poseAt(time) {
  if (time < END.struck) {
    return ['ko', 0];
  }

  return ['ko', time < END.falls ? 1 : 2];
}

function stop(game, boss, duel) {
  // in the middle of the court, clear of the gate he kept
  duel.last = { over: Infinity, x: levelSpot(game, duel, duel.middle) };
  Object.assign(duel, { acts: [], hidden: false, above: 0 });
  duel.sway = 0;
  game.projectiles = game.projectiles.filter(({ side }) => side !== 'enemy');
  game.floaters = [];
  game.io.sfx('wardenStops', false, { x: boss.x });
}

function fallOnHisChest(game, boss) {
  pebbles(game, { x: boss.x, y: boss.y, count: 18, spread: 52, up: 3 });
  shake(game, 7, 34);
  game.io.sfx('wardenFalls', false, { x: boss.x });
}

// what the towers light for him who won waits till his own last light is out
export const isGoingOut = (boss) =>
  Boolean(boss?.duel) && boss.yielding?.phase === 'ends' && boss.yielding.time < END.out;

// the ball that was his heart: null until it rolls free and once it has gone out like a star
export function lastLight(boss, time) {
  if (time < END.rolls || time >= END.out) {
    return null;
  }

  const rolled = smoothstep(shareOver([END.rolls, END.floats], time));
  const floated = smoothstep(shareOver([END.floats, END.out], time));

  return {
    x: boss.x + boss.facing * (12 + ROLLS * rolled),
    y: boss.y - LIES - FLOATS * floated,
    dims: shareOver([END.out - 24, END.out], time),
  };
}

function letLightGo(game, boss, time) {
  if (time === END.rolls) {
    game.io.sfx('wardenLastLight', false, { x: boss.x });
  }

  if (time === END.out - 1) {
    const { x, y } = lastLight(boss, time);
    addSparks(game, { x, y, count: 18, color: glow, speed: 2 });
    addRing(game, { x, y, color: light });
    game.io.sfx('wardenStar', false, { x });
  }
}

const fallenAt = (time) =>
  Math.min(RING_PIECES, Math.max(0, Math.floor((time - END.rings) / END.between) + 1));

function tell(game, boss, time) {
  if (time === END.told) {
    showBanner(game, { text: boss.def.yields.banner, color: COLORS.gold, time: 110, low: true });
  }

  if (time === END.loot) {
    releaseLoot(game, boss);
  }
}

export function endOfWarden(game, boss) {
  const { yielding } = boss;
  const duel = duelOf(game, boss);
  if (yielding.phase === 'rest') {
    yielding.time++;
    return;
  }

  const { time } = yielding;
  if (time === 0) {
    stop(game, boss, duel);
  }

  beginTick(duel);
  Object.assign(duel, { pose: poseAt(time), mood: 'down' });
  duel.dark = shareOver([END.dims, END.dark], time);
  duel.lastLight = lastLight(boss, time);
  if (time >= END.sinks) {
    sinkDown(game, boss, duel.last);
  } else if (time >= END.drifts) {
    glideTo(boss, { x: duel.last.x }, DRIFTS);
  }

  if (time === END.falls) {
    fallOnHisChest(game, boss);
  }

  letLightGo(game, boss, time);
  settle(game, boss, { down: fallenAt(time) });
  tell(game, boss, time);
  yielding.time++;
  if (yielding.time >= END.rest) {
    Object.assign(yielding, { phase: 'rest', time: 0 });
  }
}
