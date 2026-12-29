import { SUN, SUN_AT } from '../../../data/enemies/gravity-warden-beats.js';
import { heroNear, heroesOf, inFight } from '../../coop/heroes.js';
import { bodyPoint } from '../../fighters/body-point.js';
import { throwSun } from '../../hazards/gravity-warden-sun.js';
import { showHint } from '../../hints.js';
import { inside, passes, shareOf } from './duel.js';
import { clearRow, faceHero, glideTo } from './place.js';

const STEERS = 12;
// the ball stands on his hands as it grows
const GROWS_UP = 11;
const EDGE = 24;

// with two heroes he looks at the one and the ball goes to the other
function heroForSun(game, boss) {
  const near = heroNear(game, boss.x);

  return heroesOf(game).find((hero) => hero !== near && inFight(hero)) ?? near;
}

function poseOf({ age }) {
  if (age < SUN.up) {
    return ['throw', 0];
  }

  if (age < SUN.thrown) {
    return ['throw', 1];
  }

  return age < SUN.over - STEERS ? ['throw', 2] : ['idle', 0];
}

const handsOf = (boss, share) =>
  bodyPoint(boss, { ahead: SUN_AT.ahead, up: SUN_AT.up + GROWS_UP * share });

function letGo(game, boss, { splits }) {
  const from = handsOf(boss, 1);
  const to = inside(boss.duel, heroForSun(game, boss).x, EDGE);
  throwSun(game, { from, to, lasts: SUN.flies, splits });
  showHint(game, 'wardenSun');
  game.io.sfx('wardenThrow', false, { x: boss.x });
}

export function playSun(game, boss, act) {
  const { duel } = boss;
  duel.pose = poseOf(act);
  duel.mood = act.age < SUN.thrown ? 'sign' : 'drawn';
  if (act.age < SUN.thrown) {
    faceHero(game, boss);
  }

  glideTo(boss, { y: clearRow(game, boss.x) }, { most: 1.5 });
  if (passes(act, SUN.up)) {
    game.io.sfx('wardenCharge', false, { x: boss.x });
  }

  if (act.age >= SUN.up && act.age < SUN.thrown) {
    const share = shareOf(act, SUN.up, SUN.thrown - 6);
    duel.ball = { ...handsOf(boss, share), share };
  }

  if (passes(act, SUN.thrown)) {
    letGo(game, boss, act);
  }
}
