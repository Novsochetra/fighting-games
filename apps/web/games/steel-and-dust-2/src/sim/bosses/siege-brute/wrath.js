import { WRATH } from '../../../data/enemies/siege-brute-beats.js';
import { shake } from '../../fx/camera-fx.js';
import { passes } from './duel.js';
import { kickUp, smoke, vent } from './dust.js';
import { faceHero, keepInside, standOnFloor } from './place.js';
import { atRest } from './stand.js';

const REELS = 0.7;

export function roar(game, boss) {
  vent(game, boss);
  kickUp(game, boss, 46);
  shake(game, 5, 34);
  game.io.sfx('siegeRoars', false, { x: boss.x });
}

export function playWrath(game, boss, act) {
  const { duel } = boss;
  standOnFloor(game, boss);
  if (act.age < WRATH.reels) {
    duel.pose = ['hurt', 0];
    boss.x = keepInside(duel, boss.x - boss.facing * REELS);
    return;
  }

  const isRoaring = act.age < WRATH.calm;
  duel.pose = isRoaring ? ['tank', 0] : atRest(duel);
  if (isRoaring) {
    faceHero(game, boss);
    smoke(game, boss);
  }

  if (passes(act, WRATH.roar)) {
    roar(game, boss);
  }

  duel.shivers = act.age >= WRATH.roar && isRoaring ? 1 : 0;
}
