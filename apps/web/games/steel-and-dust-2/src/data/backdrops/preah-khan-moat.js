import { MOAT_DRESS } from './preah-khan-moat-pieces.js';
import { MOAT_SCENE } from './preah-khan-moat-scene.js';

export const MOAT = {
  scene: MOAT_SCENE,
  dress: MOAT_DRESS,
  // Krut's shadow, and the herons that are up before it (concepts/stages/preah-khan-kampong-svay/scripts/pk_moat_painted_omen.py)
  fx: ['krut-overhead', ...[0, 1, 2, 3, 4, 5, 6].map((i) => `heron-dusk-${i}`)],
};
