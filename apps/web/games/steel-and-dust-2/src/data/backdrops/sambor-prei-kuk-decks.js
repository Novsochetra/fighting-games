import { SAMBOR_PREI_KUK_TOPPLE_DECKS } from './sambor-prei-kuk-topples.js';

const picture = (name, walk, sink) => ({
  file: `decks/${name}`,
  walk,
  ...(sink && { sink }),
});

// `walk` is the picture's row the feet stand on; a hung one gives a row underfoot
const standing = (name) => picture(name, 1);
const hungOn = (name, ropes) => picture(name, ropes, 1);

// each drawn for one rise over the ground under it; on legs, they stand two rows into that ground
const LEGGED = {
  // for 48
  spBamboo64: standing('sp-bamboo-64'),
  // for 40
  spTrestle48: standing('sp-trestle-48'),
  // the same, mended since: another brace, a cracked plank, moss and a coil of rope
  spTrestleMended48: standing('sp-trestle-48-b'),
  // for 24
  spBoardwalk64: standing('sp-boardwalk-64'),
  // the Fig Ruin's: split boards in the forks of two living roots, for 48
  spRootStage64: standing('sp-root-stage-64'),
  // the ravine raiders' lookout on two stands of three thin poles, for 48
  spRaLookout64: standing('sp-ra-lookout-64'),
  // the forest raiders' scaffold of thin bamboo, for 48
  spFoScaffold64: standing('sp-fo-scaffold-64'),
  // the moat raiders' boards on bamboos over the palace wall, for 48 over the gate platform
  spMoatStage160: standing('sp-moat-stage-160'),
  // the resin tappers' floor pegged round their tree
  spFoPerch64: picture('sp-fo-perch-64', 20),
};

// planks on ropes and a slab in the fig's roots take a `hung` from the zone: how far up they hang from
const HUNG = {
  spRopeWalk48: hungOn('sp-rope-walk-48', 104),
  spDigSlab48: hungOn('sp-dig-slab-48', 97),
  // one rope alone, the other end held by the bank or a trunk
  spFoLanding48: picture('sp-fo-landing-48', 82),
  spFoLookout48: picture('sp-fo-lookout-48', 62),
};

const SPANS = {
  spRootBridge96: picture('sp-root-bridge-96', 2),
};

export const SAMBOR_PREI_KUK_DECKS = {
  ...LEGGED,
  ...HUNG,
  ...SPANS,
  ...SAMBOR_PREI_KUK_TOPPLE_DECKS,
};
