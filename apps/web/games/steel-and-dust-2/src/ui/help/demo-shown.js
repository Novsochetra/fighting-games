import { heroById } from '../../data/heroes.js';
import { basicDemosOf } from '../../data/move-demos/basics.js';
import { demosOf, pickDemo } from '../../data/move-demos/index.js';
import { moveDemosOf } from '../../data/move-demos/moves.js';

const DEMOS_OF_TAB = {
  controls: basicDemosOf,
  combos: demosOf,
  moves: moveDemosOf,
};

export const heroShown = ({ demoHero }, ownHeroId) => heroById(demoHero ?? ownHeroId).id;

export function demoShown(state, ownHeroId) {
  const heroId = heroShown(state, ownHeroId);
  const demos = DEMOS_OF_TAB[state.tab];

  return demos ? { heroId, demo: pickDemo(demos(heroId), state.demo) } : null;
}
