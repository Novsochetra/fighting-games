import { commitScore } from '../combat/combo.js';
import { hasLivesLeft, loseLife } from '../stage/lives.js';
import { missionOf } from '../stage/mission.js';
import { reviveHero } from '../stage/revive.js';
import { endRun } from '../stage/run-end.js';
import { allHeroesDown } from './heroes.js';

// in a run for two the lives are shared: a hero who falls with one left gets straight back up on
// it, with no menu to stop the other's fight. With none left they stay down, and the run ends
// once no hero is left standing. A road with `leavesFallen` lets the other go on without the fallen
// one; on every other road the screen still holds them both
export function heroFell(game, hero) {
  loseLife(game);
  if (hasLivesLeft(game)) {
    reviveHero(game, hero);
    return;
  }

  Object.assign(hero, { out: true, leftBehind: Boolean(missionOf(game).leavesFallen) });
  if (allHeroesDown(game)) {
    game.mode = 'over';
    commitScore(game);
    endRun(game, false);
  }
}
