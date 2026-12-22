import { VIEW_WIDTH } from '../../config.js';
import { clamp } from '../../lib/math.js';
import { waterAt } from '../stage/terrain.js';

const MARGIN = 6;
const ENTRY_DEPTH = 10;
// a boss keeps his whole body on the screen: half his width, in his own units (body-point.js)
const BOSS_HALF_WIDTH = 24;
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
// the boat is alongside, and one on a wall top (stage/posts.js) at his post until his wave comes
const runsFree = (game, fighter) =>
  (fighter === game.player && game.gateRun?.free) || Boolean(fighter.aboard || fighter.posted);

// a raider on a lake is held to the zone, not the screen, whose edge scrolls on with the boats
// and would push it off its deck, or off a perch he is posted on far ahead of them
function onLake(game, { side, x, post }) {
  return side === 'enemy' && Boolean(game.arena) && Boolean(post || waterAt(game.terrain, x)?.lake);
}

function edgeMargin(fighter) {
  return fighter.def?.boss ? (fighter.def.halfWidth ?? BOSS_HALF_WIDTH) * fighter.scale : MARGIN;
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
  if (onLake(game, fighter)) {
    return { min: game.arena.left + margin, max: game.arena.right - margin };
  }

  return { min: left + margin, max: right - margin };
}
