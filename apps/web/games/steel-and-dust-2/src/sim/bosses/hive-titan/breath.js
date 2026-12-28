import { BREATH } from '../../../data/enemies/hive-titan-beats.js';
import { heroesOf, inFight } from '../../coop/heroes.js';
import { nudge } from '../../fighters/terrain-motion.js';
import { shake } from '../../fx/camera-fx.js';
import { FACE_LOW, easeTo, passes, shareOf } from './duel.js';
import { show } from './poses.js';
import { BITE_HIT, pebbles, strikeHeroes } from './strikes.js';

const DAMAGE = 16;
// a little slower than a hero runs, so who runs from him gets away and who only walks does not
const PULL = 1.5;
const FULL_AFTER = 26;
export const BITE_HALF = 34;
const BITE_TALL = 56;
const GRIP = 78;

function bendDown(duel) {
  Object.assign(duel.want, { y: duel.floor - FACE_LOW });
  for (const hand of duel.hands) {
    show(hand, 'fist');
    easeTo(hand, { x: duel.face.x + hand.side * GRIP, y: duel.floor }, { share: 0.14, most: 7 });
  }
}

function pullHeroes(game, { face }, act) {
  const strength = PULL * shareOf(act, BREATH.pull, BREATH.pull + FULL_AFTER);
  for (const hero of heroesOf(game).filter(inFight)) {
    const away = face.x - hero.x;
    if (hero.hitstop === 0 && Math.abs(away) > 3) {
      nudge(game.terrain, hero, Math.sign(away) * strength);
    }
  }
}

function bite(game, duel) {
  const { x } = duel.face;
  const area = {
    x: x - BITE_HALF,
    y: duel.floor - BITE_TALL,
    width: BITE_HALF * 2,
    height: BITE_TALL,
  };
  strikeHeroes(game, { area, x, damage: DAMAGE, hit: BITE_HIT, struck: new Set() });
  pebbles(game, { x, y: duel.floor - 14, count: 8, spread: 24, up: 2.4 });
  shake(game, 5, 16);
  game.io.sfx('hiveTitanBite', false, { x });
}

export function playBreath(game, duel, act) {
  const { age } = act;
  bendDown(duel);
  duel.want.x = duel.home.x;
  duel.look = age < BREATH.low ? 'open' : 'wide';
  if (passes(act, BREATH.low)) {
    game.io.sfx('hiveTitanBreath', false, { x: duel.face.x });
  }

  if (age >= BREATH.pull && age < BREATH.bite) {
    pullHeroes(game, duel, act);
  }

  if (age >= BREATH.bite) {
    duel.look = 'wrath';
  }

  if (passes(act, BREATH.bite)) {
    bite(game, duel);
  }
}
