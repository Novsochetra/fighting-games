import { describe, expect, it } from 'vitest';
import { wholeFrame } from '../../../src/render/fighters/frame-pieces.js';
import { createTintCache, tintedFrame } from '../../../src/render/fighters/tint.js';
import { RecordingCanvas } from '../../support/recording-canvas.js';

// Bug: the Prism Hunter vanished for as long as a blow lit him, but for a strip of his head. His sheet is
// cut across into bands, and only the flat copy of a frame was put together from all of them: a lit, a
// carved or a recoloured one took a single piece of the sheet, as wide and as tall as the whole of him.
const bands = [4, 6, 20, 10, 2, 1, 40, 6, 12, 15, 8, 11];
const PLAIN = { id: 'plain', inks: new Map() };
const LOOKS = {
  flat: { color: '#ffffff' },
  lit: { color: '#ffffff', lit: true },
  raised: { color: '#ffffff', raised: true },
  carved: { color: '#ffffff', relief: true },
  recoloured: { recolour: PLAIN },
};

function copyOf(look) {
  const createCanvas = (width, height) => Object.assign(new RecordingCanvas(), { width, height });
  const [whole] = wholeFrame(bands);

  return tintedFrame(createTintCache(createCanvas), {
    image: 'sheet',
    key: 'him',
    ...whole,
    ...look,
  });
}

const drawsOf = ({ recording: { log } }) => log.filter((line) => line.startsWith('drawImage'));

describe('a boss whose sheet is cut into bands', () => {
  it.each(Object.entries(LOOKS))('is put together whole for a %s copy', (_, look) => {
    const draws = drawsOf(copyOf(look));
    expect(draws).toContain('drawImage(sheet,4,6,20,10,0,0,20,10)');
    expect(draws).toContain('drawImage(sheet,40,6,12,15,6,10,12,15)');
    expect(draws.filter((line) => line.includes(',20,25,'))).toEqual([]);
  });
});
