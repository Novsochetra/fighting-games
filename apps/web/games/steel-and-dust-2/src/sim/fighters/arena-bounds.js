import { VIEW_WIDTH } from '../../config.js';
import { clamp } from '../../lib/math.js';
import { laneEnd } from '../gallop/lane.js';
import { currentZone } from '../stage/mission.js';
import { waterAt } from '../stage/terrain.js';

const MARGIN = 6;
const ENTRY_DEPTH = 10;
// a boss keeps his whole body on the screen: half his width, in his own units (body-point.js)
const BOSS_HALF_WIDTH = 24;
// heroes stop this far short of where raiders may, so one at the very end is still in front of them
const BEFORE_A_HERO = 24;
const DRAWN_FROM = 8;
const DRAWN_IN = 4;
const FREE = { min: -999, max: 99999 };

function isLockedScreen(arena) {
  return arena.right - arena.left <= VIEW_WIDTH;
}

// the part of the road the fight happens in: a locked screen, or what the camera shows of a
// zone that scrolls
export function screenEdges(game) {
  const { arena, camera } = game;
  if (arena && isLockedScreen(arena)) {
    return { left: arena.left, right: arena.right };
  }

  const view = { left: camera.x, right: camera.x + VIEW_WIDTH };
  if (!arena) {
    return view;
  }

  return { left: Math.max(arena.left, view.left), right: Math.min(arena.right, view.right) };
}

// a spot kept `margin` inside that part of the road
export function onScreen(game, x, margin) {
  const { left, right } = screenEdges(game);

  return clamp(x, left + margin, right - margin);
}

// between two roads the hero runs off screen and back on, a raider stays aboard its engine boat until
// the boat is alongside, one on a wall top (stage/posts.js) at his post until his wave comes, and a hero
// left behind lies where he fell
const runsFree = (game, fighter) =>
  (fighter === game.player && game.gateRun?.free) ||
  Boolean(fighter.aboard || fighter.posted || fighter.leftBehind);

// a raider on a lake is held to the zone, not the screen, whose edge scrolls on with the boats
// and would push it off its deck, or off a perch he is posted on far ahead of them
function onLake(game, { side, x, post }) {
  return side === 'enemy' && Boolean(game.arena) && Boolean(post || waterAt(game.terrain, x)?.lake);
}

function edgeMargin(fighter) {
  return fighter.def?.boss ? (fighter.def.halfWidth ?? BOSS_HALF_WIDTH) * fighter.scale : MARGIN;
}

const ANYWHERE = { min: -Infinity, max: Infinity };

// a zone may keep everyone off its right end until its last raider is down, and off the left of the
// picture its last wave is fought in (`keepsIn`, left and right), or a fight ends up half out of sight
export function keptIn(game) {
  const { arena, stage } = game;
  const insets = arena && !stage.exit && currentZone(game)?.keepsIn;
  if (!insets) {
    return ANYWHERE;
  }

  const [left, right] = insets;

  return { min: isLockedScreen(arena) ? arena.left + left : -Infinity, max: arena.right - right };
}

// a raider comes in from off the screen, past it: he may walk on, and once he is inside he is held there,
// thrown or not, or he would lie where no hero can follow him
function raiderHeldIn(game, raider) {
  const { min, max } = keptIn(game);
  const { x } = raider;
  if (x >= min && x <= max) {
    raider.keptFrom = min;
  }

  return raider.keptFrom === min ? { min, max } : { min: Math.min(min, x), max: Math.max(max, x) };
}

// a second hero the last wave finds out there is drawn in, not thrown
function heldIn(game, fighter) {
  if (fighter.side === 'enemy') {
    return raiderHeldIn(game, fighter);
  }

  const { x } = fighter;
  const { min, max } = keptIn(game);
  const [from, to] = [min + BEFORE_A_HERO, max - BEFORE_A_HERO];

  return {
    min: x < from - DRAWN_FROM ? x + DRAWN_IN : from,
    max: x > to + DRAWN_FROM ? x - DRAWN_IN : to,
  };
}

// a long boss walks in until all of him is inside, or the screen's edge would throw him on
function endEntranceOnceInside(fighter, { left, right }) {
  if (fighter.surfacing > 0 || fighter.swims) {
    return;
  }

  const inside = fighter.def?.halfWidth ? edgeMargin(fighter) : ENTRY_DEPTH;
  if (fighter.x > left + inside && fighter.x < right - inside) {
    fighter.entering = false;
  }
}

// raiders walking in from off screen are free until they are well inside; checking that here
// is what ends their entrance
export function arenaBounds(game, fighter) {
  if (runsFree(game, fighter)) {
    return FREE;
  }

  const { left, right } = screenEdges(game);
  if (fighter.side === 'enemy' && fighter.entering) {
    endEntranceOnceInside(fighter, { left, right });
    return FREE;
  }

  const margin = edgeMargin(fighter);
  const road = onLake(game, fighter) ? game.arena : { left, right };
  const held = heldIn(game, fighter);

  return {
    min: Math.max(road.left + margin, held.min),
    max: Math.min(road.right - margin, laneEnd(game), held.max),
  };
}
