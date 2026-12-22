import { describe, expect, it } from 'vitest';
import { drawParticles } from '../../../../src/render/fx/particles.js';
import { boundsOf, drawnRects, recordingPainter } from './fx-recorder.js';

const SPLINTER = {
  kind: 'deadwood',
  shape: 'sliver',
  x: 100,
  y: 184,
  size: 2,
  turn: 0,
  spin: 1,
  life: 40,
  wait: 0,
  resting: false,
  tones: ['wheat', 'peru'],
};

function drawn(fields) {
  const { painter, log } = recordingPainter();
  drawParticles(painter, [{ ...SPLINTER, ...fields }]);

  return drawnRects(log);
}

const shapeOf = (fields) => {
  const { left, right, top, bottom } = boundsOf(drawn(fields));

  return { wide: right - left, tall: bottom - top };
};

describe('a splinter of the dead tree', () => {
  it('is not seen before the part of the trunk it breaks off has landed', () => {
    expect(drawn({ wait: 3 })).toEqual([]);
  });

  it('turns over as it flies, and lies flat at rest', () => {
    const upright = shapeOf({ turn: 4, life: 0 });
    const lying = shapeOf({ turn: 4, life: 0, resting: true });

    expect(upright.tall).toBeGreaterThan(upright.wide);
    expect(lying.wide).toBeGreaterThan(lying.tall);
  });

  it('may be a curl of bark, as small whichever way it lies open', () => {
    for (const turn of [0, 1, 2, 3]) {
      expect(shapeOf({ shape: 'curl', turn, life: 0 })).toEqual({ wide: 4, tall: 4 });
    }
  });
});
