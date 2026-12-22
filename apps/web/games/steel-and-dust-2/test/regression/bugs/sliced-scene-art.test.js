import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { sceneSpan } from '../../../src/render/scene/zone-scenes.js';
import { readPngAlpha } from '../../support/png-alpha.js';

// the round 4 paintings ran their end props off the canvas, and the strips first built from them
// kept those props sliced down one side: a straight edge of at least RUN rows with solid paint
// DEPTH columns deep behind it, which a post or a wall in the painting is too thin to make
const RUN = 24;
const DEPTH = 6;
const GAME = join(import.meta.dirname, '../../..');
const strip = (name) => readPngAlpha(join(GAME, 'assets/backdrops/tonle-sap', `${name}.png`));
const sprite = (name) => readPngAlpha(join(GAME, 'assets/sprites/lake', `${name}.png`));

function painted(image, x, y) {
  return x >= 0 && x < image.width && y >= 0 && y < image.height && image.alpha(x, y) > 0;
}

function solidBehind(image, x, y, side) {
  for (let depth = 0; depth < DEPTH; depth++) {
    if (!painted(image, x - side * depth, y)) {
      return false;
    }
  }

  return !painted(image, x + side, y);
}

function longestEdge(image, x, side) {
  let longest = 0;
  let run = 0;
  for (let y = 0; y < image.height; y++) {
    run = solidBehind(image, x, y, side) ? run + 1 : 0;
    longest = Math.max(longest, run);
  }

  return longest;
}

describe('the Tonle Sap scenes, mended where their paintings were sliced', () => {
  it('stand the grey stilt house whole in the village', () => {
    expect(longestEdge(strip('village-near'), 415, -1)).toBeLessThan(RUN);
  });

  it('finish every market stall on its own edge: fruit, fish racks and shop', () => {
    const market = strip('market-near');
    const cuts = [
      [12, -1],
      [323, 1],
      [491, -1],
      [634, 1],
    ];

    for (const [x, side] of cuts) {
      expect(longestEdge(market, x, side), `column ${x}`).toBeLessThan(RUN);
    }
  });

  it("drop the scrap of a post that hung by the village's gap", () => {
    const front = strip('village-front');
    for (let x = 540; x < front.width; x++) {
      for (let y = 0; y < front.height; y++) {
        expect(front.alpha(x, y), `${x},${y}`).toBe(0);
      }
    }
  });

  it('end the pool front on open water at both sides, its roots whole in one arch', () => {
    const front = strip('pool-front');
    for (let y = 0; y < front.height; y++) {
      expect(front.alpha(0, y), `left, row ${y}`).toBe(0);
      expect(front.alpha(front.width - 1, y), `right, row ${y}`).toBe(0);
    }
  });

  // the painting cut the fig's canopy flat along one row, a thin band over a huge trunk; its crown
  // is now round 6's whole dome, standing high over the trunk at column 224
  it('crown the fig over the pool high and round, never a band cut on one straight row', () => {
    const near = strip('pool-near');
    const tops = [];
    for (let x = 130; x < 308; x++) {
      let y = 0;
      while (y < near.height && near.alpha(x, y) === 0) {
        y++;
      }

      tops.push(y);
    }

    const flattest = Math.max(...tops.map((top) => tops.filter((other) => other === top).length));
    expect(Math.min(...tops)).toBeGreaterThan(0);
    expect(tops[224 - 130]).toBeLessThan(20);
    expect(Math.max(...tops) - Math.min(...tops)).toBeGreaterThan(20);
    expect(flattest).toBeLessThan(178 * 0.3);
  });

  it("complete the market pier's hut, never sliced by the painting's edge", () => {
    const pier = sprite('pier-market');

    for (let y = 0; y < pier.height; y++) {
      expect(pier.alpha(0, y), `row ${y}`).toBe(0);
    }

    expect(longestEdge(pier, 0, -1)).toBeLessThan(RUN);
  });

  it("open the pool's water clear of the boardwalk, one strip over its whole scene", () => {
    const tonleSap = MISSIONS.find((mission) => mission.theme === 'tonleSap');
    const pool = tonleSap.zones.findIndex((zone) => zone.scene === 'pool');
    const span = sceneSpan(tonleSap, pool);
    const water = strip('pool-water');
    const firstColumn = Array.from({ length: water.height }, (_, y) => water.alpha(0, y));

    expect(firstColumn.every((alpha) => alpha === 0)).toBe(true);
    expect(water.width).toBeGreaterThanOrEqual(span.to - span.from);
  });

  it("keep the pool's sky clear over the closing gate, and the village's free of a stray lantern", () => {
    const clear = (image, [left, top, right, bottom]) => {
      for (let x = left; x <= right; x++) {
        for (let y = top; y <= bottom; y++) {
          expect(image.alpha(x, y), `${x},${y}`).toBe(0);
        }
      }
    };

    clear(strip('pool-near'), [333, 103, 347, 185]);
    clear(strip('village-near'), [531, 86, 535, 92]);
  });

  it("end the market on its shop, no stall left to slide behind the market pier's hut", () => {
    const market = strip('market-near');
    for (let x = 571; x < market.width; x++) {
      for (let y = 0; y < market.height; y++) {
        expect(market.alpha(x, y), `${x},${y}`).toBe(0);
      }
    }
  });
});
