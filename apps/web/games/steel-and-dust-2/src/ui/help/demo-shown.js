import { basicDemosOf } from '../../data/move-demos/basics.js';
import { demosOf, pickDemo } from '../../data/move-demos/index.js';
import { moveDemosOf } from '../../data/move-demos/moves.js';

const ofKinds = (demos, kinds) => demos.filter(({ kind }) => kinds.includes(kind));

const HERO_DEMOS = {
  combos: (heroId) => ofKinds(demosOf(heroId), ['combo']),
  moves: (heroId) => ofKinds(moveDemosOf(heroId), ['light', 'heavy', 'air']),
  special: (heroId) => ofKinds(demosOf(heroId), ['special', 'ultimate']),
};

function demosOn({ page, tab }, heroId) {
  if (page === 'controls' && tab !== 'two') {
    return basicDemosOf(heroId);
  }

  return page === 'hero' ? HERO_DEMOS[tab](heroId) : [];
}

export function demosShown(state, heroId) {
  const demos = demosOn(state, heroId);

  return { demos, demo: demos.length > 0 ? pickDemo(demos, state.demo) : null };
}
