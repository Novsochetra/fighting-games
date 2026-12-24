import { describe, expect, it, vi } from 'vitest';
import { drawFx, fxPath } from '../../../../src/render/scene/ambient/fx-sprite.js';
import { createPainter } from '../../../../src/render/painter.js';
import { RecordingCanvas, createRecordingContext } from '../../../support/recording-canvas.js';
import { drawnPieces, fakeFx } from './fx-fakes.js';

function drawn(sprites, box) {
  const { context, log } = createRecordingContext(null);
  const shown = drawFx(createPainter(context), sprites, 'fx-orb', box);

  return { shown, log };
}

describe('painted light', () => {
  it('is added onto the picture, unless it is laid on as it is', () => {
    const sprites = fakeFx(['fx-orb']);

    expect(drawn(sprites, { x: 4, y: 6 }).log).toContain('globalCompositeOperation=lighter');
    expect(drawn(sprites, { x: 4, y: 6, blend: 'source-over' }).log).toContain(
      'globalCompositeOperation=source-over',
    );
  });

  it('draws its dark edge first, on four sides, when asked', () => {
    const { log } = drawn(fakeFx(['fx-orb']), { x: 4, y: 6, edge: 0.5 });

    expect(drawnPieces(log)).toEqual([...Array(4).fill('fx-orb-edge'), 'fx-orb']);
  });

  it('shows only its top share as it crawls in', () => {
    const { log } = drawn(fakeFx(['fx-orb']), { x: 0, y: 0, shown: 0.5 });

    expect(log).toContain('drawImage(fx-orb,0,0,12,12,0,0,12,12)');
  });

  it('draws nothing and says so while the picture is missing', () => {
    const { shown, log } = drawn({}, { x: 0, y: 0 });

    expect(shown).toBe(false);
    expect(log).toEqual([]);
  });

  it("comes from the road's fx, or from the folder its name gives", () => {
    expect(fxPath('assets/road', 'halo')).toBe('assets/road/fx/halo.png');
    expect(fxPath('assets/road', 'dress/duck-0')).toBe('assets/road/dress/duck-0.png');
  });

  it('makes its dark edge once, as it is first asked for', () => {
    const createCanvas = vi.fn(() => new RecordingCanvas());
    const sprites = fakeFx(['fx-orb']);
    const piece = Object.assign(sprites['fx-orb'], { edge: null, loaders: { createCanvas } });

    drawn(sprites, { x: 4, y: 6 });
    expect(createCanvas).not.toHaveBeenCalled();

    drawn(sprites, { x: 4, y: 6, edge: 0.5 });
    drawn(sprites, { x: 4, y: 6, edge: 0.5 });
    expect(createCanvas).toHaveBeenCalledOnce();
    expect(piece.edge.getContext('2d').globalCompositeOperation).toBe('source-in');
  });
});
