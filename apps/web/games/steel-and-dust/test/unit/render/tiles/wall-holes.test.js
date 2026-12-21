import { describe, expect, it, vi } from 'vitest';
import { drawWallHoles } from '../../../../src/render/tiles/wall-holes.js';
import { RecordingCanvas } from '../../../support/recording-canvas.js';

const stretch = { from: 1000, to: 2000, kit: 'atlas', zone: { tiles: { backs: [] } } };
const hole = { x: 1977, y: 113, width: 23, height: 8 };

function drawHoles(holes, frames = 1) {
  const createCanvas = vi.fn((width, height) =>
    Object.assign(new RecordingCanvas(), { width, height }),
  );
  const tiles = { createCanvas, backs: {}, dress: {} };
  const laid = { height: 216, behind: { stretch, terrain: {}, tiles, shading: {}, still: [] } };
  const context = { drawImage: vi.fn() };
  for (let i = 0; i < frames; i++) {
    drawWallHoles(context, { holes, stretch, tiles, laid });
  }

  return { createCanvas, drawImage: context.drawImage };
}

describe('the holes in a wall', () => {
  it('show the same place of the picture behind it', () => {
    const { createCanvas, drawImage } = drawHoles([hole]);

    const behind = createCanvas.mock.results[0].value;
    expect(drawImage.mock.calls).toEqual([[behind, 977, 113, 23, 8, 1977, 113, 23, 8]]);
  });

  it('lay the picture behind once, and only when a brick has fallen', () => {
    expect(drawHoles([hole, hole], 3).createCanvas).toHaveBeenCalledOnce();
    expect(drawHoles([], 3).createCanvas).not.toHaveBeenCalled();
  });

  it('are left to the stretch they are in', () => {
    expect(drawHoles([{ ...hole, x: 2100 }]).drawImage).not.toHaveBeenCalled();
  });
});
