import { describe, expect, it } from 'vitest';
import { castShade, shadeWalls } from '../../../../src/render/tiles/strip-back-shade.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';
import { stripLook } from '../../../support/strip-kit.js';

const looks = [null, stripLook(), stripLook('other')];
const spec = (extra = {}) => ({
  fromColumn: 4,
  toColumn: 8,
  height: 248,
  materials: [{ from: 112, to: 500 }],
  hollows: [{ from: 80, to: 96, bottom: 150, floor: 240 }],
  masses: [],
  ...extra,
});

function logOf(shade, given) {
  const { context, log } = createRecordingContext(null);
  shade(context, looks, given);

  return log;
}

function tonesOf(log, isBox) {
  let color = null;

  return log.flatMap((call) => {
    color = call.startsWith('fillStyle=') ? call.slice(10) : color;

    return call.startsWith('fillRect(') && isBox(call) ? [color] : [];
  });
}

describe('the shade of a strip kit’s back walls', () => {
  it('is each column’s own kit’s tone, on the walls alone, and its shade besides in a hollow', () => {
    const log = logOf(shadeWalls, spec());

    expect(log).toContain('globalCompositeOperation=source-atop');
    expect(tonesOf(log, (call) => call.endsWith(',0,16,248)'))).toEqual([
      'kit-tone',
      'kit-tone',
      'kit-tone',
      'other-tone',
    ]);
    expect(tonesOf(log, (call) => call.includes(',150,16,90)'))).toEqual(['kit-shade']);
    expect(log.filter((call) => call.includes(',150,16,90)'))).toEqual(['fillRect(80,150,16,90)']);
  });

  it('is cast from each underside, easing out below it', () => {
    const roof = { from: 64, to: 128, top: 0, bottom: 60 };
    const log = logOf(castShade, spec({ masses: [roof] }));
    const alphas = log
      .filter((call) => call.startsWith('globalAlpha='))
      .map((call) => call.slice(12));

    expect(log.filter((call) => call.startsWith('fillRect(80,'))).toHaveLength(28);
    expect(log.filter((call) => call.startsWith('fillRect(96,'))).toHaveLength(14);
    expect(Number(alphas[0])).toBeGreaterThan(Number(alphas[13]));
  });
});
