import { BOMBS, BOMB_AT, TANK } from '../../../data/enemies/siege-brute-beats.js';
import { heroNear } from '../../coop/heroes.js';
import { shake } from '../../fx/camera-fx.js';
import { lobBomb } from '../../hazards/siege-brute-bomb.js';
import { inside, passes } from './duel.js';
import { showFx, sparks } from './dust.js';
import { faceHero, standOnFloor } from './place.js';
import { atRest } from './stand.js';

const EDGE = 20;
const LOWERS = 24;

// one at the hero's feet and the others beside it, in turns left and right, all on the screen
export function bombSpots(duel, { x, count }) {
  const { apart } = BOMB_AT;
  const half = ((count - 1) / 2) * apart;
  const middle = inside(duel, x, EDGE + half);

  return Array.from(
    { length: count },
    (_, i) => middle + Math.ceil(i / 2) * apart * (i % 2 ? 1 : -1),
  );
}

function lob(game, boss, x) {
  const from = { x: boss.x + boss.facing * TANK.ahead, y: boss.y - TANK.up };
  lobBomb(game, { from, x });
  sparks(game, { ...from, count: 8, up: 2.4 });
  showFx(game, { sprite: 'siegeHit', ...from, direction: -boss.facing });
  shake(game, 2, 8);
  game.io.sfx('siegeLobs', false, { x: from.x });
}

export function playBombs(game, boss, act) {
  const { duel } = boss;
  const { tips, first, between } = BOMBS;
  standOnFloor(game, boss);
  if (act.age < tips) {
    faceHero(game, boss);
  }

  if (passes(act, tips)) {
    game.io.sfx('siegeTips', false, { x: boss.x });
  }

  if (passes(act, first)) {
    act.spots = bombSpots(duel, { x: heroNear(game, boss.x).x, count: act.count });
  }

  act.spots?.forEach((x, i) => {
    if (passes(act, first + i * between)) {
      lob(game, boss, x);
    }
  });

  const last = first + (act.count - 1) * between;
  duel.pose = act.age >= tips && act.age < last + LOWERS ? ['tank', 0] : atRest(duel);
}
