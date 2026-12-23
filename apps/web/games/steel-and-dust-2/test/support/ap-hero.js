import { AP_KINDLE, AP_WISPS } from '../../src/data/ap.js';
import { isBroken } from '../../src/sim/hazards/fences.js';

const REACH = 20;
const CLEAR_OF_RING = AP_KINDLE.to + 14;
const CLEAR_OF_STONE = 24;
const CLEAR_OF_WISP = AP_WISPS.burst + 8;
const LASH_LEAD = 12;
const SWOOP_LEAD = 20;
const HIT_EVERY = 9;
const SEES_AFTER = 14;
const BESIDE_THORNS = 30;
const GOES_FOR_THORNS = 70;

const shotsOf = (game, kind) => game.projectiles.filter((shot) => shot.kind === kind);
const isBetween = (x, from, to) => (x - from) * (x - to) < 0;

// how many ticks a swoop takes to come so far, gathering speed over the first of them
const ticksFor = (gap) => (gap < 28 ? gap / 4 : 7 + (gap - 28) / 5.4);

function answerSwoop(_game, hero, { boss, thorns }) {
  const { move, moveTime, facing } = boss;
  if (thorns.some((fence) => isBetween(fence.x, hero.x, boss.x))) {
    return { walk: 0, jump: false };
  }

  const gap = (hero.x - boss.x) * facing;
  const comesIn = Math.max(0, move.startup - moveTime) + ticksFor(gap);
  const isOver = moveTime >= move.startup + move.active;

  return isOver ? null : { walk: 0, jump: gap > 0 && comesIn <= SWOOP_LEAD };
}

function answerLash(_game, _hero, { boss }) {
  const next = boss.move.lashes.find((at) => at >= boss.moveTime);

  return next === undefined ? null : { walk: 0, jump: next - boss.moveTime <= LASH_LEAD };
}

const ANSWERS = { apSwoop: answerSwoop, hairLash: answerLash, hairLashTwice: answerLash };

// the way out from under x: off to the nearer side, unless a wall or thorns are in the way of it
function wayOut(hero, x, { clear, bounds, thorns }) {
  const side = hero.x >= x ? 1 : -1;
  const goal = x + side * clear;
  const isShut =
    goal > bounds.right ||
    goal < bounds.left ||
    thorns.some((fence) => isBetween(fence.x - side * 9, hero.x - side, goal));

  return isShut ? -side : side;
}

function sidestep(game, hero, scene) {
  const [ring] = shotsOf(game, 'apRing');
  const near = (x, clear) => Math.abs(hero.x - x) < clear;
  if (ring && near(ring.x, CLEAR_OF_RING)) {
    return wayOut(hero, ring.x, { ...scene, clear: CLEAR_OF_RING });
  }

  const stone = shotsOf(game, 'apStone').find(
    (one) => one.time < 64 && near(one.x, CLEAR_OF_STONE),
  );
  if (stone) {
    return wayOut(hero, stone.x, { ...scene, clear: CLEAR_OF_STONE });
  }

  const wisp = shotsOf(game, 'apWisp').find((one) => near(one.to.x, CLEAR_OF_WISP));

  return wisp ? wayOut(hero, wisp.to.x, { ...scene, clear: CLEAR_OF_WISP }) : null;
}

// while she glides out for a swoop or shows it, he hops over the nearest thorns to have them between
function seekThorns(hero, { boss, thorns }) {
  const comes = boss.ai.turn?.move === 'apSwoop' && boss.ai.turn.stage !== 'rest';
  const isShowing = boss.move?.id === 'apSwoop' && boss.moveTime < 20;
  const nearest = thorns
    .filter((fence) => Math.abs(fence.x - hero.x) < GOES_FOR_THORNS)
    .sort((one, other) => Math.abs(one.x - hero.x) - Math.abs(other.x - hero.x))[0];
  if (!nearest || !comes || (boss.move && !isShowing)) {
    return null;
  }

  const behind = nearest.x + Math.sign(nearest.x - boss.x) * 14;
  if (isBetween(nearest.x, hero.x, boss.x)) {
    return { walk: 0, jump: false };
  }

  return {
    walk: Math.sign(behind - hero.x),
    jump: Math.abs(nearest.x - hero.x) < BESIDE_THORNS,
  };
}

const isOpen = ({ state, move, moveTime }) =>
  state !== 'attack' ||
  move.exposed ||
  moveTime >= move.startup + move.active ||
  move.id === 'falseLights';

// a fair hand at the pad: he answers each of her tells a quarter of a second late and strikes when she
// is open. `reads: false` is one who only stands there, `strikes: false` one who never hits back and
// `thorns: false` one who never puts them between
export function createApHero(game, zone, options = {}) {
  const { hero = game.player, reads = true, strikes = true, thorns = true } = options;
  const input = hero.input ?? game.input;
  let ticks = 0;
  let stuck = { x: hero.x, walk: 0, since: 0 };

  const steer = (walk) => {
    Object.assign(input.held, { left: walk < 0, right: walk > 0 });
    const isMoving = walk === 0 || walk !== stuck.walk || Math.abs(hero.x - stuck.x) > 0.5;
    stuck = isMoving ? { x: hero.x, walk, since: 0 } : { ...stuck, since: stuck.since + 1 };
  };

  // the face of a step or a thicket in his way is jumped
  const isBlocked = () => stuck.since >= 3 && !hero.airborne;

  const strike = (boss) => {
    const gap = boss.x - hero.x;
    steer(Math.abs(gap) > REACH ? Math.sign(gap) : 0);
    input.pressed.light = Math.abs(gap) <= REACH + 14 && ticks % HIT_EVERY === 0;
    input.pressed.jump = isBlocked();
  };

  const bounds = { left: zone.left + 8, right: zone.right - 8 };
  const answerTo = (boss) => {
    const scene = { boss, bounds, thorns: game.fences.filter((fence) => !isBroken(fence)) };
    const step = sidestep(game, hero, scene);
    if (step !== null) {
      return { walk: step, jump: false };
    }

    const hides = thorns ? seekThorns(hero, scene) : null;
    if (hides) {
      return hides;
    }

    return boss.moveTime >= SEES_AFTER && ANSWERS[boss.move?.id]?.(game, hero, scene);
  };

  return function step() {
    ticks++;
    const { boss } = game;
    if (!boss?.shown || game.mode !== 'play') {
      steer(0);
      return;
    }

    const answer = reads ? answerTo(boss) : null;
    if (answer) {
      steer(answer.walk);
      input.pressed.jump = (answer.jump && !hero.airborne) || isBlocked();
    } else if (strikes && isOpen(boss)) {
      strike(boss);
    } else {
      steer(0);
    }
  };
}
