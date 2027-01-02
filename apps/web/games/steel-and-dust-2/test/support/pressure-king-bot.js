import {
  BOMBS_AT,
  CLAW_AT,
  PRESSURE,
  STEAM_AT,
} from '../../src/data/enemies/pressure-king-beats.js';
import { ledgesOf } from '../../src/sim/bosses/pressure-king/place.js';
import { harpoonRow } from '../../src/sim/hazards/pressure-king-harpoon.js';
import { press, release } from './test-game.js';

// a player who knows no more than what is drawn: the marks on the floor, the line of the harpoon, the joints that
// glow, the water, and what is in the air. He runs, jumps and strikes with the same buttons as anyone
const SPEED = 2.5;
const TALL = 32;
const CLEAR = 12;
const NARROW = 7;
const NEAR = 4;
const FIGHTS_FROM = 46;
const STRIKES_EVERY = 9;
const RUN_UP = 66;
const HOP = { wave: 30, waits: 100, harpoon: 150 };
const MUZZLE = { under: 34, clear: 76, most: 190, now: 0.75 };
const RUN = { nextTo: 40, behind: 70 };
const BOMB_IN_REACH = 34;

const gapTo = ({ x }, other) => Math.abs(other - x);

const nearest = (hero, places) =>
  places.reduce((best, place) => (gapTo(hero, place) < gapTo(hero, best) ? place : best));

const withinScreen = ({ left, right }, places) =>
  places.filter((x) => x > left + CLEAR && x < right - CLEAR);

const ofKind = ({ projectiles }, kind) => projectiles.filter((shot) => shot.kind === kind);

function offMarks({ duel }, hero, { marks, half }) {
  const isClear = (x) => marks.every((mark) => Math.abs(x - mark) >= half + CLEAR);
  const sides = marks.flatMap((mark) => [mark - half - CLEAR, mark + half + CLEAR]);

  return nearest(hero, withinScreen(duel, [hero.x, ...sides]).filter(isClear));
}

const leftOf = ({ time, blowsIn }) => blowsIn + PRESSURE.blows - time;

// he waits just past the joint that blows next, and steps over onto it as soon as it is done
function byJoints({ duel }, hero, coming) {
  const [next] = coming;
  const aside = STEAM_AT.half + CLEAR;
  const past = next.x - next.direction * aside;
  const isPast = (next.x - hero.x) * next.direction >= STEAM_AT.half + NARROW;
  if (isPast) {
    return gapTo(hero, past) < leftOf(next) * SPEED ? past : hero.x;
  }

  const isFirst = coming.length === STEAM_AT.joints;
  const [done = hero.x] = withinScreen(duel, [next.x + next.direction * aside]);

  return isFirst ? past : Math.max(next.direction * hero.x, next.direction * done) * next.direction;
}

function upOn(game, hero) {
  const middles = ledgesOf(game, game.boss.duel).map(({ x, y, width }) => ({
    ...{ x: x + width / 2, up: y },
  }));

  return middles.sort((one, two) => gapTo(hero, one.x) - gapTo(hero, two.x))[0];
}

// from so near he is sooner past a king who crouches to run than up on a ledge
function outOfRun(game, hero) {
  const { x, facing } = game.boss;
  const isNextTo = (hero.x - x) * facing < RUN.nextTo;

  return isNextTo ? { x: x - facing * RUN.behind } : upOn(game, hero);
}

const aheadOf = ({ from, to }, hero) => (hero.x - from.x) * Math.sign(to - from.x);

// under the muzzle it goes over his head, and from a little way off he has the time to jump it
function byLine({ line }, hero) {
  const ahead = aheadOf(line, hero);
  const isNear = ahead > MUZZLE.under && ahead < MUZZLE.clear;

  return isNear ? hero.x + Math.sign(line.to - line.from.x) * (MUZZLE.clear - ahead) : hero.x;
}

