import { VIEW_WIDTH } from '../../config.js';
import { clamp } from '../../lib/math.js';
import { waterAt } from '../stage/terrain.js';

const MARGIN = 6;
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

// between two roads the hero runs off screen and back on, and a raider stays aboard its engine
// boat until the boat is alongside
const runsFree = (game, fighter) =>
  (fighter === game.player && game.gateRun?.free) || Boolean(fighter.aboard);

// a raider on a lake is held to the zone, not the screen, whose edge scrolls on with the boats
// and would push it off its deck
function onLake(game, fighter) {
  return fighter.side === 'enemy' && Boolean(game.arena) && waterAt(game.terrain, fighter.x)?.lake;
}

// raiders walking in from off screen are free until they are well inside; checking that here
// is what ends their entrance
export function arenaBounds(game, fighter) {
  if (runsFree(game, fighter)) {
    return FREE;
  }

  const { left, right } = screenEdges(game);
  if (fighter.side === 'enemy' && fighter.entering) {
    if (fighter.x > left + 10 && fighter.x < right - 10) {
      fighter.entering = false;
    }

    return FREE;
  }

  const margin = fighter.def?.boss
    ? (fighter.def.halfWidth ?? BOSS_HALF_WIDTH) * fighter.scale
    : MARGIN;
  if (onLake(game, fighter)) {
    return { min: game.arena.left + margin, max: game.arena.right - margin };
  }

  return { min: left + margin, max: right - margin };
}
