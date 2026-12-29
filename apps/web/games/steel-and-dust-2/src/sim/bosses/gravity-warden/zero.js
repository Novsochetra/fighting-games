import { ZERO } from '../../../data/enemies/gravity-warden-beats.js';
import { allHeroesDown, heroesOf, inFight } from '../../coop/heroes.js';
import { shake } from '../../fx/camera-fx.js';
import { STONE_HALF, hangColumns } from '../../hazards/gravity-warden-stones.js';
import { groundAt } from '../../stage/terrain.js';
import { inside, passes, shareOf } from './duel.js';
import { clearRow, faceHero, glideTo } from './place.js';
import { pebbles } from './dust.js';

const LIGHT = 1 / 3;
// weight that comes back comes with a jolt
const HEAVY = 1.5;
const HANGS_OVER = 16;
const LIFT = 2.1;
// the columns stand a hero's place apart and more, one of them over each hero
const APART = 66;
const EDGE = 16;
const CLOSE = 48;
const ON_FEET = new Set(['idle', 'walk', 'run']);

const isHeavy = ({ age }) => ZERO.falls.some((beat) => age >= beat && age < beat + ZERO.heavy);

function weightAt(act) {
  if (act.age < ZERO.spins || act.age >= ZERO.over - 6) {
    return 1;
  }

  return isHeavy(act) ? HEAVY : LIGHT;
}

// the floor lets go of who stands on it
function liftHeroes(game) {
  for (const hero of heroesOf(game).filter(inFight)) {
    if (!hero.airborne && ON_FEET.has(hero.state)) {
      Object.assign(hero, { airborne: true, state: 'air', vy: -LIFT });
    }
  }
}

function spotsOver(game, { duel }) {
  const fits = (x) => x === inside(duel, x, EDGE);
  const [first, second] = heroesOf(game).filter(inFight);
  const spots = Array.from({ length: 13 }, (_, i) => first.x + (i - 6) * APART).filter(fits);
  if (!second || Math.abs(second.x - first.x) < CLOSE || !fits(second.x)) {
    return spots;
  }

  const others = spots.filter((x) => x === first.x || Math.abs(x - second.x) >= CLOSE);

  return [...others, second.x];
}

function letWeightGo(game, boss) {
  shake(game, 5, 26);
  game.io.sfx('wardenZero', false, { x: boss.x });
  liftHeroes(game);
  pebbles(game, { x: boss.duel.middle, y: clearRow(game, boss.x), count: 14, spread: 160, up: 3 });
}

function bringWeightBack(game, boss) {
  shake(game, 6, 18);
  game.io.sfx('wardenWeight', false, { x: boss.x });
}

// his own marks, not the stones': they are laid over the amber light, which would hide them
function markColumns(game, { duel }, act) {
  const share = act.spots ? shareOf(act, act.falls - ZERO.warn, act.falls) : 1;
  if (share < 1) {
    for (const x of act.spots) {
      duel.marks.push({ x, floor: groundAt(game.terrain, x), half: STONE_HALF, share });
    }
  }
}

export function playZero(game, boss, act) {
  const { duel } = boss;
  if (allHeroesDown(game)) {
    act.age = act.over;
    return;
  }

  duel.pose = act.age < 12 ? ['pull', 0] : ['pull', 1];
  duel.mood = 'blur';
  duel.amber = Math.min(
    shareOf(act, 10, ZERO.spins),
    1 - shareOf(act, ZERO.over - ZERO.eases, ZERO.over),
  );
  duel.weight = weightAt(act);
  glideTo(
    boss,
    { x: duel.middle, y: clearRow(game, boss.x) - HANGS_OVER },
    { share: 0.06, most: 3 },
  );
  if (act.age < 12) {
    faceHero(game, boss);
  }

  if (passes(act, ZERO.spins)) {
    letWeightGo(game, boss);
  }

  for (const beat of ZERO.falls) {
    if (passes(act, beat - ZERO.warn)) {
      act.spots = spotsOver(game, boss);
      act.falls = beat;
      hangColumns(game, { spots: act.spots, falls: ZERO.warn });
    }

    if (passes(act, beat)) {
      bringWeightBack(game, boss);
    }
  }

  markColumns(game, boss, act);
}
