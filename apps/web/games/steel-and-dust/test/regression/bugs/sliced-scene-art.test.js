import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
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

// the longest straight edge facing `side` (-1 left, 1 right) down column x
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

  it('meet the pool roots in one piece where two copies of the strip join', () => {
    const front = strip('pool-front');
    for (let y = 0; y < front.height; y++) {
      expect(front.alpha(front.width - 1, y) > 0, `row ${y}`).toBe(front.alpha(0, y) > 0);
    }
  });

  it("complete the market pier's hut, never sliced by the painting's edge", () => {
    const pier = sprite('pier-market');

    for (let y = 0; y < pier.height; y++) {
      expect(pier.alpha(0, y), `row ${y}`).toBe(0);
    }

    expect(longestEdge(pier, 0, -1)).toBeLessThan(RUN);
  });
});
