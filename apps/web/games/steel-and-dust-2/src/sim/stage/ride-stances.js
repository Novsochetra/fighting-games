import { heroesOf } from '../coop/heroes.js';
import { isStone } from '../bosses/stone.js';
import { refreshPose } from '../pose/refresh-pose.js';
import { updateScarf } from '../pose/scarf.js';

const ON_FOOT = new Set(['walk', 'run']);

// the tick the heroes board, their held keys still walk them on; a ride that asks (`standAboard`)
// stands them still from its first step, so none runs on the spot the whole way
export function standAboard(game, ride) {
  if (!ride.standAboard || ride.time !== 1) {
    return;
  }

  for (const hero of heroesOf(game).filter((each) => ON_FOOT.has(each.state))) {
    Object.assign(hero, { state: 'idle', vx: 0, stateTime: 0 });
  }
}

// a boss who waits in the zone ahead stands at ease there as the ride shows him: the tick the
// heroes board he was already stepped toward them once, so he is stood still again
export function stepWaiting(game, ride) {
  const ahead = game.fighters.filter(({ side, onRide }) => side === 'enemy' && !onRide);
  for (const waiting of ahead) {
    if (ride.time === 1 && !isStone(waiting)) {
      Object.assign(waiting, { state: 'idle', vx: 0 });
    }

    waiting.animTime++;
    refreshPose(waiting);
  }
}

export function poseHeroes(game) {
  for (const hero of heroesOf(game).filter((each) => !each.away)) {
    hero.animTime++;
    refreshPose(hero);
    updateScarf(hero, game.tickCount);
  }
}
