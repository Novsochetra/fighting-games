import { COLORS } from '../../../art/colors.js';
import { END } from '../../../data/enemies/siege-brute-beats.js';
import { shareOver } from '../../../lib/math.js';
import { shake } from '../../fx/camera-fx.js';
import { showBanner } from '../../fx/effects.js';
import { releaseLoot } from '../../items/held-loot.js';
import { beginTick, duelOf } from './duel.js';
import { kickUp, rubble, smash, smoke, sparks } from './dust.js';
import { standOnFloor } from './place.js';

// how far from his middle he reaches as he lies there
const LIES = 84;
const GRAVITY = 1;

function poseAt(time) {
  if (time < END.struck) {
    return ['hurt', 0];
  }

  return ['ko', time < END.falls ? 0 : 1];
}

function stop(game, boss, duel) {
  Object.assign(duel, { acts: [], hidden: false, drops: 0 });
  game.projectiles = game.projectiles.filter(({ side }) => side !== 'enemy');
  game.floaters = [];
  sparks(game, { x: boss.x, y: boss.y - duel.above - 90, count: 20, spread: 20, up: 3 });
  game.io.sfx('siegeBreaks', false, { x: boss.x });
}

// beaten in the middle of his leap, he falls the rest of the way
function dropDown(game, { x, y, duel }) {
  if (!duel.above) {
    return;
  }

  duel.drops += GRAVITY;
  duel.above = Math.max(0, duel.above - duel.drops);
  if (!duel.above) {
    smash(game, { x, floor: y }, { half: 40, force: 7 });
    game.io.sfx('siegeLands', false, { x });
  }
}

function fall(game, { x, y }, time) {
  if (time === END.kneels) {
    rubble(game, { x, y, count: 8, spread: 30, up: 1.6 });
    shake(game, 4, 16);
    game.io.sfx('siegeSlumps', false, { x });
  }

  if (time === END.dims) {
    game.io.sfx('siegeDark', false, { x });
  }

  if (time === END.falls) {
    rubble(game, { x, y, count: 20, spread: 76, up: 3 });
    kickUp(game, { x, y }, LIES * 0.8);
    shake(game, 7, 34);
    game.io.sfx('siegeDies', false, { x });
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

export function endOfSiegeBrute(game, boss) {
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
  dropDown(game, boss);
  standOnFloor(game, boss, time < END.falls ? undefined : LIES);
  if (time > END.kneels && time < END.dark) {
    smoke(game, boss);
  }

  fall(game, boss, time);
  tell(game, boss, time);
  yielding.time++;
  if (yielding.time >= END.rest) {
    Object.assign(yielding, { phase: 'rest', time: 0 });
  }
}
