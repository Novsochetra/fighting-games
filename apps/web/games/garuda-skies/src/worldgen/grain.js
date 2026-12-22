import { GRAIN_SIZE } from '../config.js';
import { seededRandom } from '../lib/random.js';
import { clamp } from '../lib/scalar.js';
import { fractal } from './noise.js';

const toByte = (value) => clamp(128 + value * 190, 0, 255);

export function grain() {
  const pixels = new Uint8Array(GRAIN_SIZE * GRAIN_SIZE * 4);
  const random = seededRandom(31);

  for (let y = 0; y < GRAIN_SIZE; y++) {
    for (let x = 0; x < GRAIN_SIZE; x++) {
      const index = (y * GRAIN_SIZE + x) * 4;
      const mapX = x / GRAIN_SIZE;
      const mapY = y / GRAIN_SIZE;
      const streak = { period: 16, octaves: 3, salt: 141, gain: 0.7 };
      pixels[index] = toByte(fractal(mapX, mapY, { period: 8, octaves: 4, salt: 41 }));
      pixels[index + 1] = toByte(fractal(mapX, mapY, streak));
      pixels[index + 2] = toByte(fractal(mapX, mapY, { period: 4, octaves: 3, salt: 241 }));
      pixels[index + 3] = random() * 255;
    }
  }

  return { pixels };
}
