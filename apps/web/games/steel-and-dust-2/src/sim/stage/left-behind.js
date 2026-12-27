import { VIEW_WIDTH } from '../../config.js';
import { screenEdges } from '../fighters/arena-bounds.js';
import { releaseToken } from '../fighters/tokens.js';
import { missionOf } from './mission.js';

const AT_EDGE = 8;
const SCROLLS = 0.5;
// and this far into the picture he is in the fight again
const IN_VIEW = 24;

const canBeLeft = (game, { def }) => Boolean(missionOf(game).leavesBehind && def.ranged);

const rests = ({ state, airborne }) => !airborne && (state === 'idle' || state === 'walk');

const isLeft = ({ posted }) => posted?.leftWith !== undefined;

function leave(game, raider, { zone, wave }) {
  releaseToken(game, raider);
  raider.posted = { zone, wave, leftWith: raider.hp };
}

// his wave comes as the hero is past him already: he would walk in at his back
export function staysBehind(game, raider) {
  const isPast = canBeLeft(game, raider) && raider.x < screenEdges(game).left;
  if (isPast) {
    leave(game, raider, raider.posted);
  }

  return isPast;
}

export const rememberPost = (game, raider, post) =>
  canBeLeft(game, raider) ? { stood: { ...post, x: raider.x } } : null;

// nor does he follow the hero further than this from there, but on a screen that is shut round them both
const FOLLOWS = 130;

const isShut = ({ arena }) => Boolean(arena) && arena.right - arena.left <= VIEW_WIDTH;

export const hasFollowedFar = (game, { stood, x, facing }) =>
  Boolean(stood) && !isShut(game) && (x - stood.x) * facing >= FOLLOWS;

function hasRunOn(game, left) {
  const { stage } = game;
  const isOn = left - (stage.viewLeft ?? left) > SCROLLS;
  stage.viewLeft = left;

  return isOn;
}

function callBack(raider, { left, right }) {
  const isInView = raider.x > left + IN_VIEW && raider.x < right - IN_VIEW;
  if (isInView || raider.hp < raider.posted.leftWith) {
    raider.posted = null;
  }
}

// on a road that asks for it (`leavesBehind` on its mission) a thrower who stood at a post is not dragged along by the
// edge of a screen that runs on past him, to shoot the hero in the back at the next shut end: he stands where he is, out
// of the fight, till the hero comes back to him or the zone is done
export function leaveBehind(game) {
  if (!missionOf(game).leavesBehind) {
    return;
  }

  const edges = screenEdges(game);
  const runsOn = hasRunOn(game, edges.left);
  for (const raider of game.fighters) {
    if (isLeft(raider)) {
      callBack(raider, edges);
      raider.removed ||= isLeft(raider) && game.stage.zoneIndex > raider.posted.zone;
    } else if (runsOn && raider.stood && rests(raider) && raider.x <= edges.left + AT_EDGE) {
      leave(game, raider, raider.stood);
    }
  }
}
