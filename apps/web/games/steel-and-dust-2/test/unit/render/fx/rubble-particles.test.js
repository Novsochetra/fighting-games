import { describe, expect, it } from 'vitest';
import { drawParticles } from '../../../../src/render/fx/particles.js';
import { boundsOf, drawnRects, recordingPainter } from './fx-recorder.js';

const LUMP = {
  kind: 'lump',
  x: 100,
  y: 184,
  size: 3,
  turn: 0,
  life: 60,
  resting: false,
  tones: ['wheat', 'peru', 'maroon'],
};

function drawn(fields) {
  const { painter, log } = recordingPainter();
  drawParticles(painter, [{ ...LUMP, ...fields }]);

  return drawnRects(log);
}

const shapeOf = (fields) => {
  const { left, right, top, bottom } = boundsOf(drawn(fields));

  return [right - left, bottom - top];
};

describe('a lump of a fallen wall', () => {
  it('is lit along its top and dark along its foot, however it lies', () => {
    for (const turn of [0, 1, 2, 3]) {
      const rects = drawn({ turn });
      const [lit] = rects.filter(({ color }) => color === 'wheat');
      const [dark] = rects.filter(({ color }) => color === 'maroon');

      expect(lit.y).toBe(boundsOf(rects).top);
      expect(dark.y + dark.height).toBe(boundsOf(rects).bottom);
    }
  });

  it('turns over as it flies, and lies on its flat side at rest', () => {
    expect(shapeOf({ turn: 2 })).toEqual([3, 6]);
    expect(shapeOf({ turn: 2, resting: true })).toEqual([6, 3]);
  });
});
