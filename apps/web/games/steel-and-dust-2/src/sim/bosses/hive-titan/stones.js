import { STONES } from '../../../data/enemies/hive-titan-beats.js';
import { heroNear } from '../../coop/heroes.js';
import { spitStone } from '../../hazards/dusk-stones.js';
import { inside, passes } from './duel.js';

// where each comes down, from where the hero stands as it leaves: at him, then to both sides of him
const FALLS = [0, -52, 50, 6, -96, 92];
const MOUTH_UP = -3;

function spit(game, duel, index) {
  const { face, floor } = duel;
  const from = { x: face.x, y: face.y + MOUTH_UP };
  const to = inside(duel, heroNear(game, face.x).x + FALLS[index % FALLS.length], 14);
  spitStone(game, { from, to, floor });
  face.y += 2.5;
  game.io.sfx('hiveTitanSpit', false, { x: face.x });
}

export function playStones(game, duel, act) {
  const { age, count } = act;
  duel.want.y -= 9;
  duel.look = age < STONES.puff ? duel.look : 'full';
  if (passes(act, STONES.puff)) {
    game.io.sfx('hiveTitanPuff', false, { x: duel.face.x });
  }

  if (age >= STONES.spit - 6 && age < STONES.spit + STONES.every * count) {
    duel.look = 'blow';
  }

  for (let i = 0; i < count; i++) {
    if (passes(act, STONES.spit + STONES.every * i)) {
      spit(game, duel, i);
    }
  }
}
