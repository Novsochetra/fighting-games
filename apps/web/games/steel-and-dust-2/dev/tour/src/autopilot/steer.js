import { exitWaiting, isRiding } from '../../../../src/sim/stage/exits.js';
import { isFightingRide } from '../../../../src/sim/stage/ride-fights.js';
import { steerBridge } from './felling.js';
import { nearestFoe } from './foes.js';
import { wayToMiddle } from './on-deck.js';
import { HIGH_ABOVE, REACH, hasToJump, idle, isFencedIn, strikesNow, walkOn } from './walking.js';

const ABOARD = 4;

function fight(game, foe) {
  const hero = game.player;
  const gap = foe.x - hero.x;
  const intent = idle();

  if (Math.abs(gap) > REACH) {
    intent.move = Math.sign(gap);
    intent.jump = hasToJump(game, intent.move);
    intent.light = isFencedIn(game, intent.move) && strikesNow(game);

    return intent;
  }

  if (Math.sign(gap) !== hero.facing) {
    intent.move = Math.sign(gap);
  }

  intent.light = strikesNow(game);
  intent.jump = hero.y - foe.y > HIGH_ABOVE;

  return intent;
}

// a lift or giving floor moves only once the hero stands on it, so he must get on
function boardExit(game, memory, exit) {
  const gap = exit.x + exit.width / 2 - game.player.x;
  if (Math.abs(gap) <= ABOARD) {
    return idle();
  }

  return walkOn(game, memory, Math.sign(gap));
}

// what the road itself asks of him before he goes on: to be carried over a lake, or to fell his bridge
function crossOver(game, memory) {
  const way = wayToMiddle(game);

  return way === null ? steerBridge(game, memory) : { ...idle(), move: way };
}

const onlyRides = (game) => isRiding(game) && !isFightingRide(game);

export function steer(game, memory, zone) {
  if (game.mode !== 'play' || onlyRides(game) || game.player.state === 'ko') {
    return idle();
  }

  const foe = nearestFoe(game);
  if (foe) {
    return fight(game, foe);
  }

  if (isRiding(game)) {
    return idle();
  }

  const crossing = crossOver(game, memory);
  if (crossing) {
    return crossing;
  }

  if (exitWaiting(game) && zone?.exit) {
    return boardExit(game, memory, zone.exit);
  }

  return walkOn(game, memory);
}