const comesAt = (hero, { x, direction }, reach) =>
  (hero.x - x) * direction > -10 && gapTo(hero, x) < reach;

function isShotAt({ duel: { line } }, hero) {
  const ahead = line ? aheadOf(line, hero) : 0;

  return ahead > MUZZLE.under && ahead < MUZZLE.most && line.share > MUZZLE.now;
}

const isOnItsWay = (hero, harpoon) =>
  harpoon.sticksAt === null &&
  comesAt(hero, harpoon, HOP.harpoon) &&
  harpoonRow(harpoon, gapTo(hero, harpoon.from.x)) + 8 > hero.y - TALL &&
  hero.y > harpoon.row;

const hopsOver = (game, hero) =>
  isShotAt(game.boss, hero) ||
  ofKind(game, 'kingWave').some((wave) => comesAt(hero, wave, HOP.wave)) ||
  ofKind(game, 'kingHarpoon').some((harpoon) => isOnItsWay(hero, harpoon));

const fight = (hero, { x }) => ({
  ...{ x: x + Math.sign(hero.x - x || 1) * FIGHTS_FROM, strikesAt: x },
});

function amongBombs({ boss }, hero, bombs) {
  const marks = bombs.map(({ to }) => to.x);
  const near = bombs.find(({ x, y }) => gapTo(hero, x) < BOMB_IN_REACH && y > hero.y - TALL);

  return { x: offMarks(boss, hero, { marks, half: BOMBS_AT.half }), strikesAt: near?.x };
}

function offTheFloor(game, hero) {
  const { run, pose } = game.boss.duel;
  if (run || pose.join() === 'drill,1') {
    return outOfRun(game, hero);
  }

  return ofKind(game, 'kingFlood').length ? upOn(game, hero) : null;
}

function offTheMarks(game, hero) {
  const { boss } = game;
  const { mark, line } = boss.duel;
  const bombs = ofKind(game, 'kingBomb');
  const coming = ofKind(game, 'kingSteam').filter((joint) => leftOf(joint) > 0);
  if (mark) {
    return { x: offMarks(boss, hero, { marks: [mark.x], half: CLAW_AT.half }) };
  }

  if (line) {
    return { x: byLine(boss.duel, hero) };
  }

  if (coming.length) {
    return { x: byJoints(boss, hero, coming) };
  }

  if (bombs.length) {
    return amongBombs(game, hero, bombs);
  }

  const isComing = ofKind(game, 'kingWave').some((wave) => comesAt(hero, wave, HOP.waits));

  return isComing ? { x: hero.x } : null;
}

// a button goes down once and stays down: pressed anew each tick, a jump never gets past its crouch
function hold(game, action, isHeld) {
  if (!isHeld) {
    release(game, action);
  } else if (!game.input.held[action]) {
    press(game, action);
  }
}

// a jump that is over has to be let go of before the next
const isLanded = ({ input }, { airborne, state }) =>
  input.held.jump && !airborne && state !== 'squat';

function goTo(game, hero, { x, up }) {
  const gap = x - hero.x;
  const isThere = Math.abs(gap) <= NEAR;
  const climbs = up && Math.abs(gap) < RUN_UP && (hero.airborne || hero.y > up);
  hold(game, 'left', !isThere && gap < 0);
  hold(game, 'right', !isThere && gap > 0);
  hold(game, 'jump', (hopsOver(game, hero) || climbs) && !isLanded(game, hero));

  return isThere;
}

export function playBySigns(game, tick) {
  const { player: hero, boss } = game;
  const way = offTheFloor(game, hero) ?? offTheMarks(game, hero) ?? fight(hero, boss);
  const isThere = goTo(game, hero, way);
  const strikes = isThere && way.strikesAt !== undefined;
  if (strikes) {
    hero.facing = Math.sign(way.strikesAt - hero.x) || hero.facing;
  }

  hold(game, 'light', strikes && tick % STRIKES_EVERY === 0);
}
