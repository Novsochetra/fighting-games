import { RISE } from '../../../data/enemies/prism-hunter-beats.js';
import { heroesOf, inFight } from '../../coop/heroes.js';
import { shake } from '../../fx/camera-fx.js';
import { addDust } from '../../fx/particles.js';
import { showBossCard } from '../../stage/spawn-enemy.js';
import { groundAt } from '../../stage/terrain.js';
import { mossChips, stoneChips } from './chips.js';
import { inside, passes, shareOf } from './duel.js';
import { raiseMirror } from './mirrors.js';
import { atRest, faceHero } from './place.js';
import { cry } from './wrath.js';

const LAMP_LIGHTS = 14;
// a zone that does not say where he sleeps has him here, from its right edge
const SLEEPS = 118;
const WAKES_WITHIN = 236;
const AWAY = 12;
const HALF_OPEN = 0.49;

const isInside = ({ left, right }, x) => x > left + AWAY && x < right - AWAY;

// before the fight he sits folded before his ship, on the spot he was put on, and looks to where the heroes come from
export function playSleep(game, boss) {
  const { duel } = boss;
  duel.pose = ['asleep', 0];
  boss.entering = false;
  // a screen that still goes on to his ground (`slidesTo`) has not come to him yet
  if (game.arena && !game.arena.slidesTo && !isInside(duel, boss.x)) {
    boss.x = duel.right - SLEEPS;
  }

  boss.y = groundAt(game.terrain, boss.x);
  boss.facing = -1;
}

// he wakes when the fight has its place, and a hero is near enough to see it
export const isFound = (game, { duel, x }) =>
  Boolean(game.arena) &&
  isInside(duel, x) &&
  heroesOf(game).some((hero) => inFight(hero) && Math.abs(hero.x - x) < WAKES_WITHIN);

function lightShip(game, { duel, x }, act) {
  const { lamps } = RISE;
  lamps.forEach((beat) => {
    if (passes(act, beat)) {
      game.io.sfx('hunterLamp', false, { x });
    }
  });

  const lit = lamps.reduce((sum, beat) => sum + shareOf(act, beat, beat + LAMP_LIGHTS), 0);
  duel.shipLight = lit / lamps.length;
}

function feedHim({ duel, x, y }, act) {
  const [from, to] = RISE.lines;
  if (act.age < from || act.age >= RISE.wakes + AWAY) {
    return;
  }

  const share = shareOf(act, from, to);
  const legs = [-1, 1].map((side) => {
    const end = inside(duel, x + side * 150, 0);

    return { from: { x: end, y }, to: { x: end + (x - end) * share, y } };
  });
  duel.lines = { legs, share };
}

function wake(game, boss, act) {
  if (passes(act, RISE.lines[0])) {
    game.io.sfx('hunterFeeds', false, { x: boss.x });
  }

  if (passes(act, RISE.wakes)) {
    mossChips(game, { x: boss.x - 14, y: boss.y - 56, count: 10, spread: 22, up: 1 });
    addDust(game, { x: boss.x, y: boss.y, count: 6 });
    game.io.sfx('hunterEyes', false, { x: boss.x });
  }

  if (passes(act, RISE.stands)) {
    mossChips(game, { x: boss.x, y: boss.y - 70, count: 16, spread: 26, up: 1.6 });
    stoneChips(game, { x: boss.x, y: boss.y, count: 8, spread: 30 });
    shake(game, 3, 20);
    game.io.sfx('hunterStands', false, { x: boss.x });
  }

  // it opens halfway, till his cry bursts it
  boss.duel.blaze = act.age < RISE.named ? shareOf(act, RISE.stands, RISE.named) * HALF_OPEN : 0;
}

function poseOf(duel, { age }) {
  if (age < RISE.wakes) {
    return ['asleep', 0];
  }

  if (age < RISE.stands) {
    return ['kneel', 0];
  }

  return age < RISE.named || age > RISE.over - 10 ? atRest(duel) : ['call', 0];
}

function callMirrors(game, boss, act) {
  RISE.mirrors.forEach((beat, i) => {
    const isRising = act.age >= beat && boss.duel.mirrors[i].state !== 'hangs';
    if (isRising) {
      raiseMirror(boss, i, shareOf(act, beat, beat + RISE.mirrorComes));
    }

    if (passes(act, beat)) {
      const { x } = boss.duel.mirrors[i];
      stoneChips(game, { x, y: boss.y, count: 7, spread: 6, up: 2.4 });
      game.io.sfx('hunterMirrorRises', false, { x });
    }
  });
}

export function playRise(game, boss, act) {
  const { duel } = boss;
  boss.y = groundAt(game.terrain, boss.x);
  duel.pose = poseOf(duel, act);
  lightShip(game, boss, act);
  feedHim(boss, act);
  wake(game, boss, act);
  callMirrors(game, boss, act);
  if (act.age >= RISE.stands) {
    faceHero(game, boss);
  }

  if (passes(act, RISE.named)) {
    boss.shown = true;
    showBossCard(game, boss);
    cry(game, boss);
  }
}
