import { shedBlow, turnAside } from '../bosses/false-naga-plates.js';
import { ringsOut } from './exposed.js';
import { isShed } from './hit-damage.js';
import { playHitSound } from './hit-sound.js';

// a blow at one who is `held` (bosses/held.js) glances off his plates, if he has any
export function answerHit(game, hit, held) {
  if (held && hit.target.def.shedsBlows) {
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
