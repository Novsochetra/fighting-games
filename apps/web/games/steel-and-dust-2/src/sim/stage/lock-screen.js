import { VIEW_WIDTH } from '../../config.js';
import { heroesOf } from '../coop/heroes.js';
import { cameraTarget } from './camera.js';
import { currentZone } from './mission.js';

// slower than a hero runs: the screen's edge never drags anyone along
const SLIDES = 2;
const NEAR_EDGE = 20;

const isPinned = ({ left, right }) => right - left <= VIEW_WIDTH;

const pinAt = (left) => ({ left, right: left + VIEW_WIDTH });

// a lock wave pins the camera to the screen the hero is on until the wave is beaten, or to one of its
// own (`lockAt`), past the zone's end if need be, which the screen slides on to, also from the one the wave
// before it was fought on; on a lake the boats carry the fight on down the zone, so the screen goes with them
export function lockScreen(game, { lockAt }) {
  if (currentZone(game).lake) {
    return;
  }

  const pinned = isPinned(game.arena) ? game.arena : pinAt(Math.round(cameraTarget(game)));
  game.arena = lockAt > pinned.left ? { ...pinned, slidesTo: lockAt } : pinned;
}

// it waits for a hero at its edge, who may stand before a wall
const holdsUp = (game) => heroesOf(game).some(({ x }) => x < game.arena.left + NEAR_EDGE);

export function slideLock(game) {
  const { arena } = game;
  if (!arena?.slidesTo || holdsUp(game)) {
    return;
  }

  const left = Math.min(arena.left + SLIDES, arena.slidesTo);
  game.arena = left < arena.slidesTo ? { ...pinAt(left), slidesTo: arena.slidesTo } : pinAt(left);
}
