import { describe, expect, it } from 'vitest';
import { LIGHT } from '../../../../../src/data/gallop-light.js';
import { GATE_TREE } from '../../../../../src/data/gallop-scenery.js';
import { createPainter } from '../../../../../src/render/painter.js';
import { drawLight, lightsOf } from '../../../../../src/render/scene/gallop/light.js';
import { FakeImage } from '../../../../support/fake-image.js';
import { GALLOP, gallopParts, NEAK_PEAN } from '../../../../support/gallop-game.js';
import { createRecordingContext } from '../../../../support/recording-canvas.js';

const marks = [
  { way: 0, field: 'forest' },
  { way: 900, field: 'bar' },
  { way: 1500, field: 'lotus' },
];
const at = (way) => lightsOf({ way, marks });

describe('the light over the lake', () => {
  it('is silver in the grove and gold over the lotus, with the plain day between them', () => {
    expect(at(600).npLightSilver).toBe(1);
    expect(at(600).npLightGold ?? 0).toBe(0);
    expect(at(1300)).toEqual({ npLightSilver: 0, npLightGold: 0 });
    expect(at(1500 + LIGHT.ease).npLightGold).toBe(1);
  });

  it('comes and goes without a step', () => {
    let last = at(0);
    for (let way = 2; way < 2400; way += 2) {
      const now = at(way);
      for (const name of ['npLightSilver', 'npLightGold']) {
        expect(Math.abs((now[name] ?? 0) - (last[name] ?? 0))).toBeLessThan(0.03);
      }

      last = now;
    }
  });

  it('ends where the scene does, behind the great tree of the far bank', () => {
    const { gallop } = gallopParts({ run: { way: 600, marks } });
    const cut = NEAK_PEAN.zones[GALLOP].left + GATE_TREE;
    const { context, log } = createRecordingContext(null);
    const image = Object.assign(new FakeImage(), { width: 384, height: 152 });
    const sheets = { ready: { npLightSilver: true }, images: { npLightSilver: image } };
    drawLight(createPainter(context), { gallop, sheets, cameraX: cut - 100 });
    const pieces = log
      .filter((call) => call.startsWith('drawImage'))
      .map((call) => call.split(','));
    const widths = pieces.map((piece) => Number(piece.at(-2)));

    expect(gallop.lake.to + LIGHT.past).toBe(cut);
    expect(widths.reduce((sum, width) => sum + width, 0)).toBe(100);
  });
});
