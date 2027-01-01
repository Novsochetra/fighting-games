import { SIGNAL_TYRANT_COLORS } from '../../../art/tyrant-colors.js';
import { WRATH } from '../../../data/enemies/signal-tyrant-beats.js';
import { shake } from '../../fx/camera-fx.js';
import { addRing } from '../../fx/effects.js';
import { passes, shareOf } from './duel.js';
import { faceHero, standOnFloor } from './place.js';
import { atRest } from './stand.js';

export function roar(game, boss) {
  const { glow } = SIGNAL_TYRANT_COLORS;
  addRing(game, { x: boss.x + boss.facing * 10, y: boss.y - 62, color: glow, big: true });
  shake(game, 5, 34);
  game.io.sfx('tyrantRoar', false, { x: boss.x });
}

export function playWrath(game, boss, act) {
  const { duel } = boss;
  if (act.age < 8) {
    faceHero(game, boss);
  }

  standOnFloor(game, boss);
  duel.pose = act.age < 8 || act.age > WRATH.calm ? atRest(duel) : ['signal', 0];
  duel.roar = Math.min(shareOf(act, 6, WRATH.roar), 1 - shareOf(act, WRATH.calm, WRATH.over));
  if (passes(act, WRATH.roar)) {
    roar(game, boss);
  }
}
