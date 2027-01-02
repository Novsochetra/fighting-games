import { HOP } from '../../../data/enemies/prism-hunter-beats.js';
import { lerp } from '../../../lib/math.js';
import { heroNear } from '../../coop/heroes.js';
import { passes, shareOf } from './duel.js';
import { pound } from './chips.js';
import { atRest, faceHero, keepInside, standOnFloor } from './place.js';

const HIGH = 46;
const STAYS_WITHIN = 30;

// his place is at the side of the floor the hero is not on, so all of the floor lies before his lance
export function placeAcross({ duel }, heroX) {
  return keepInside(duel, heroX < duel.middle ? duel.right : duel.left);
}

function leaveFloor(game, boss, act) {
  if (passes(act, HOP.leaves)) {
    pound(game, { x: boss.x, floor: boss.y }, { half: 20, force: 1 });
    game.io.sfx('hunterHops', false, { x: boss.x });
  }
}

export function playHop(game, boss, act) {
  const { duel } = boss;
  act.from ??= boss.x;
  act.to ??= placeAcross(boss, heroNear(game, boss.x).x);
  faceHero(game, boss);
  standOnFloor(game, boss);
  if (Math.abs(act.to - act.from) < STAYS_WITHIN) {
    duel.pose = atRest(duel);
    return;
  }

  const share = shareOf(act, HOP.leaves, HOP.lands);
  leaveFloor(game, boss, act);
  boss.x = lerp(act.from, act.to, share);
  duel.above = HIGH * 4 * share * (1 - share);
  duel.pose = share > 0 && share < 1 ? ['leap', 1] : ['leap', 0];
  if (passes(act, HOP.lands)) {
    pound(game, { x: boss.x, floor: boss.y }, { half: 24, force: 2 });
    game.io.sfx('hunterStep', false, { x: boss.x });
  }
}
