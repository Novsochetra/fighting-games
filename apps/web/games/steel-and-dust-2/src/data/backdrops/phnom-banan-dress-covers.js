// what a raider hides behind, by the names of `COVERS` in 26-phnom-banan-tells.js, and the small
// animals that give him away
import { holding, playing, still } from './phnom-banan-dress-make.js';

export const PHNOM_BANAN_COVERS = {
  ...still(
    `hide-boat hide-bamboo hide-ox-cart hide-fish-baskets hide-juice-cart hide-sack-sledge
     hide-crates hide-stalagmites hide-tub-sledge hide-tower-cornice hide-tower-laterite`,
    { sink: 1 },
  ),
  ...holding('myna', [0, 1, 0], { period: 40 }),
  ...playing('bat-cluster', 3, 40),
  ...holding('myna-flight', [0, 1, 2, 1, 0, 1, 2, 1], { period: 4 }),
  ...playing('bat-burst', 8, 4),
};
