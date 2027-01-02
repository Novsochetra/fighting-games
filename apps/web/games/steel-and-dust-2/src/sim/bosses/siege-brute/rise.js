import { CRUSH_AT, RISE } from '../../../data/enemies/siege-brute-beats.js';
import { shake } from '../../fx/camera-fx.js';
import { showBossCard } from '../../stage/spawn-enemy.js';
import { SKY } from './crush.js';
import { passes, shareOf } from './duel.js';
import { rubble, smash } from './dust.js';
import { afterBlow } from './fist-poses.js';
import { faceHero, rowUnder } from './place.js';
import { atRest } from './stand.js';
import { roar } from './wrath.js';

// he comes down on the open floor right of the middle, where the whole court sees him
const RIGHT_OF_MIDDLE = 46;
const STILL = 16;

function fallIn(game, boss, act) {
  const { duel } = boss;
  const x = duel.middle + RIGHT_OF_MIDDLE;
  const floor = rowUnder(game, x);
  Object.assign(boss, { x, y: floor });
  duel.above = SKY * (1 - shareOf(act, RISE.falls, RISE.lands));
  if (act.age >= RISE.shakes && act.age < RISE.lands) {
    const share = shareOf(act, RISE.shakes, RISE.lands);
    duel.marks.push({ x, floor, half: CRUSH_AT.half, share });
  }

  if (passes(act, RISE.shakes)) {
    shake(game, 2, 40);
    game.io.sfx('siegeFalls', false, { x });
  }

  if (passes(act, RISE.lands)) {
    smash(game, { x, floor }, { half: 44, force: 8 });
    rubble(game, { x, y: floor, count: 24, spread: 50, up: 4 });
    game.io.sfx('siegeLands', false, { x });
  }
}

function poseOf(duel, { age }) {
  if (age < RISE.lands) {
    return ['fall', 0];
  }

  if (age < RISE.named) {
    return afterBlow(duel, age - RISE.lands);
  }

  return age > RISE.over - STILL ? atRest(duel) : ['tank', 0];
}

export function playRise(game, boss, act) {
  const { duel } = boss;
  duel.hidden = act.age < RISE.falls;
  fallIn(game, boss, act);
  faceHero(game, boss);
  duel.pose = poseOf(duel, act);
  if (passes(act, RISE.named)) {
    boss.shown = true;
    showBossCard(game, boss);
    roar(game, boss);
  }
}
