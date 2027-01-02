import { VIEW_WIDTH } from '../../config.js';
import { clamp } from '../../lib/math.js';
import { laneEnd } from '../gallop/lane.js';
import { currentZone, missionOf } from '../stage/mission.js';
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

// a phone's buttons lie over this much of the screen's right side
const UNDER_THUMBS = 110;

export const clearOfThumbs = (game, x) => Math.min(x, screenEdges(game).right - UNDER_THUMBS);

// a boss's move that places him itself may take him past the screen's edge and back (`roams`)
const isRoaming = ({ state, move }) => state === 'attack' && Boolean(move?.roams);

// a flier struck or calmed out there comes back on the wing, and is not set back in a single tick
const FAR_OUT = 6;
const isFarOut = ({ x, def }, { min, max }) =>
  Boolean(def?.flies) && (x < min - FAR_OUT || x > max + FAR_OUT);

// between two roads the hero runs off screen and back on, a raider stays aboard its engine boat until
// the boat is alongside, one on a wall top (stage/posts.js) at his post until his wave comes, and a hero
// left behind, or a boss at rest, lies where he fell
const runsFree = (game, fighter) =>
  (fighter === game.player && game.gateRun?.free) ||
  Boolean(fighter.aboard || fighter.posted || fighter.leftBehind) ||
  fighter.yielding?.phase === 'rest' ||
  isRoaming(fighter);

// a raider on a lake is held to the zone, not the screen, whose edge scrolls on with the boats
// and would push it off its deck, or off a perch he is posted on far ahead of them
function onLake(game, { side, x, post }) {
  return side === 'enemy' && Boolean(game.arena) && Boolean(post || waterAt(game.terrain, x)?.lake);
}

function edgeMargin(game, fighter) {
  if (fighter.side === 'player') {
    return currentZone(game)?.heroMargin ?? MARGIN;
  }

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
function endEntranceOnceInside(game, fighter, { left, right }) {
  if (fighter.surfacing > 0 || fighter.swims) {
    return;
  }

  const inside = fighter.def?.halfWidth ? edgeMargin(game, fighter) : ENTRY_DEPTH;
  if (fighter.x > left + inside && fighter.x < right - inside) {
    fighter.entering = false;
  }
}

// at a boss's end both heroes run to the screen's edge, and would stand there as one: the second stops so far
// short of the first (`apart` in his `yields`). One who is past that already is let in a step at a time
function roomFor(game, fighter, { min, max }) {
  const apart = game.boss?.yielding && game.boss.def.yields?.apart;
  if (!apart || fighter !== game.partner) {
    return { min, max };
  }

  return {
    min: Math.max(min, Math.min(min + apart, fighter.x + 1)),
    max: Math.min(max, Math.max(max - apart, fighter.x - 1)),
  };
}

// on a road whose raiders keep apart (`raidersApart`) one who waits or walks beyond the screen's edge has the ground
// at that edge under him, not the wall or the hole behind it, or half of him would drop into the picture
function treadAsAtEdge(game, fighter, { left, right }) {
  if (missionOf(game).raidersApart) {
    fighter.footX = clamp(fighter.x, left + 1, right - 1);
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
    treadAsAtEdge(game, fighter, { left, right });
    endEntranceOnceInside(game, fighter, { left, right });

    return FREE;
  }

  const margin = edgeMargin(game, fighter);
  const isOnLake = onLake(game, fighter);
  const road = isOnLake ? game.arena : { left, right };
  const held = heldIn(game, fighter);
  const bounds = {
    min: Math.max(road.left + margin, held.min),
    max: Math.min(road.right - margin, laneEnd(game), held.max),
  };
  if (isOnLake) {
    return bounds;
  }

  const room = roomFor(game, fighter, bounds);

  return isFarOut(fighter, room) ? FREE : room;
}
