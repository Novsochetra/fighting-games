import { describe, expect, it } from 'vitest';
import { MOAT_DRESS as PIECES } from '../../../src/data/backdrops/preah-khan-moat-pieces.js';
import { LILY_MOAT } from '../../../src/data/missions/specs/23-preah-khan-moat.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const ASSETS = new URL('../../../assets/backdrops/preah-khan/', import.meta.url);
const pictureOf = (name) => readPngAlpha(new URL(`${name}.png`, ASSETS));
const offsetOf = (name) => LILY_MOAT.dress.find(([, piece]) => piece === name)[0];

function paintedIn({ width, height, alpha }, rows = height) {
  const out = [];
  for (let y = 0; y < rows; y++) {
    for (let x = 0; x < width; x++) {
      if (alpha(x, y) > 0) {
        out.push([x, y]);
      }
    }
  }

  return out;
}

// every painted pixel that hangs together with the first of the last row, corners counted
function hangingFrom(pixels) {
  const left = new Set(pixels.map(String));
  const reached = [pixels.at(-1)];
  left.delete(String(reached[0]));
  for (const [x, y] of reached) {
    for (let i = 0; i < 9; i++) {
      const next = [x - 1 + (i % 3), y - 1 + Math.floor(i / 3)];
      if (left.delete(String(next))) {
        reached.push(next);
      }
    }
  }

  return left;
}

describe('the stones of the Lily Moat', () => {
  // Bug: a tuft hung up to five rows over the broken corner of the beam that stood where the serpent stands.
  it.each(['serpent', 'stump-painted-0'])(
    'hang together to the last pixel, and nothing floats beside them: %s',
    (name) => {
      const WATER_BEGINS = { 'stump-painted-0': 36 };
      const pixels = paintedIn(pictureOf(`moat/${name}`), WATER_BEGINS[name]);

      expect([...hangingFrom(pixels)]).toEqual([]);
    },
  );

  // a piece that plays is drawn over all that stand still, the quay before it as well
  it('keep the strokes of the water in the drain inside its mouth', () => {
    const [DRAIN_TOP, QUAY_TOP] = [169, 160];
    const quay = pictureOf('moat/near-road');
    const quayLeft = offsetOf('near-road');
    for (const file of PIECES['drain-flow'].frames) {
      const strokes = pictureOf(file);
      const across = offsetOf('drain-flow') - strokes.width / 2 - quayLeft;
      const onStone = paintedIn(strokes).filter(
        ([x, y]) => quay.alpha(x + across, y + DRAIN_TOP - QUAY_TOP) === 255,
      );

      expect(onStone, file).toEqual([]);
    }
  });
});
