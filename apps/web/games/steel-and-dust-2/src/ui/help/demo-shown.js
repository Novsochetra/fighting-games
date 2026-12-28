import { heroById } from '../../data/heroes.js';
import { basicDemosOf } from '../../data/move-demos/basics.js';
import { demoHeroFor, demosOf, hasDemos, pickDemo } from '../../data/move-demos/index.js';
import { moveDemosOf } from '../../data/move-demos/moves.js';
import { weaponShown } from './moves.js';

const DEMOS_OF_TAB = {
  controls: basicDemosOf,
  combos: demosOf,
  moves: (heroId, weapon) => moveDemosOf(heroId, weaponShown(heroById(heroId), weapon)),
};

// the player's own hero first. The Moves tab lists the moves of any hero; the others have only the
// ones who are played out
export function heroShown({ tab, demoHero }, ownHeroId) {
  const heroId = demoHero ?? ownHeroId;

  return tab === 'moves' ? heroId : demoHeroFor(heroId);
}

export function demoShown(state, ownHeroId) {
  const heroId = heroShown(state, ownHeroId);
  const demos = DEMOS_OF_TAB[state.tab];
  if (!demos || !hasDemos(heroId)) {
    return null;
  }

  return { heroId, demo: pickDemo(demos(heroId, state.weapon), state.demo) };
}
