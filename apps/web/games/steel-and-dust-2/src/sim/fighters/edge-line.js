import { missionOf } from '../stage/mission.js';
import { screenEdges } from './arena-bounds.js';
import { brinkToward, reachOf } from './reach.js';
import { gapOfFriends } from './separate.js';
import { nudge, onOneLevel } from './terrain-motion.js';

const AT_EDGE = 8;
// quicker than a hero runs, or the screen would leave him no way to win any ground on it
const CATCHES_UP = 3;

const isDragged = ({ side, state, airborne, entering, aboard, posted }) =>
  side === 'enemy' && state !== 'ko' && !(airborne || entering || aboard || posted);

// a step before them stops the line: nobody is dragged on into its face, half his body long
function roomBefore(game, raider) {
  const { behind = 0, before = 0 } = reachOf(missionOf(game), raider) ?? {};
  const body = Math.max(behind, before);
  const brink = body && brinkToward(game.terrain, raider, 1, body + CATCHES_UP);

  return brink?.isFace ? Math.max(0, brink.at - 1 - body) : Infinity;
}

// a screen that runs on with the hero takes along whoever it has caught up with, all of them on its very edge: on a
// road whose raiders keep apart (`raidersApart` on its mission) they come on in a line
export function lineUpAtEdge(game) {
  const road = missionOf(game);
  if (!road.raidersApart) {
    return;
  }

  const [hindmost, ...others] = game.fighters
    .filter(isDragged)
    .sort((one, other) => one.x - other.x);
  if (!hindmost || hindmost.x > screenEdges(game).left + AT_EDGE) {
    return;
  }

  let last = hindmost;
  for (const raider of others.filter((one) => onOneLevel(game.terrain, hindmost, one))) {
    const short = gapOfFriends(last, raider, road) - (raider.x - last.x);
    if (short <= 0) {
      return;
    }

    nudge(game.terrain, raider, Math.min(CATCHES_UP, short, roomBefore(game, raider)));
    last = raider;
  }
}
