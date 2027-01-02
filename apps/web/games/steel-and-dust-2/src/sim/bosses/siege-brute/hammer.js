import { HAMMER, HAMMER_AT } from '../../../data/enemies/siege-brute-beats.js';
import { HAMMER_HIT } from '../../../data/enemies/siege-brute-hits.js';
import { heroNear } from '../../coop/heroes.js';
import { releaseWave } from '../../hazards/siege-brute-wave.js';
import { groundAt } from '../../stage/terrain.js';
import { columnOver } from '../duel-dust.js';
import { sideWithRoom } from '../duel-place.js';
import { strikeHeroes } from '../strike-heroes.js';
import { passes, shareOf } from './duel.js';
import { smash, swingLight } from './dust.js';
import { hammerPose } from './fist-poses.js';
import { keepInside, standOnFloor } from './place.js';

const STRIKES_FOR = 4;
const WAVE_AHEAD = 20;

// the mark goes with the hero as far as one stride of his reaches, so it lies where the fist will come down
function aim(game, boss, act) {
  const { ahead, lunges } = HAMMER_AT;
  const hero = heroNear(game, boss.x);
  act.side ??= sideWithRoom(boss, hero.x, { reach: ahead, keepInside });
  boss.facing = -act.side;
  const wanted = keepInside(boss.duel, hero.x + act.side * ahead);
  act.from = boss.x;
  act.to = boss.x + Math.max(-lunges, Math.min(lunges, wanted - boss.x));
  act.x = act.to + boss.facing * ahead;
  act.floor = groundAt(game.terrain, act.x);
}

export const hammerBlow = (act) =>
  act.age >= HAMMER.lands && act.age < HAMMER.lands + STRIKES_FOR
    ? columnOver(act, HAMMER_AT)
    : null;

function comeDown(game, boss, act) {
  if (passes(act, HAMMER.lands)) {
    smash(game, act, { half: HAMMER_AT.half, force: 6 });
    game.io.sfx('siegeHits', false, { x: act.x });
    releaseWave(game, { x: act.x + boss.facing * WAVE_AHEAD, direction: boss.facing });
  }

  const area = hammerBlow(act);
  if (area) {
    const { struck } = act;
    strikeHeroes(game, { area, x: act.x, direction: boss.facing, hit: HAMMER_HIT, struck });
  }
}

export function playHammer(game, boss, act) {
  const { duel } = boss;
  act.struck ??= new Set();
  if (act.age < HAMMER.lock) {
    aim(game, boss, act);
  } else {
    boss.x = act.from + (act.to - act.from) * shareOf(act, HAMMER.lock, HAMMER.lands);
  }

  if (passes(act, HAMMER.up)) {
    game.io.sfx('siegeLifts', false, { x: boss.x });
  }

  if (passes(act, HAMMER.swings)) {
    swingLight(game, boss);
  }

  standOnFloor(game, boss);
  duel.pose = hammerPose(duel, act);
  if (act.age < HAMMER.lands) {
    const share = shareOf(act, 0, HAMMER.lands);
    const isLoose = act.age < HAMMER.lock;
    duel.marks.push({ x: act.x, floor: act.floor, half: HAMMER_AT.half, share, isLoose });
  }

  comeDown(game, boss, act);
}
