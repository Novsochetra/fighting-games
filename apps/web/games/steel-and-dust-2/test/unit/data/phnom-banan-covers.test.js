import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { BRIDGE_BOAT_KINDS, BRIDGE_BOATS } from '../../../src/data/bridge-boats.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { COVERS } from '../../../src/data/missions/specs/26-phnom-banan-tells.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const assets = fileURLToPath(new URL('../../../assets/', import.meta.url));
const read = (path) => readPngAlpha(`${assets}${path}.png`);
const spread = (from, to) => Array.from({ length: to - from }, (_, i) => from + i);
// the low ones of the summit are the towers scene's own, drawn to be seen over
const tall = Object.entries(COVERS).filter(([kind]) => !kind.startsWith('tower'));
const covers = tall.map(([, cover]) => cover);
const boat = BRIDGE_BOAT_KINDS[BRIDGE_BOATS.kind];
const sprite = read('sprites/boats/pb-raiders');

// the columns the hat of the man behind a cover rises over (render/scene/ambient/hide-tell.js)
const hatColumns = (image, boxWidth) => {
  const left = Math.floor((image.width - boxWidth) / 2 + 0.3 * boxWidth);

  return spread(left, left + 16);
};

const heightAt = (image, x) =>
  image.height - 1 - spread(0, image.height).find((y) => image.alpha(x, y) > 0);

describe("Phnom Banan's covers", () => {
  it('stand up to the shoulders of the man who gathers himself behind them', () => {
    for (const [name, { width, height }] of covers) {
      const image = read(`backdrops/phnom-banan/dress/${name}`);
      const heights = hatColumns(image, width).map((x) => heightAt(image, x));
      const median = heights.toSorted((low, high) => low - high)[8];

      expect(median, name).toBeGreaterThanOrEqual(height - 6);
    }
  });

  it('have no half-clear pixel', () => {
    for (const [name] of covers) {
      const image = read(`backdrops/phnom-banan/dress/${name}`);
      const alphas = spread(0, image.height).flatMap((y) =>
        spread(0, image.width).map((x) => image.alpha(x, y)),
      );

      expect(
        alphas.filter((alpha) => alpha > 0 && alpha < 255),
        name,
      ).toEqual([]);
    }
  });
});

describe("the raiders' boat on the Sangker", () => {
  it('has a gunwale under both its men, the whole length they stand on', () => {
    const feet = spread(boat.deckLeft + boat.seats[0], boat.deckLeft + boat.seats[1] + 1);

    expect(feet.filter((x) => sprite.alpha(x, boat.topY) === 0)).toEqual([]);
  });

  it('lies nose to nose with the other boat of the wave without crossing it', () => {
    const mission = MISSIONS.find((one) => one.theme === 'phnomBanan');
    const waves = mission.zones.flatMap((zone) => zone.waves);
    const [ahead, behind] = waves.find(({ ambush }) => ambush === 'berth').spots;
    // the boat from ahead is turned round, so its bow is to the left
    const aheadBow = ahead - (sprite.width - boat.deckLeft - boat.width);
    const behindBow = behind - boat.deckLeft + sprite.width;

    expect(behindBow).toBeLessThanOrEqual(aheadBow);
  });
});
