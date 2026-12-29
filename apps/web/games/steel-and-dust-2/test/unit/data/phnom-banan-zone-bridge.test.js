import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { PHNOM_BANAN_DECKS } from '../../../src/data/backdrops/phnom-banan-decks.js';
import { PHNOM_BANAN_DRESS } from '../../../src/data/backdrops/phnom-banan-dress.js';
import { PHNOM_BANAN_BRIDGE_MADE } from '../../../src/data/backdrops/phnom-banan-dress-zone-bridge.js';
import {
  BRIDGE_APPROACH,
  BRIDGE_DRESS,
  BRIDGE_FLOATS,
} from '../../../src/data/missions/specs/26-phnom-banan-bridge-dress.js';
import { SANGKER_BRIDGE } from '../../../src/data/missions/specs/26-phnom-banan-bridge.js';
import { readPngAlpha } from '../../support/png-alpha.js';
import { isEmerald, isPlum, paintedHues } from '../../support/png-hues.js';

const folder = fileURLToPath(new URL('../../../assets/backdrops/phnom-banan/', import.meta.url));
const read = (path) => readPngAlpha(`${folder}${path}.png`);
const framesOf = ([name, { frames }]) => (frames ?? [`dress/${name}`]).map(read);

const WATER_ROW = 196;
const ROAD_ROW = 184;
const made = Object.entries(PHNOM_BANAN_BRIDGE_MADE);
const decks = Object.entries(PHNOM_BANAN_DECKS).filter(([name]) => name.startsWith('br'));
const isClean = (colour) => !isPlum(colour) && !isEmerald(colour);
const touches = (image, y) =>
  Array.from({ length: image.width }, (_, x) => image.alpha(x, y)).some(Boolean);

describe("the Sangker bridge's own pieces", () => {
  it('keep to sixteen clean colours, each frame as large as the last', () => {
    for (const piece of made) {
      const images = framesOf(piece);
      const sizes = images.map(({ width, height }) => `${width}x${height}`);

      expect(new Set(sizes).size, piece[0]).toBe(1);
      for (const image of images) {
        expect(paintedHues(image).length, piece[0]).toBeLessThanOrEqual(16);
        expect(paintedHues(image).every(isClean), piece[0]).toBe(true);
      }
    }
  });

  it('are all known to the road that places them', () => {
    const placed = [...BRIDGE_DRESS, ...BRIDGE_APPROACH, ...BRIDGE_FLOATS].map(([, name]) => name);

    expect(placed.filter((name) => !PHNOM_BANAN_DRESS[name])).toEqual([]);
  });

  it('have decks with a floor to walk on', () => {
    expect(decks).toHaveLength(4);
    for (const [name, { file, walk }] of decks) {
      expect(touches(read(file), walk), name).toBe(true);
    }
  });
});

describe('what stands in the river under the bridge', () => {
  it('has the posts of the rope walk in it, not over it', () => {
    const walk = SANGKER_BRIDGE.platforms.find(({ kind }) => kind === 'brRopeWalk96');
    const deck = PHNOM_BANAN_DECKS.brRopeWalk96;
    const image = read(deck.file);
    const foot = ROAD_ROW - walk.top - deck.walk + image.height;

    expect(foot).toBeGreaterThan(WATER_ROW);
    expect(touches(image, image.height - 1)).toBe(true);
  });

  it('has the legs of the stage down on the landing under it', () => {
    const stage = SANGKER_BRIDGE.platforms.find(({ kind }) => kind === 'brStage192');
    const [, landing] = SANGKER_BRIDGE.ground.findLast(([offset]) => offset <= stage.at);

    expect(read('decks/brStage192').height).toBe(stage.top - landing);
  });

  it('has the water of the Riverbank go on in the same strokes', () => {
    for (const sheet of ['clear-depth-0', 'clear-shore-0']) {
      const [river, bridge] = ['river', 'bridge'].map((look) => read(`fx/${look}-${sheet}`));

      expect(paintedHues(bridge)).toEqual(paintedHues(river));
    }
  });
});
