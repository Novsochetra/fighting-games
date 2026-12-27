import { describe, expect, it } from 'vitest';
import { RAFT_COLORS } from '../../../../src/art/lake-colors.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawBoats, loadBoatSprites } from '../../../../src/render/scene/boats.js';
import { withEverySheet } from '../../../support/every-sheet.js';
import { FakeImage } from '../../../support/fake-image.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const sheets = withEverySheet(loadBoatSprites({ createImage: () => new FakeImage(), baseUrl: '' }));

function recordRaft({ x = 200, tick = 0 } = {}) {
  const { context, log } = createRecordingContext(null);
  const boat = { kind: 'ropeRaft', x, y: 184, width: 96 };
  drawBoats(createPainter(context), { boats: [boat], cameraX: 0, sheets, tick });

  return log;
}

const lapsOf = (log) =>
  log
    .filter((line) => line.startsWith('fillRect('))
    .map((line) => line.slice('fillRect('.length, -1).split(',').map(Number));
const rowOf = (laps) => laps.filter(([, y]) => y === Math.min(...laps.map((lap) => lap[1])));

describe('the water at the hull of a raft hauled by hand', () => {
  // even dashes along its whole length read as a seam sewn into the hull
  it('laps it here and there, no two gaps in step', () => {
    const laps = rowOf(lapsOf(recordRaft()));
    const gaps = laps.slice(1).map(([x], i) => x - laps[i][0] - laps[i][2]);

    expect(laps.length).toBeGreaterThan(2);
    expect(new Set(laps.map(([, , width]) => width)).size).toBeGreaterThan(1);
    expect(new Set(gaps).size).toBeGreaterThan(1);
    expect(laps.reduce((sum, [, , width]) => sum + width, 0)).toBeLessThan(48);
  });

  it("is solid, in the evening's own copper", () => {
    const fills = recordRaft().filter((line) => line.startsWith('fillStyle='));
    const lights = Object.values(RAFT_COLORS);

    expect(fills.length).toBeGreaterThan(0);
    expect(fills.every((line) => lights.some((light) => line.includes(light)))).toBe(true);
  });

  it('lies on the water, so the hull slides by it, and is another a while on', () => {
    const inBoth = ([x]) => x > 230 && x < 280;
    const [here, onward] = [200, 206].map((x) => rowOf(lapsOf(recordRaft({ x }))).filter(inBoth));

    expect(here.length).toBeGreaterThan(0);
    expect(onward).toEqual(here);
    expect(lapsOf(recordRaft({ tick: 400 }))).not.toEqual(lapsOf(recordRaft()));
  });
});
