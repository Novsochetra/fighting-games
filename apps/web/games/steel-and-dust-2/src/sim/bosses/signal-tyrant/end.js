import { COLORS } from '../../../art/colors.js';
import { END } from '../../../data/enemies/signal-tyrant-beats.js';
import { shareOver } from '../../../lib/math.js';
import { shake } from '../../fx/camera-fx.js';
import { showBanner } from '../../fx/effects.js';
import { releaseLoot } from '../../items/held-loot.js';
import { beginTick, duelOf } from './duel.js';
import { chips, lightChips } from './dust.js';
import { glideTo, standOnFloor } from './place.js';
import { turnSlab } from './slab.js';

// where he falls: on the solid floor by the dig, clear of the keeper and of the gate
const FALLS_AT = 74;

function poseAt(time) {
  if (time < END.struck) {
    return ['hurt', 0];
  }

  return ['ko', time < END.falls ? 0 : 1];
}

function stop(game, boss, duel) {
  Object.assign(duel, { acts: [], hidden: false, above: 0, digTime: 0 });
  duel.falls = { from: duel.left + FALLS_AT, to: duel.right - FALLS_AT * 2 };
  game.projectiles = game.projectiles.filter(({ side }) => side !== 'enemy');
  game.floaters = [];
  lightChips(game, { x: boss.x, y: boss.y - 60, count: 20, spread: 20, up: 3 });
  game.io.sfx('tyrantStops', false, { x: boss.x });
}

function letGo(game, duel, time) {
  const { crown, masts, keeper } = duel.places;
  if (time === END.out) {
    duel.silent = true;
    shake(game, 2, 20);
    lightChips(game, { x: crown.x, y: crown.y, count: 14, spread: 40 });
    masts.forEach(({ x, y }) => lightChips(game, { x, y, count: 6 }));
    game.io.sfx('tyrantSilent', false, { x: crown.x });
  }

  duel.eyes = shareOver([0, END.struck], time) - shareOver([END.out, END.freed], time);
  if (time === END.freed) {
    game.io.sfx('tyrantFreed', false, { x: keeper.x });
  }
}

function fall(game, boss, time) {
  if (time === END.kneels) {
    chips(game, { x: boss.x, y: boss.y, count: 8, spread: 30, up: 1.6 });
    shake(game, 4, 16);
    game.io.sfx('tyrantSlumps', false, { x: boss.x });
  }

  if (time === END.falls) {
    chips(game, { x: boss.x, y: boss.y, count: 18, spread: 52, up: 3 });
    shake(game, 7, 34);
    game.io.sfx('tyrantDies', false, { x: boss.x });
  }
}

function tell(game, boss, time) {
  if (time === END.told) {
    showBanner(game, { text: boss.def.yields.banner, color: COLORS.gold, time: 110, low: true });
  }

  if (time === END.loot) {
    releaseLoot(game, boss);
  }
}

export function endOfTyrant(game, boss) {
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
  duel.pose = poseAt(time);
  duel.lit = 1 - shareOver([END.dims, END.dark], time);
  glideTo(boss, { x: Math.min(Math.max(boss.x, duel.falls.from), duel.falls.to) }, { most: 2 });
  standOnFloor(game, boss);
  turnSlab(duel.slab);
  fall(game, boss, time);
  letGo(game, duel, time);
  duel.crown *= 0.97;
  duel.masts *= 0.97;
  tell(game, boss, time);
  yielding.time++;
  if (yielding.time >= END.rest) {
    Object.assign(yielding, { phase: 'rest', time: 0 });
  }
}
