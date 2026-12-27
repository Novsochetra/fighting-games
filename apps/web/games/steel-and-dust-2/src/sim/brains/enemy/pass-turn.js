import { heroNear } from '../../coop/heroes.js';
import { gapOfFriends } from '../../fighters/separate.js';
import { onOneLevel } from '../../fighters/terrain-motion.js';
import { releaseToken, takeToken } from '../../fighters/tokens.js';
import { fenceBetween } from '../../hazards/fences.js';
import { missionOf } from '../../stage/mission.js';
import { isBarred } from './in-his-way.js';

// how often, a tick, a raider who may strike takes a turn that is free
const TAKES = 0.03;
// a raider who holds a turn to strike and has not come to the hero for this long lets another have it
const HELD_LONG = 420;
// one who only stands there, at the end of his cart or behind another who strikes, does so sooner
const STOOD_LONG = 150;
// and one behind another on a cart, whom there is no way round, at once
const BARRED_LONG = 20;
const REST = 90;
// two raiders stand no further than this past the gap they keep when one shoves against the other's back
const AT_HIS_BACK = 4;

// another raider who waits for his own turn stands in his way
const standsBefore = (game, raider) => (one) => {
  const ahead = (one.x - raider.x) * raider.facing;

  return (
    one.side === 'enemy' &&
    !one.hasToken &&
    ahead > 0 &&
    ahead < gapOfFriends(one, raider, missionOf(game)) + AT_HIS_BACK
  );
};

const isShutBehind = (game, raider) => game.fighters.some(standsBefore(game, raider));

const isReady = ({ state, ai, posted, def }) =>
  ai.cooldown <= 0 && !posted && !def.ranged && (state === 'idle' || state === 'walk');

// on a road whose raiders keep apart the turn goes to one who stands before him and is as ready, or he would walk
// through him to the front
function whoseTurn(game, raider) {
  const before = missionOf(game).raidersApart && game.fighters.find(standsBefore(game, raider));

  return before && isReady(before) && onOneLevel(game.terrain, before, raider) ? before : raider;
}

export function maybeTakeTurn(game, raider, playerDown) {
  if (!raider.hasToken && raider.ai.cooldown <= 0 && !playerDown && Math.random() < TAKES) {
    takeToken(game, whoseTurn(game, raider));
  }
}

const standsShort = (game, raider, hero) =>
  Boolean(missionOf(game).raidersApart) &&
  !raider.def.ranged &&
  raider.state === 'idle' &&
  Math.abs(hero.x - raider.x) > raider.def.range + 4;

const isKeptOff = (game, raider, hero) =>
  !onOneLevel(game.terrain, raider, hero) ||
  fenceBetween(game, raider.x, hero.x) ||
  isShutBehind(game, raider) ||
  standsShort(game, raider, hero);

function patienceOf(game, raider, hero) {
  if (isBarred(game, raider)) {
    return BARRED_LONG;
  }

  return standsShort(game, raider, hero) ? STOOD_LONG : HELD_LONG;
}

// `ai.turn`: for how long he has had his turn and been kept off the hero, by a rise, a fence or the crowd.
// Kept for good, a few such turns would leave the hero safe from everybody else, so he passes it on, on a road
// whose raiders find a way (`raidersFindAWay` on its mission)
export function passTurnOn(game, raider) {
  if (!missionOf(game).raidersFindAWay) {
    return;
  }

  const { ai } = raider;
  const hero = heroNear(game, raider.x);
  const keptOff = raider.hasToken && isKeptOff(game, raider, hero);

  ai.turn = keptOff ? (ai.turn ?? 0) + 1 : 0;
  if (ai.turn > patienceOf(game, raider, hero)) {
    releaseToken(game, raider);
    ai.cooldown = Math.max(ai.cooldown, REST);
  }
}
