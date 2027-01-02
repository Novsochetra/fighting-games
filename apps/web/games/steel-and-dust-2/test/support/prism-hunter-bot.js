import { CAGE, THRUST } from '../../src/data/enemies/prism-hunter-beats.js';
import { CAGE_AT, DARTS_AT } from '../../src/data/enemies/prism-hunter-places.js';
import { lineMeets } from '../../src/sim/bosses/prism-hunter/line-meets.js';
import { mirrorBox } from '../../src/sim/hazards/prism-hunter-mirror.js';

// a player who knows no more than what is drawn: the marks on the floor, the thin line of the light, the crystals of
// his cage, and what falls or runs at him. He runs, jumps and strikes with the same buttons as anyone
const HALF = 6;
const TALL = 32;
const SPARE = 7;
const NEAR = 3;
const SPEED = 2.5;
// he would rather jump a lance than get out of its way by less than this
const LATE = 24;
const FIGHTS_FROM = 34;
const STRIKES_EVERY = 9;
const STEP = 2;
const TURNS_FOR = 12;
const EDGE = 12;
const JUMPS = { light: 0.7, thrust: 0.5, dust: 34 };
const LIGHT_HALF = 3;

const gapTo = ({ x }, other) => Math.abs(other - x);
const ofKind = ({ projectiles }, kind) => projectiles.filter((shot) => shot.kind === kind);

// the nearest spot on the floor that is safe, from where he stands outward; once he runs he does not turn round for a few
// steps less
function nearestSafe({ left, right }, hero, isSafe) {
  const way = Math.sign(hero.vx) || 1;
  for (let far = 0; far < right - left; far += STEP) {
    const spot = [hero.x + way * far, hero.x - way * Math.max(0, far - TURNS_FOR)].find(
      (x) => x > left + EDGE && x < right - EDGE && isSafe(x),
    );
    if (spot !== undefined) {
      return spot;
    }
  }

  return hero.x;
}

const clearOf = (places, half) => (x) =>
  places.every((place) => Math.abs(place - x) >= half + HALF + 2);

const isLevel = ({ from, to }) => Math.abs(from.y - to.y) < 1;

const bodyAt = (x, { y }) => ({
  ...{ x: x - HALF - SPARE, y: y - TALL, width: (HALF + SPARE) * 2, height: TALL },
});

const isInLight = (hero, legs) => (x) =>
  legs.some((leg) => lineMeets(bodyAt(x, hero), leg, LIGHT_HALF));

function outOfLight(boss, hero) {
  const { duel } = boss;
  const { legs, stage, share } = duel.light;
  const floor = { ...hero, y: boss.y };
  const isLane = (leg) => isLevel(leg) && Math.abs(boss.y - leg.from.y) < TALL;
  const crossing = legs.filter((leg) => !isLane(leg));
  const comes = stage === 'burns' || share > JUMPS.light;

  return {
    x: nearestSafe(duel, hero, (x) => !isInLight(floor, crossing)(x)),
    jumps: legs.some(isLane) && comes,
  };
}

function offMark({ duel }, hero) {
  const isSafe = (x) => duel.marks.every(({ from, to }) => x < from - SPARE || x > to + SPARE);
  const x = nearestSafe(duel, hero, isSafe);
  const [{ share, way }] = duel.marks;
  const isLate = gapTo(hero, x) > (1 - share) * THRUST.lands * SPEED - LATE;

  return { x, jumps: Boolean(way) && isLate && share > JUMPS.thrust };
}

function amongDarts({ duel }, hero, darts) {
  const places = darts.map(({ x }) => x);

  return { x: nearestSafe(duel, hero, clearOf(places, DARTS_AT.half)) };
}

const fight = (hero, { x }) => ({
  ...{ x: x + Math.sign(hero.x - x || 1) * FIGHTS_FROM, strikesAt: x },
});

function atMirror(hero, mirror) {
  const { x, width } = mirrorBox(mirror);
  const middle = x + width / 2;

  return { x: middle + Math.sign(hero.x - middle || 1) * 20, strikesAt: middle };
}

function mirrorInReach(game, hero) {
  const mirrors = ofKind(game, 'hunterMirror');

  return mirrors.find(({ x }) => gapTo(hero, x) < 80);
}

// what is broken hurts nobody
const shutBy = ({ crystals }) => crystals.filter(({ age }) => age < CAGE.stands).map(({ x }) => x);

function wayOut(game, hero) {
  const { boss } = game;
  const { duel } = boss;
  if (duel.cage) {
    return { x: nearestSafe(duel, hero, clearOf(shutBy(duel.cage), CAGE_AT.half)) };
  }

  const mirror = mirrorInReach(game, hero);
  if (mirror) {
    return atMirror(hero, mirror);
  }

  if (duel.light) {
    return outOfLight(boss, hero);
  }

  if (duel.marks.length) {
    return offMark(boss, hero);
  }

  const darts = ofKind(game, 'hunterDart');

  return darts.length ? amongDarts(boss, hero, darts) : fight(hero, boss);
}

const isDustNear = (game, hero) =>
  ofKind(game, 'hunterDust').some(
    ({ x, direction }) => (hero.x - x) * direction > -8 && gapTo(hero, x) < JUMPS.dust,
  );

const inputOf = (game, hero) => hero.input ?? game.input;

function hold(input, action, isHeld) {
  input.pressed[action] = isHeld && !input.held[action];
  input.held[action] = isHeld;
}

const isLanded = (input, { airborne, state }) => input.held.jump && !airborne && state !== 'squat';

const isInJump = (input, { airborne, state }) => input.held.jump && (airborne || state === 'squat');

function goTo(game, hero, { x, jumps }) {
  const input = inputOf(game, hero);
  const gap = x - hero.x;
  const isThere = Math.abs(gap) <= NEAR;
  hold(input, 'left', !isThere && gap < 0);
  hold(input, 'right', !isThere && gap > 0);
  const isUp = jumps || isDustNear(game, hero) || isInJump(input, hero);
  hold(input, 'jump', Boolean(isUp) && !isLanded(input, hero));

  return isThere;
}

export function playBySigns(game, tick, hero = game.player) {
  const way = wayOut(game, hero);
  const isThere = goTo(game, hero, way);
  const strikes = isThere && way.strikesAt !== undefined;
  if (strikes) {
    hero.facing = Math.sign(way.strikesAt - hero.x) || hero.facing;
  }

  hold(inputOf(game, hero), 'light', strikes && tick % STRIKES_EVERY === 0);
}
