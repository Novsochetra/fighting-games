import { describe, expect, it } from 'vitest';
import { castShade, shadeWalls } from '../../../../src/render/tiles/strip-back-shade.js';
import { laySnugTexture, tucksOf } from '../../../../src/render/tiles/strip-snug.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';
import { drawnBy, stripLook } from '../../../support/strip-kit.js';

const hollow = { from: 80, to: 96, bottom: 150, floor: 240 };
const spec = {
  fromColumn: 4,
  toColumn: 8,
  height: 248,
  materials: [],
  hollows: [hollow],
  masses: [],
};

function logOf(shade, shading) {
  const { context, log } = createRecordingContext(null);
  const look = stripLook();
  shade(context, [null, { ...look, shading: { ...look.shading, ...shading } }], spec);

  return log;
}

describe('a snug kit’s back wall', () => {
  it('has a strip behind the ground past each end of a hollow, not where the next one opens', () => {
    const next = { ...hollow, from: 96, to: 112 };

    expect(tucksOf([hollow]).map(({ x }) => x)).toEqual([72, 96]);
    expect(tucksOf([hollow, next]).map(({ x }) => x)).toEqual([72, 112]);
  });

  it('is shaded there as in the hollow, which no other kit’s is', () => {
    const strips = ['fillRect(72,150,8,90)', 'fillRect(96,150,8,90)'];

    expect(logOf(shadeWalls, { snug: true })).toEqual(expect.arrayContaining(strips));
    expect(logOf(shadeWalls, {}).filter((call) => strips.includes(call))).toEqual([]);
  });

  it('lies in the shade cast from over it there too', () => {
    const cast = (shading) =>
      logOf(castShade, shading).filter((call) => call.startsWith('fillRect(72,150,8,'));

    expect(cast({ snug: true })).toHaveLength(1);
    expect(cast({})).toHaveLength(0);
  });

  it('is painted as far as it goes, its picture’s foot on the floor', () => {
    const image = { recordingId: () => 'wall', width: 64, height: 208 };
    const back = { from: 80, to: 160, top: 184, bottom: 224 };
    const { draws, log } = drawnBy((context) => laySnugTexture(context, image, back));

    expect(log).toContain('globalCompositeOperation=source-atop');
    expect(draws).toEqual([
      ['wall', 56, 168, 8, 40, 72, 184],
      ['wall', 0, 168, 64, 40, 80, 184],
      ['wall', 0, 168, 24, 40, 144, 184],
    ]);
  });
});
