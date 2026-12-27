import { describe, expect, it } from 'vitest';
import { breakBackEnds, drawnMasses } from '../../../../src/render/tiles/tile-masses.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const back = { from: 100, to: 228, top: 120, bottom: 152 };

function bites(own) {
  const { context, log } = createRecordingContext(null);
  breakBackEnds(context, own);

  return { log, rects: log.filter((call) => call.startsWith('fillRect(')) };
}

describe('the blocks of a stretch', () => {
  it('are drawn but for the bare ones, which wear a picture of the zone', () => {
    const [cornice, vault] = [{ from: 0 }, { from: 64, bare: true }];

    expect(drawnMasses([cornice, vault])).toEqual([cornice]);
  });
});

describe("a back wall's ends", () => {
  it('stand as they are unless the wall is broken off', () => {
    expect(bites(back).log).toEqual([]);
  });

  it('break off course by course at both ends, cut out of the wall', () => {
    const { log, rects } = bites({ ...back, broken: true });
    const widths = rects.map((call) => Number(call.split(',')[2]));

    expect(log).toContain('globalCompositeOperation=destination-out');
    expect(rects).toHaveLength(8);
    expect(widths.every((width) => width >= 2 && width <= 12)).toBe(true);
    expect(new Set(widths).size).toBeGreaterThan(1);
  });
});
