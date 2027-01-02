import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { BOAT_KINDS } from '../../../src/data/boats.js';
import { LAKE_SPRITES } from '../../../src/data/lake-sprites.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const GAME = join(import.meta.dirname, '../../..');
const lakeSprite = (name) =>
  readPngAlpha(join(GAME, 'assets/sprites/lake', LAKE_SPRITES[name].file));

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

  it("sinks the raiders' own engine boat, as long as it sails and with its hull on the same row", () => {
    const boat = (kind) => readPngAlpha(join(GAME, 'assets/sprites/boats', BOAT_KINDS[kind].file));
    const [sailing, wreck] = [boat('speedboat'), boat('speedboatWreck')];

    expect(wreck.width).toBe(sailing.width);
    expect(wreck.height - BOAT_KINDS.speedboatWreck.topY).toBe(
      sailing.height - BOAT_KINDS.speedboat.topY,
    );
  });

  it('sinks the very boat that sailed: the wreck keeps its outline', () => {
    const boat = (kind) => readPngAlpha(join(GAME, 'assets/sprites/boats', BOAT_KINDS[kind].file));
    const [sailing, wreck] = [boat('speedboat'), boat('speedboatWreck')];
    let shared = 0;
    let painted = 0;
    for (let x = 0; x < sailing.width; x++) {
      for (let y = 0; y < sailing.height; y++) {
        painted += sailing.alpha(x, y) > 0 ? 1 : 0;
        shared += sailing.alpha(x, y) > 0 && wreck.alpha(x, y) > 0 ? 1 : 0;
      }
    }

    expect(shared / painted).toBeGreaterThan(0.9);
  });

  it('burns the torch flame clear of both sides of its frame', () => {
    const art = lakeSprite('torch');
    const { frameWidth, frameHeight, frames } = LAKE_SPRITES.torch;
    for (let frame = 0; frame < frames; frame++) {
      for (let y = 0; y < frameHeight; y++) {
        expect(art.alpha(frame * frameWidth, y), `frame ${frame} row ${y}`).toBe(0);
        expect(art.alpha((frame + 1) * frameWidth - 1, y), `frame ${frame} row ${y}`).toBe(0);
      }
    }
  });
});
