import { BOMBS, BOMBS_AT } from '../../../data/enemies/pressure-king-beats.js';
import { KING_AT } from '../../../data/enemies/pressure-king-spots.js';
import { heroNear, heroesOf, inFight } from '../../coop/heroes.js';
import { bodyPoint } from '../../fighters/body-point.js';
import { lobBomb } from '../../hazards/pressure-king-bombs.js';
import { showHint } from '../../hints.js';
import { inside, passes } from '../duel-acts.js';
import { hotSparks, puff } from './dust.js';
import { dockOf } from './duel.js';
import { floorUnder } from './place.js';
import { breathe } from './walk.js';

const [AHEAD, UP] = KING_AT.box;
const COUNT = 3;
const EDGE = BOMBS_AT.half + 4;
const KICKS = { most: 3, lasts: 6 };
const IN_BOX = 5;

// with two heroes he looks at the one and the bombs go to the other
export function heroForBombs(game, boss) {
  const near = heroNear(game, boss.x);

  return heroesOf(game).find((hero) => hero !== near && inFight(hero)) ?? near;
}

// one where the hero stands and one on either side; at the screen's end all three to the one side
function spotsFor(game, boss) {
  const hero = heroForBombs(game, boss);
  const x = inside(boss.duel, hero.x, EDGE);
  const steps = [0, 1, -1, 2, -2];
  const spots = steps.map((step) => x + step * BOMBS_AT.apart);

  return spots
    .filter((spot) => spot === inside(boss.duel, spot, EDGE))
    .slice(0, COUNT)
    .map((spot) => ({ x: spot, floor: floorUnder(game, { x: spot, y: hero.y }) }));
}

function lob(game, boss, { spots }, i) {
  const from = bodyPoint(boss, { ahead: AHEAD + (i - 1) * IN_BOX, up: UP });
  lobBomb(game, {
    ...{ from, to: spots[i], lasts: BOMBS.flies, fuse: BOMBS.fuse, frame: i },
    dock: dockOf(boss),
  });
  hotSparks(game, { ...from, count: 6 });
  puff(game, from);
  game.io.sfx('kingLobs', false, { x: from.x });
  showHint(game, 'kingBomb');
}

export function playBombs(game, boss, act) {
  const { duel } = boss;
  duel.pose = act.age >= BOMBS.opens && act.age < BOMBS.shuts ? ['bombs', 0] : breathe(duel);
  if (passes(act, BOMBS.opens) || passes(act, BOMBS.shuts)) {
    game.io.sfx('kingHatch', false, { x: boss.x });
  }

  if (act.age < BOMBS.throws) {
    duel.burns = act.age / BOMBS.throws;
  }

  if (passes(act, BOMBS.throws)) {
    act.spots = spotsFor(game, boss);
  }

  act.spots?.forEach((_, i) => {
    const beat = BOMBS.throws + i * BOMBS.between;
    if (passes(act, beat)) {
      lob(game, boss, act, i);
    }

    if (act.age >= beat && act.age < beat + KICKS.lasts) {
      duel.up = -Math.round(KICKS.most * (1 - (act.age - beat) / KICKS.lasts));
    }
  });
}
