import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { NEAK_PEAN_TEMPLE_DECKS } from '../../../src/data/backdrops/neak-pean-decks-temple.js';
import { NEAK_PEAN_DECKS } from '../../../src/data/backdrops/neak-pean-decks.js';
import { NEAK_PEAN_CAUSEWAY_DRESS } from '../../../src/data/backdrops/neak-pean-dress-causeway.js';
import { NEAK_PEAN_CONDUIT_DRESS } from '../../../src/data/backdrops/neak-pean-dress-conduit.js';
import { NEAK_PEAN_EDGE_DRESS } from '../../../src/data/backdrops/neak-pean-dress-edge.js';
import { NEAK_PEAN_GALLOP_DRESS } from '../../../src/data/backdrops/neak-pean-dress-gallop.js';
import { NEAK_PEAN_POOLS_DRESS } from '../../../src/data/backdrops/neak-pean-dress-pools.js';
import { readPngAlpha } from '../../support/png-alpha.js';
import { pngSize } from '../../support/png-size.js';

const FOLDER = join(import.meta.dirname, '../../../assets/backdrops/neak-pean');
const sizeOf = (name) => pngSize(join(FOLDER, `${name}.png`));

const OURS = [NEAK_PEAN_EDGE_DRESS, NEAK_PEAN_GALLOP_DRESS, NEAK_PEAN_CAUSEWAY_DRESS];
const OTHERS = [NEAK_PEAN_POOLS_DRESS, NEAK_PEAN_CONDUIT_DRESS];
const PIECES = OURS.flatMap((table) => Object.entries(table));
const WATER_DECKS = Object.entries(NEAK_PEAN_DECKS).filter(
  ([name]) => !(name in NEAK_PEAN_TEMPLE_DECKS),
);

// so many px a deck's boards may end before or after what is walked on
const BEYOND = 7;

// a roof or a prop may hang out further than the boards one walks on
function boardsBeyond({ file, walk }, named) {
  const image = readPngAlpha(join(FOLDER, `${file}.png`));
  const row = Array.from({ length: image.width }, (_, x) => image.alpha(x, walk + 1) > 0);
  const left = (image.width - named) / 2;

  return { before: left - row.indexOf(true), after: row.lastIndexOf(true) + 1 - left - named };
}

describe('the dressing of Neak Pean by the water', () => {
  it('names no piece twice across its tables', () => {
    const names = [...OURS, ...OTHERS].flatMap((table) => Object.keys(table));

    expect(names.filter((name, i) => names.indexOf(name) !== i)).toEqual([]);
  });

  it('draws every piece from a picture, its frames all of one size', () => {
    for (const [name, piece] of PIECES) {
      const first = sizeOf(piece.file ?? `dress/${name}`);
      for (const frame of piece.frames ?? []) {
        expect(sizeOf(frame), frame).toEqual(first);
      }

      for (const [x, y] of piece.lit ?? []) {
        expect(x, name).toBeLessThan(first.width);
        expect(y, name).toBeLessThan(first.height);
      }
    }
  });

  it('gives a bird that takes off its sitting, leaping and flying frames', () => {
    for (const [name, piece] of PIECES.filter(([, look]) => look.bolts)) {
      const { rests = 1, wings = 2 } = piece.bolts;

      expect(piece.frames.length, name).toBeGreaterThan(rests + wings);
    }
  });

  it('lays the boards of each deck as wide as its name says', () => {
    for (const [name, deck] of WATER_DECKS) {
      const named = Number(name.match(/\d+/)[0]);
      const { before, after } = boardsBeyond(deck, named);

      expect(Math.abs(before), `${name}, left`).toBeLessThanOrEqual(BEYOND);
      expect(Math.abs(after), `${name}, right`).toBeLessThanOrEqual(BEYOND);
    }
  });
});
