import { describe, expect, it } from 'vitest';
import { drawLitCourt } from '../../../src/render/fighters/ap-lit-court.js';
import { createPainter } from '../../../src/render/painter.js';
import { createRecordingContext } from '../../support/recording-canvas.js';

const HER_PLACE = { x: 200, y: 110, left: 7080, alpha: 1 };
const picture = (name, ready = true) => ({ ready, image: { name, width: 384, height: 216 } });
const pictures = (ready) => ({
  'heap-hers-left': picture('left', ready),
  'heap-hers-right': picture('right', ready),
});

function setUp() {
  const { context } = createRecordingContext(null);
  const cut = createRecordingContext(null);
  const createCanvas = (width, height) => ({ width, height, getContext: () => cut.context });

  return { painter: createPainter(context, createCanvas), cut: cut.log };
}

describe('the court as her light finds it', () => {
  it('shows what is right of her lit from the left, and what is left of her from the right', () => {
    const { painter, cut } = setUp();

    expect(drawLitCourt(painter, pictures(true), HER_PLACE)).toBe(true);

    const kept = cut.slice(cut.indexOf('globalCompositeOperation=source-in'));
    expect(kept.filter((line) => line.startsWith('globalComposite'))).toHaveLength(2);
    expect(kept.filter((line) => line.startsWith('drawImage('))).toHaveLength(2);
  });

  it('is left to the glow while its pictures are not there', () => {
    const { painter } = setUp();

    expect(drawLitCourt(painter, pictures(false), HER_PLACE)).toBe(false);
    expect(drawLitCourt(painter, undefined, HER_PLACE)).toBe(false);
  });
});
