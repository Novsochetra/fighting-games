import { WALL_DECKS, WALL_DRESS } from './preah-khan-wall-pieces.js';
import { WALL_RIDES } from './preah-khan-wall-rides.js';
import { WALL_SCENE } from './preah-khan-wall-scene.js';

export const WALL = {
  scene: WALL_SCENE,
  dress: WALL_DRESS,
  decks: WALL_DECKS,
  rides: WALL_RIDES,
  fx: ['halo-oil', ...Array.from({ length: 8 }, (_, i) => `gust-brown-${i}`)],
};
