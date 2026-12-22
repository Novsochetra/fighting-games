import { FOOT_SOLDIERS } from './foot-soldiers.js';
import { HEAVIES } from './heavies.js';
import { RANGED } from './ranged.js';

// until their own frames are drawn each fights as the raider whose frames it wears, recoloured;
// the Stone Breaker wears the Warden Ox's frames, drawn as tall as the Juggernaut (about 1.3 heroes)
export const CITADEL_RAIDERS = {
  lurker: { ...FOOT_SOLDIERS.assassin, name: 'Lurker', sprite: 'lurker' },
  firepot: { ...RANGED.bomber, name: 'Fire-pot Thrower', sprite: 'firepot' },
  mantlet: { ...HEAVIES.shield, name: 'Mantlet Guard', sprite: 'mantlet' },
  breaker: { ...HEAVIES.juggernaut, name: 'Stone Breaker', sprite: 'breaker', scale: 0.78 },
};
