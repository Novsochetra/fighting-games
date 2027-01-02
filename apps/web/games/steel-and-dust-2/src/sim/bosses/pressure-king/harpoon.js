import { HARPOON, HARPOON_AT } from '../../../data/enemies/pressure-king-beats.js';
import { KING_AT } from '../../../data/enemies/pressure-king-spots.js';
import { heroNear } from '../../coop/heroes.js';
import { bodyPoint } from '../../fighters/body-point.js';
import { shake } from '../../fx/camera-fx.js';
import { throwHarpoon } from '../../hazards/pressure-king-harpoon.js';
import { passes, shareOf } from '../duel-acts.js';
import { breathe } from './walk.js';
import { hotSparks, puff } from './dust.js';
import { floorUnder } from './place.js';

const [AHEAD, UP] = KING_AT.muzzle;
const KICK = { most: 7, lasts: 16 };
const LEDGE_UP = 32;

const isOut = ({ projectiles }) => projectiles.some(({ kind }) => kind === 'kingHarpoon');

// the second of two goes for where the hero is now: over the dock, or along it
function rowFor(game, boss, { aims }) {
  const hero = heroNear(game, boss.x);
  const isUp = aims && boss.y - floorUnder(game, hero) >= LEDGE_UP;

  return boss.y - (isUp ? HARPOON_AT.high : HARPOON_AT.low);
}

function fire(game, boss, act) {
  const from = bodyPoint(boss, { ahead: AHEAD, up: UP });
  const { left, right } = boss.duel;
  const to = boss.facing < 0 ? left : right;
  throwHarpoon(game, { from, to, row: act.row, direction: boss.facing });
  puff(game, from);
  hotSparks(game, { ...from, count: 10 });
  shake(game, 4, 14);
  game.io.sfx('kingFires', false, { x: from.x });
}

export function playHarpoon(game, boss, act) {
  const { duel } = boss;
  act.row ??= rowFor(game, boss, act);
  if (act.age < HARPOON.fires) {
    duel.pose = ['harpoon', 0];
    duel.burns = shareOf(act, 0, HARPOON.fires);
    duel.aside = -boss.facing * 3 * shareOf(act, 4, HARPOON.fires);
  } else {
    duel.pose = isOut(game) || act.age < HARPOON.fires + 4 ? ['harpoon', 1] : breathe(duel);
    duel.aside =
      -boss.facing * KICK.most * (1 - shareOf(act, HARPOON.fires, HARPOON.fires + KICK.lasts));
  }

  if (act.age >= HARPOON.line && act.age < HARPOON.fires) {
    const { left, right } = duel;
    duel.line = {
      from: bodyPoint(boss, { ahead: AHEAD, up: UP }),
      to: boss.facing < 0 ? left : right,
      row: act.row,
      share: shareOf(act, HARPOON.line, HARPOON.fires),
    };
  }

  if (passes(act, 0)) {
    game.io.sfx('kingAims', false, { x: boss.x });
  }

  if (passes(act, HARPOON.fires)) {
    fire(game, boss, act);
  }
}
