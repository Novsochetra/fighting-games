import { THRUST } from '../../../data/enemies/prism-hunter-beats.js';
import { THRUST_HIT } from '../../../data/enemies/prism-hunter-hits.js';
import { IS_UP, LANCE, THRUST_AT } from '../../../data/enemies/prism-hunter-places.js';
import { lerp } from '../../../lib/math.js';
import { heroNear } from '../../coop/heroes.js';
import { shake } from '../../fx/camera-fx.js';
import { addBurst } from '../../summons/bursts.js';
import { passes, shareOf } from './duel.js';
import { stoneChips } from './chips.js';
import { atRest, faceHero, footingOf, keepInside, standOnFloor } from './place.js';
import { strikeArea } from './strikes.js';

const STRIKES_FOR = 5;
// where the lance begins before his hips
const HAND = 14;

const isHigh = ({ level }) => level === 'high';

function aim(game, boss, act) {
  faceHero(game, boss);
  const hero = heroNear(game, boss.x);
  act.level = boss.y - footingOf(game, hero) > IS_UP ? 'high' : 'low';
  act.from = boss.x;
  act.to = keepInside(boss.duel, boss.x + boss.facing * THRUST_AT[act.level].lunges);
  act.tip = act.to + boss.facing * LANCE[act.level].ahead;
}

function reachOf(boss, { level, from, tip }) {
  const { from: low, to: high } = THRUST_AT[level];
  const hand = from + boss.facing * HAND;

  return {
    ...{ x: Math.min(hand, tip), y: boss.y - high },
    ...{ width: Math.abs(tip - hand), height: high - low },
  };
}

function showSign(boss, act) {
  const { duel } = boss;
  const { x, width } = reachOf(boss, act);
  const share = shareOf(act, 0, THRUST.lands);
  if (isHigh(act)) {
    const y = boss.y - LANCE.high.up;
    const legs = [{ from: { x, y }, to: { x: x + width, y } }];
    duel.light = { legs, stage: 'line', share };
  } else {
    duel.marks.push({ from: x, to: x + width, floor: boss.y, share, way: boss.facing });
  }
}

function poseOf(duel, act) {
  const drawn = isHigh(act) ? ['lance', 0] : ['leap', 0];
  const struck = isHigh(act) ? ['lance', 1] : ['lunge', 0];
  if (act.age < THRUST.lunges) {
    return drawn;
  }

  return act.age < THRUST.lifts ? struck : atRest(duel);
}

function burstOf(boss, act) {
  if (isHigh(act)) {
    const y = boss.y - LANCE.high.up;

    return { sprite: 'hunterThrust', x: act.tip, y, direction: boss.facing, behind: true };
  }

  return { sprite: 'hunterStab', x: act.tip, y: boss.y };
}

function strike(game, boss, act) {
  if (passes(act, THRUST.lands)) {
    stoneChips(game, { x: act.tip, y: boss.y, count: isHigh(act) ? 0 : 8, spread: 10 });
    addBurst(game, burstOf(boss, act));
    shake(game, 3, 12);
    game.io.sfx('hunterThrusts', false, { x: act.tip });
  }

  const area = reachOf(boss, act);
  strikeArea(game, {
    ...{ area, x: boss.x, direction: boss.facing, hit: THRUST_HIT, struck: act.struck },
  });
}

export function playThrust(game, boss, act) {
  act.struck ??= new Set();
  standOnFloor(game, boss);
  if (act.age < THRUST.lock) {
    aim(game, boss, act);
  }

  if (passes(act, 1)) {
    game.io.sfx('hunterDraws', false, { x: boss.x });
  }

  boss.x = lerp(act.from, act.to, shareOf(act, THRUST.lunges, THRUST.lands));
  boss.duel.pose = poseOf(boss.duel, act);
  if (act.age < THRUST.lands) {
    showSign(boss, act);
  } else if (act.age < THRUST.lands + STRIKES_FOR) {
    strike(game, boss, act);
  }
}
