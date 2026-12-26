import { shedBlow, turnAside } from '../bosses/false-naga-plates.js';
import { ringsOut } from './exposed.js';
import { isShed } from './hit-damage.js';
import { playHitSound } from './hit-sound.js';

export function answerHit(game, hit, isHeld) {
  if (isHeld) {
    turnAside(game, hit);

    return;
  }

  playHitSound(game, hit, hit.move.hitstop);
  if (isShed(hit.target)) {
    shedBlow(game, hit);
  }
}

export function ringRest(game, target) {
  if (ringsOut(target)) {
    game.io.sfx('falseNagaStruck', false, { x: target.x });
  }
}
