import { WRATH } from '../../../data/enemies/prism-hunter-beats.js';
import { shake } from '../../fx/camera-fx.js';
import { addBurst } from '../../summons/bursts.js';
import { passes, shareOf } from './duel.js';
import { crackMirror } from './mirrors.js';
import { atRest, faceHero, standOnFloor } from './place.js';

// the one in the middle of the three
const CRACKS = 1;

export function cry(game, boss) {
  addBurst(game, {
    sprite: 'hunterCry',
    x: boss.x + boss.facing * 2,
    y: boss.y - 74,
    behind: true,
  });
  shake(game, 4, 30);
  game.io.sfx('hunterCries', false, { x: boss.x });
}

export function playWrath(game, boss, act) {
  const { duel } = boss;
  faceHero(game, boss);
  standOnFloor(game, boss);
  duel.pose = act.age < WRATH.shakes || act.age > WRATH.calm ? atRest(duel) : ['call', 0];
  duel.blaze = act.age < WRATH.cracks ? shareOf(act, WRATH.shakes, WRATH.cracks) : 0;
  if (passes(act, WRATH.shakes)) {
    duel.shakes = true;
  }

  if (passes(act, WRATH.cracks)) {
    duel.cracked = CRACKS;
    crackMirror(game, duel.mirrors[CRACKS]);
    cry(game, boss);
  }
}
