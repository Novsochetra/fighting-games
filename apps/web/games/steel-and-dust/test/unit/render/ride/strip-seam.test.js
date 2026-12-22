import { describe, expect, it } from 'vitest';
import { drawStripSeam } from '../../../../src/render/ride/strip-seam.js';
import { RecordingCanvas } from '../../../support/recording-canvas.js';
import { drawnBy } from '../../../support/strip-kit.js';

const picture = (name, width, height) => ({
  ready: true,
  image: { recordingId: () => name, width, height },
});

function stripZone() {
  const sheets = [];
  const kit = {
    atlas: { recordingId: () => 'kit' },
    fill: picture('fill', 128, 96),
    fringe: picture('fringe', 256, 32),
    shading: { strip: true, depthMax: 0.3, shade: 'clay' },
  };
  const createCanvas = (width, height) => {
    sheets.push(Object.assign(new RecordingCanvas(), { width, height }));

    return sheets.at(-1);
  };

  return { sheets, strip: { kit, createCanvas, shade: { kits: { clay: 'brown' } } } };
}

const seam = (strip, place) =>
  drawnBy((context) => drawStripSeam({ context }, strip, { cameraX: 100, gap: null, ...place }));

// the draws on a sheet, as [picture, x, y, width, height]
const laidOn = (sheet) =>
  sheet.recording.log
    .map((call) => call.match(/^drawImage\((\w+),(.*)\)$/))
    .filter(Boolean)
    .map(([, name, args]) => [name, ...args.split(',').map(Number).slice(4)]);

describe('a strip kit’s ground past the cut of its zone on a ride', () => {
  it('goes on from the cut to a foot with its fringe, on the world’s own columns', () => {
    const { strip, sheets } = stripZone();
    const { log } = seam(strip, { edge: 150, below: true });
    const laid = laidOn(sheets[0]);

    expect(log).toHaveLength(1);
    expect(log[0]).toMatch(/,0,232,400,112,-4,150,400,112\)$/);
    expect(Math.max(...laid.filter(([name]) => name === 'fill').map(([, , y]) => y))).toBe(256);
    expect(laid.some(([name, , y]) => name === 'fringe' && y === 264 - 5)).toBe(true);
  });

  it('stays open where the heroes fell through', () => {
    const { strip, sheets } = stripZone();
    seam(strip, { edge: 150, below: true, gap: { from: 124, to: 204 } });
    const columns = laidOn(sheets[0]).map(([, x]) => x);

    expect(columns.filter((x) => x >= 224 && x < 304)).toEqual([]);
    expect(columns.some((x) => x >= 208 && x < 224)).toBe(true);
    expect(columns.some((x) => x >= 304)).toBe(true);
  });

  it('is laid once for a ride, and again for another hole', () => {
    const { strip, sheets } = stripZone();
    seam(strip, { edge: 150, below: true });
    seam(strip, { edge: 140, below: true });
    expect(sheets).toHaveLength(1);

    seam(strip, { edge: 140, below: true, gap: { from: 0, to: 80 } });
    expect(sheets).toHaveLength(2);
  });

  it('ends in one ragged course over a zone, and is not drawn off the screen', () => {
    const { strip, sheets } = stripZone();
    seam(strip, { edge: 50, below: false });
    const tops = new Set(laidOn(sheets[0]).map(([, , y]) => y));

    expect(tops).toEqual(new Set([-16, -8]));
    expect(seam(strip, { edge: 400, below: true }).log).toEqual([]);
    expect(seam(strip, { edge: -200, below: true }).log).toEqual([]);
  });
});
