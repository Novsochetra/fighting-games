import { NEAK_PEAN_POOLS_DECKS } from './neak-pean-decks-pools.js';

// `walk` is the surface's row in the picture
export const NEAK_PEAN_TEMPLE_DECKS = {
  ...NEAK_PEAN_POOLS_DECKS,
  ...Object.fromEntries(
    [
      // the pedestals' slabs over the False Naga's waves, and the stones of the way the freed water lays at the end
      ['npPoolSlab28', 0],
      // what the Island's two slabs show, each cracked its own way
      ['npIslePedestalA', 0],
      ['npIslePedestalB', 0],
      ['npDrainLintel96', 0],
      ['npDrainShelf64', 0],
      ['npDrainWalk160', 0],
    ].map(([name, walk]) => [name, { file: `decks/${name}`, walk }]),
  ),
};
