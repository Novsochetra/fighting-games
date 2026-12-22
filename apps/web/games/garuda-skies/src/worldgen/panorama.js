import { TAU, clamp } from '../lib/scalar.js';
import { seededRandom } from '../lib/random.js';

export const PANORAMA_WIDTH = 1536;
export const PANORAMA_HEIGHT = 160;

function stampPuff({ pixels, sunAzimuth }, puff, { foot, tall }) {
  const { x, y, radius } = puff;
  const sunSide = Math.sin(sunAzimuth - (x / PANORAMA_WIDTH) * TAU);
  const last = Math.min(PANORAMA_HEIGHT - 1, y + radius);

  for (let cellY = Math.max(foot, Math.ceil(y - radius)); cellY <= last; cellY++) {
    for (let cellX = Math.ceil(x - radius); cellX <= x + radius; cellX++) {
      const acrossX = (cellX - x) / radius;
      const acrossY = (cellY - y) / radius;
      const inside = 1 - acrossX * acrossX - acrossY * acrossY;
      if (inside <= 0) {
        continue;
      }

      const facing = acrossX * sunSide * 0.62 + acrossY * 0.6 + Math.sqrt(inside) * 0.12;
      const lift = ((cellY - foot) / (tall + 12)) * 0.3;
      const column = ((cellX % PANORAMA_WIDTH) + PANORAMA_WIDTH) % PANORAMA_WIDTH;
      const index = (cellY * PANORAMA_WIDTH + column) * 2;
      pixels[index] = 255;
      pixels[index + 1] = 255 * clamp(0.42 + facing * 0.5 + lift, 0, 1);
    }
  }
}

function stampBank(sheet, { middle, span, tall, foot }) {
  const { random } = sheet;
  const puffs = [];

  for (let i = 0; i < 46; i++) {
    const across = (random() + random() - 1) * span;
    const crest = tall * (1 - (across / span) ** 2) ** 1.4;
    const radius = 3 + random() * 7 + (crest / tall) * random() * 9;
    puffs.push({ x: middle + across, y: foot + random() ** 0.7 * crest, radius });
  }

  puffs.sort((first, second) => second.y - first.y);
  for (const puff of puffs) {
    stampPuff(sheet, puff, { foot, tall });
  }
}

export function panorama({ recipe }) {
  const { count, tall: tallest } = recipe.banks;
  const pixels = new Uint8Array(PANORAMA_WIDTH * PANORAMA_HEIGHT * 2);
  const random = seededRandom(1977);
  const sheet = { pixels, random, sunAzimuth: Math.atan2(recipe.sun.x, recipe.sun.z) };

  for (let layer = 0; layer < 3; layer++) {
    for (let i = 0; i < count + layer * 4; i++) {
      stampBank(sheet, {
        middle: random() * PANORAMA_WIDTH,
        span: 20 + random() ** 2 * 100,
        tall: (18 + random() ** 2 * tallest) * (1 - layer * 0.22),
        foot: 26 - layer * 9,
      });
    }
  }

  return { pixels };
}
