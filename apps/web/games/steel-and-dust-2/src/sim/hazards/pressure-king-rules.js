import { KING_BOMB_RULES, flyBomb, flyBombHome } from './pressure-king-bombs.js';
import { KING_FLOOD_RULE, lieFlood } from './pressure-king-flood.js';
import { HARPOON_RULE, flyHarpoon } from './pressure-king-harpoon.js';
import { KING_STEAM_RULE, boilJoint } from './pressure-king-steam.js';
import { KING_WAVE_RULE, runKingWave } from './pressure-king-wave.js';

export const PRESSURE_KING_RULES = {
  kingHarpoon: HARPOON_RULE,
  kingWave: KING_WAVE_RULE,
  ...KING_BOMB_RULES,
  kingSteam: KING_STEAM_RULE,
  kingFlood: KING_FLOOD_RULE,
};

export const PRESSURE_KING_FLIGHT = {
  kingHarpoon: flyHarpoon,
  kingWave: runKingWave,
  kingBomb: flyBomb,
  kingBombBack: flyBombHome,
  kingSteam: boilJoint,
  kingFlood: lieFlood,
};
