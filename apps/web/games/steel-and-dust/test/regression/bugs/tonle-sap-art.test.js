import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { VIEW_HEIGHT } from '../../../src/config.js';
import { BOAT_KINDS } from '../../../src/data/boats.js';
import { TONLE_SAP } from '../../../src/data/backdrops/tonle-sap.js';
import { LAKE_SPRITES } from '../../../src/data/lake-sprites.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const GAME = join(import.meta.dirname, '../../..');
const lakeSprite = (name) =>
  readPngAlpha(join(GAME, 'assets/sprites/lake', LAKE_SPRITES[name].file));
const prop = (file) => readPngAlpha(join(GAME, 'assets/sprites/props', file));
const strip = (name) => readPngAlpha(join(GAME, 'assets/backdrops/tonle-sap', `${name}.png`));

const NEIGHBOURS = [-1, 0, 1].flatMap((dx) => [-1, 0, 1].map((dy) => [dx, dy]));

function grownPart(image, start, { seen, inFrame }) {
  const key = (x, y) => y * image.width + x;
  const part = [];
  const open = [start];
  seen.add(key(...start));
  while (open.length) {
    const [px, py] = open.pop();
    part.push([px, py]);
    const near = NEIGHBOURS.map(([dx, dy]) => [px + dx, py + dy]).filter(
      ([nx, ny]) => inFrame(nx, ny) && !seen.has(key(nx, ny)) && image.alpha(nx, ny) > 0,
    );
    near.forEach(([nx, ny]) => seen.add(key(nx, ny)));
    open.push(...near);
  }

  return part;
}

// diagonal pixels touch, as the sprite tools that cut this art count them
function touchingParts(image, { left = 0, width = image.width } = {}) {
  const seen = new Set();
  const inFrame = (x, y) => x >= left && x < left + width && y >= 0 && y < image.height;
  const parts = [];
  for (let x = left; x < left + width; x++) {
    for (let y = 0; y < image.height; y++) {
      if (!seen.has(y * image.width + x) && image.alpha(x, y) > 0) {
        parts.push(grownPart(image, [x, y], { seen, inFrame }));
      }
    }
  }

  return parts;
}

const isWarm = ([red, green, blue]) => Math.max(red, green) >= 170 && red - blue >= 70;

describe('the Tonle Sap art, as the Fable review found it', () => {
  it("never cuts the spout's rings off at the bottom of its frames", () => {
    const art = lakeSprite('waterBlast');
    const { frameWidth, frameHeight, frames } = LAKE_SPRITES.waterBlast;

    for (let frame = 0; frame < frames; frame++) {
      for (let x = frame * frameWidth; x < (frame + 1) * frameWidth; x++) {
        expect(art.alpha(x, frameHeight - 1), `frame ${frame}`).toBe(0);
      }
    }
  });

  it("keeps no crumb of the next egret at a frame's edge, where it would flicker", () => {
    const art = lakeSprite('egret');
    const { frameWidth, frames } = LAKE_SPRITES.egret;

    for (let frame = 0; frame < frames; frame++) {
      const left = frame * frameWidth;
      for (const part of touchingParts(art, { left, width: frameWidth })) {
        const xs = part.map(([x]) => x);
        const atEdge = Math.min(...xs) === left || Math.max(...xs) === left + frameWidth - 1;
        expect(atEdge && part.length <= 2, `frame ${frame}`).toBe(false);
      }
    }
  });

  it("hangs no loose specks under the lake gate's lanterns", () => {
    for (const file of ['lake-gate.png', 'lake-gate-broken.png']) {
      const sizes = touchingParts(prop(file)).map((part) => part.length);
      expect(Math.min(...sizes), file).toBeGreaterThanOrEqual(4);
    }
  });

  it("lights the village front's lantern, never the post it hangs from", () => {
    const front = TONLE_SAP.scenes.village.fronts.find((layer) => layer.name === 'village-front');
    const art = strip('village-front');

    for (const [x, y] of front.lights) {
      let warm = 0;
      for (let dx = -2; dx <= 2; dx++) {
        for (let dy = -2; dy <= 2; dy++) {
          warm += art.alpha(x + dx, y + dy) > 0 && isWarm(art.rgb(x + dx, y + dy)) ? 1 : 0;
        }
      }

      expect(warm / 25, `${x},${y}`).toBeGreaterThanOrEqual(0.75);
    }
  });

  it("hangs the village front's lantern whole on the screen, not under its bottom", () => {
    const front = TONLE_SAP.scenes.village.fronts.find((layer) => layer.name === 'village-front');
    const art = strip('village-front');
    const [x, y] = front.lights[0];
    let bottom = y;
    while (art.alpha(x, bottom + 1) > 0) {
      bottom++;
    }

    expect(bottom + front.offsetY).toBeLessThan(VIEW_HEIGHT);
  });

  it("burns one flame on the forest pier's torch, the game's own, not a still painted one too", () => {
    const pier = lakeSprite('pierForest');
    const [x, y] = LAKE_SPRITES.pierForest.flames[0];
    const { frameWidth, frameHeight, anchorX, anchorY } = LAKE_SPRITES.torch;

    for (let px = x - anchorX; px < x - anchorX + frameWidth; px++) {
      for (let py = y - anchorY; py < y - anchorY + frameHeight - 1; py++) {
        expect(pier.alpha(px, py), `${px},${py}`).toBe(0);
      }
    }
  });

  it('lays the boardwalk with upright planks and evenly spaced pilings, even across its seam', () => {
    const ground = strip('ground');
    const repeatsEvery = (period, [top, bottom]) => {
      for (let y = top; y < bottom; y++) {
        for (let x = 0; x < ground.width; x++) {
          const next = (x + period) % ground.width;
          if (ground.colorKey(x, y) !== ground.colorKey(next, y)) {
            return false;
          }
        }
      }

      return true;
    };

    expect(repeatsEvery(11, [0, 18])).toBe(true);
    expect(repeatsEvery(33, [18, ground.height])).toBe(true);
  });

  it("sinks the raiders' own engine boat, as long as it sails and with its hull on the same row", () => {
    const boat = (kind) => readPngAlpha(join(GAME, 'assets/sprites/boats', BOAT_KINDS[kind].file));
    const [sailing, wreck] = [boat('speedboat'), boat('speedboatWreck')];

    expect(wreck.width).toBe(sailing.width);
    expect(wreck.height - BOAT_KINDS.speedboatWreck.topY).toBe(
      sailing.height - BOAT_KINDS.speedboat.topY,
    );
  });

  it("lights the market pier's paper lanterns along their pole, never its brass bell", () => {
    const rows = new Set(LAKE_SPRITES.pierMarket.lights.map(([, y]) => y));

    expect(rows.size).toBe(1);
  });
});
