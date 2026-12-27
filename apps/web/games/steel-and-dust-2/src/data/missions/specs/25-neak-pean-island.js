import { gridOf } from './25-neak-pean-grid.js';
import { ISLAND_DRESS } from './25-neak-pean-island-dress.js';

const { at, floors } = gridOf(8);

const PAVING = 48;
const POOL = 16;
// the line of the False Naga's pool between the paving and the kerb: it lies further in than the water
// before them, and so is drawn higher
const BOSS_POOL = 28;
const TORN_END = 24;

export const THE_ISLAND = {
  boss: 'falseNaga',
  label: 'The Island',
  scene: 'island',
  tiles: 'np-isle',
  ambience: { water: 0.3, echo: 0.08, calls: { bell: 24 } },
  flood: {
    levels: [POOL, POOL],
    look: 'island',
    // its few glints lie where no stone does: neak-pean-air-island.js
    glints: null,
    // the fight is on the paving, so whoever falls or is thrown in climbs out there; its blows throw
    // him in more often than he jumps short, and he has paid for the blow already. The paving's torn
    // end stands before the pool's left edge
    basins: [
      [at(12), at(16), BOSS_POOL, { within: true, bank: 'left', costs: 5, hidden: TORN_END }],
    ],
  },
  // a paved causeway on low arches between two pools, a step down to the pavilion's door; the pool's
  // stair under the kerb begins with a tread just under the water, to wade on: a jump that falls short
  // comes down there, and the jump back is made from it
  ground: floors({ from: PAVING, to: 384 }, [
    [15, 16],
    [16, 32],
  ]),
  moats: [[at(12), at(15), 'air']],
  // the two pedestals' slabs, over the False Naga's waves, till its drones carry them off
  platforms: [
    { at: 0, width: 28, top: PAVING + 16, kind: 'npPoolSlab28', art: 'npIslePedestalA' },
    { at: 172, width: 28, top: PAVING + 16, kind: 'npPoolSlab28', art: 'npIslePedestalB' },
  ],
  // two low arches, their rings the `is-joins` piece: the False Naga's coil is seen through them as it
  // rises behind the paving. The third is the kerb's, as much lower as the kerb, drowned to its crown
  hollows: [
    [at(1), at(5), 32],
    [at(6), at(10), 32],
    [at(18), at(22), 8],
  ],
  dress: ISLAND_DRESS,
};
