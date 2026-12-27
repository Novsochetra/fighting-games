import { heroNear } from '../../coop/heroes.js';
import { arenaBounds } from '../../fighters/arena-bounds.js';
import { missionOf } from '../../stage/mission.js';

const isRaiders = ({ side }) => side === 'enemy';

const isThrowing = ({ def, state }) => Boolean(def?.ranged) && state === 'attack';

// with a shut end of the fight at his back a hero has nowhere to go: so near to one (`fairEnds` on its mission, px) only
// one shot at a time comes at him
export function waitsForShot(game, slinger) {
  const { fairEnds } = missionOf(game);
  if (!fairEnds || !game.arena) {
    return false;
  }

  const hero = heroNear(game, slinger.x);
  const { min, max } = arenaBounds(game, hero);
  if (Math.min(hero.x - min, max - hero.x) >= fairEnds) {
    return false;
  }

  return (
    game.projectiles.some(isRaiders) ||
    game.fighters.some((one) => one !== slinger && isRaiders(one) && isThrowing(one))
  );
}
