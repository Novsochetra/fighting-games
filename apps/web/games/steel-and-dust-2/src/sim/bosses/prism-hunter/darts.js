import { DARTS } from '../../../data/enemies/prism-hunter-beats.js';
import { DARTS_AT } from '../../../data/enemies/prism-hunter-places.js';
import { clamp } from '../../../lib/math.js';
import { heroNear } from '../../coop/heroes.js';
import { hangDart } from '../../hazards/prism-hunter-dart.js';
import { passes } from './duel.js';
import { atRest, faceHero, standOnFloor } from './place.js';

const EDGE = 14;
const LOWERS = 40;

export function rowOfDarts({ duel, facing }, heroX) {
  const { count, apart, before } = DARTS_AT;
  const long = (count - 1) * apart;
  const ends = [duel.left + EDGE, duel.right - EDGE];
  const [low, high] = facing > 0 ? [ends[0], ends[1] - long] : [ends[0] + long, ends[1]];
  const first = clamp(heroX - facing * before, low, high);

  return Array.from({ length: count }, (_, i) => first + facing * i * apart);
}

export function playDarts(game, boss, act) {
  const { duel } = boss;
  standOnFloor(game, boss);
  if (act.age < DARTS.hangs) {
    faceHero(game, boss);
  }

  const lowered = DARTS.sweeps + LOWERS;
  duel.pose = ['call', act.age < DARTS.sweeps ? 0 : 1];
  if (act.age >= lowered) {
    duel.pose = atRest(duel);
  }

  if (passes(act, DARTS.hangs)) {
    const row = rowOfDarts(boss, heroNear(game, boss.x).x);
    row.forEach((x, i) => hangDart(game, { x, waits: waitOf(duel, i), place: i }));
    game.io.sfx('hunterCalls', false, { x: boss.x });
  }

  if (passes(act, DARTS.sweeps)) {
    game.io.sfx('hunterSweeps', false, { x: boss.x });
  }
}

// how long a dart hangs there, in ticks of the game: once he is roused his own run faster
function waitOf({ pace }, i) {
  return Math.round((DARTS.first - DARTS.hangs + i * DARTS.between) / pace);
}
