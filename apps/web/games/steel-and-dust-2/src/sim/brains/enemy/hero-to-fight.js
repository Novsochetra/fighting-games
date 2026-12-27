import { heroNear } from '../../coop/heroes.js';
import { missionOf } from '../../stage/mission.js';

// of two heroes a raider goes by where the one near him stands, on a road whose raiders find a way
// (`raidersFindAWay` on its mission) or that has a crew of its own (`crew`); elsewhere the first one's place goes for
// both, as in the recorded run for two
export function heroToFight(game, { x }) {
  const { crew, raidersFindAWay } = missionOf(game);

  return crew || raidersFindAWay ? heroNear(game, x) : game.player;
}
