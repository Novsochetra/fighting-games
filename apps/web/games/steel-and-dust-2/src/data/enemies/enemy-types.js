import { BEAST_BOSSES } from './types/beast-bosses.js';
import { BOSSES } from './types/bosses.js';
import { CAVE_RAIDERS } from './cave-raiders.js';
import { CITADEL_BOSSES } from './types/citadel-bosses.js';
import { CITADEL_RAIDERS } from './types/citadel-raiders.js';
import { FALSE_NAGA } from './types/false-naga.js';
import { FLOOD_BOSSES } from './types/flood-bosses.js';
import { FOOT_SOLDIERS } from './types/foot-soldiers.js';
import { GHOST_BOSSES } from './types/ghost-bosses.js';
import { GRAVITY_WARDEN } from './types/gravity-warden.js';
import { PRESSURE_KING } from './types/pressure-king.js';
import { HEAVIES } from './types/heavies.js';
import { HEAP_RAIDERS } from './types/heap-raiders.js';
import { HILL_BOSSES } from './types/hill-bosses.js';
import { ISLAND_BOSSES } from './types/island-bosses.js';
import { JUNGLE_RAIDERS } from './types/jungle-raiders.js';
import { PROW_RAIDERS } from './types/prow-raiders.js';
import { QUARRY_RAIDERS } from './types/quarry-raiders.js';
import { RANGED } from './types/ranged.js';
import { HIVE_TITAN } from './types/hive-titan.js';
import { RIVER_RAIDERS } from './types/river-raiders.js';
import { SKY_BOSSES } from './types/sky-bosses.js';
import { STONE_BOSSES } from './types/stone-bosses.js';
import { SUMMIT_BOSSES } from './types/summit-bosses.js';
import { SIEGE_BRUTE } from './types/siege-brute.js';
import { SIGNAL_TYRANT } from './types/signal-tyrant.js';
import { TEMPLE_BOSSES } from './types/temple-bosses.js';
import { TEMPLE_RAIDERS } from './types/temple-raiders.js';
import { WALL_BOSSES } from './types/wall-bosses.js';
import { WALL_SOLDIERS } from './types/wall-soldiers.js';
import { WARLORD_BOSSES } from './types/warlord-bosses.js';

export const ENEMY_TYPES = {
  ...FOOT_SOLDIERS,
  ...RANGED,
  ...HEAVIES,
  ...BOSSES,
  ...BEAST_BOSSES,
  ...WARLORD_BOSSES,
  ...TEMPLE_BOSSES,
  ...JUNGLE_RAIDERS,
  ...SKY_BOSSES,
  ...SUMMIT_BOSSES,
  ...HILL_BOSSES,
  ...ISLAND_BOSSES,
  ...CITADEL_BOSSES,
  ...CITADEL_RAIDERS,
  ...FLOOD_BOSSES,
  ...RIVER_RAIDERS,
  ...TEMPLE_RAIDERS,
  ...STONE_BOSSES,
  ...HEAP_RAIDERS,
  ...GHOST_BOSSES,
  ...PROW_RAIDERS,
  ...FALSE_NAGA,
  ...WALL_BOSSES,
  ...HIVE_TITAN,
  ...QUARRY_RAIDERS,
  ...WALL_SOLDIERS,
  ...CAVE_RAIDERS,
  ...GRAVITY_WARDEN,
  ...SIGNAL_TYRANT,
  ...PRESSURE_KING,
  ...SIEGE_BRUTE,
};
