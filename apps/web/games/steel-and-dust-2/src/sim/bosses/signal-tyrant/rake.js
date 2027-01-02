import { RAKE, RAKE_AT } from '../../../data/enemies/signal-tyrant-beats.js';
import { RAKE_HIT } from '../../../data/enemies/signal-tyrant-hits.js';
import { heroNear } from '../../coop/heroes.js';
import { columnOver } from '../duel-dust.js';
import { sideWithRoom } from '../duel-place.js';
import { strikeHeroes } from '../strike-heroes.js';
import { passes, shareOf } from './duel.js';
import { pound } from './dust.js';
import { keepInside, rowAt, standOnFloor } from './place.js';
import { atRest } from './stand.js';

const STRIKES_FOR = 4;
const STAYS = 20;
const LEAVES = 30;

function poseOf(duel, { age }) {
  if (age < RAKE.up) {
    return ['rake', 0];
  }

  if (age < RAKE.lands - 4) {
    return ['rake', 1];
  }

  if (age < RAKE.lands) {
    return ['rake', 2];
  }

  if (age < RAKE.lands + STAYS) {
    return ['rake', 3];
  }

  return age < RAKE.lands + LEAVES ? ['rake', 0] : atRest(duel);
}

// the mark goes with the hero as far as one stride of his reaches, so it lies where the claw will come down
function aim(game, boss, act) {
  const { ahead, lunges } = RAKE_AT;
  const hero = heroNear(game, boss.x);
  act.side ??= sideWithRoom(boss, hero.x, { reach: ahead, keepInside });
  boss.facing = -act.side;
  const wanted = keepInside(boss.duel, hero.x + act.side * ahead);
  const gap = Math.max(-lunges, Math.min(lunges, wanted - boss.x));
  act.from = boss.x;
  act.to = boss.x + gap;
  act.x = act.to + boss.facing * ahead;
  act.floor = rowAt(game, act.x);
}

function comeDown(game, boss, act) {
  if (passes(act, RAKE.lands)) {
    pound(game, act, { half: RAKE_AT.half, force: 5 });
    game.io.sfx('tyrantRakes', false, { x: act.x });
  }

  if (act.age >= RAKE.lands && act.age < RAKE.lands + STRIKES_FOR) {
    const area = columnOver(act, RAKE_AT);
    const { struck } = act;
    strikeHeroes(game, { area, x: act.x, direction: boss.facing, hit: RAKE_HIT, struck });
  }
}

export function playRake(game, boss, act) {
  const { duel } = boss;
  act.struck ??= new Set();
  if (act.age < RAKE.lock) {
    aim(game, boss, act);
  }

  if (passes(act, RAKE.up)) {
    game.io.sfx('tyrantClaw', false, { x: boss.x });
  }

  if (act.age >= RAKE.strides && act.from !== act.to) {
    const share = shareOf(act, RAKE.strides, RAKE.lands);
    boss.x = act.from + (act.to - act.from) * share;
  }

  standOnFloor(game, boss);
  duel.pose = poseOf(duel, act);
  if (act.age < RAKE.lands) {
    const share = shareOf(act, 0, RAKE.lands);
    duel.marks.push({ x: act.x, floor: act.floor, half: RAKE_AT.half, share });
  }

  comeDown(game, boss, act);
}
