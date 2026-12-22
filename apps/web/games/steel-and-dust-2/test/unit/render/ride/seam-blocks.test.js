import { describe, expect, it } from 'vitest';
import { VIEW_HEIGHT } from '../../../../src/config.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawBlockSeam } from '../../../../src/render/ride/seam-blocks.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const image = (id, width, height) => ({ width, height, recordingId: () => id });
const shading = { color: '#223344', depthShade: 0.1, depthMax: 0.4 };
const wall = { block: image('block', 128, 64), cap: image('cap', 218, 8), shading };
const terrain = { points: [[0, 136]], steps: [], water: [], platforms: [], ground: [[0, 136]] };

function seam(options) {
  const { context, log } = createRecordingContext(null);
  drawBlockSeam(createPainter(context), wall, { cameraX: 0, offsetY: 0, terrain, ...options });

  return log;
}

// [picture, sx, sy, width, height, x, y] of each piece, past the seam's own shift
const pieces = (log) =>
  log
    .filter((call) => call.startsWith('drawImage('))
    .map((call) => call.slice('drawImage('.length, -1).split(','));

const wallCells = (log) =>
  pieces(log).filter(([name, , , width]) => name === 'block' && width === '8');

describe("a block kit's wall carried past its zone on a ride", () => {
  it('stays the same stones on every row of the screen the ride scrolls it to', () => {
    for (const below of [true, false]) {
      const [here, there] = [-100, -99].map((offsetY) => pieces(seam({ below, offsetY })));

      expect(here.length).toBeGreaterThan(100);
      expect(there).toEqual(here);
    }
  });

  it("goes on with the ground's own courses under the zone above", () => {
    const cells = wallCells(seam({ below: true }));

    expect(Math.min(...cells.map((cell) => Number(cell[6])))).toBe(VIEW_HEIGHT);
    for (const [, sx, sy, , , x, y] of cells) {
      expect([Number(sx), Number(sy)]).toEqual([Number(x) % 128, Number(y) % 64]);
    }
  });

  it('ends in a row of slabs on both sides of the shaft, with nothing hung under it', () => {
    const caps = (below) =>
      new Set(pieces(seam({ below })).flatMap(([name, , , , , , y]) => (name === 'cap' ? y : [])));

    expect(caps(true)).toEqual(new Set(['256']));
    expect(caps(false)).toEqual(new Set(['-24']));
  });

  it('leaves the hole the heroes fell through open', () => {
    const columns = wallCells(seam({ below: true, gap: { from: 80, to: 160 } })).map((cell) =>
      Number(cell[5]),
    );

    expect(columns.filter((x) => x + 8 > 80 && x < 160)).toEqual([]);
    expect(columns).toContain(72);
    expect(columns).toContain(160);
  });
});
