import { BARAY_DECKS, BARAY_DRESS } from './preah-khan-baray-pieces.js';
import { BARAY_SCENE } from './preah-khan-baray-scene.js';

const FAR_DEVIL = Array.from({ length: 16 }, (_, i) => `devil-lake-${i}`);

export const BARAY = {
  scene: BARAY_SCENE,
  dress: BARAY_DRESS,
  decks: BARAY_DECKS,
  // the bull's legs where the water came up them, what it laps round them with, and the dust devil far off
  fx: ['bull-wet', 'leg-laps', ...FAR_DEVIL],
};
