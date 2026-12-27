import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../../src/render/painter.js';
import { loadLakeSprites } from '../../../../src/render/scene/lake-sprites.js';
import { drawStillWakes, drawWakes } from '../../../../src/render/scene/lake-water.js';
import { FakeImage } from '../../../support/fake-image.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const sheets = loadLakeSprites({ createImage: () => new FakeImage(), baseUrl: '' });
const water = [{ from: 40, to: 600, level: 196, lake: true }];

function wakeOf(over) {
  const boat = { kind: 'ropeRaft', y: 184, width: 96, mooring: 504, sailing: true, ...over };
  const { context, log } = createRecordingContext(null);
  const game = { boats: [boat], terrain: { water }, tickCount: 0 };
  drawStillWakes(createPainter(context), { game, cameraX: 0 });
  drawWakes(createPainter(context), { game, sheets, cameraX: 0 });

  return log;
}

const dashes = (log) =>
  log
    .filter((line) => line.startsWith('fillRect('))
    .map((line) => line.slice('fillRect('.length, -1).split(',').map(Number));

describe('what a raft hauled by hand leaves on the water', () => {
  it('is a few lines behind it that thin out, and no froth', () => {
    const log = wakeOf({ x: 200 });
    const drawn = dashes(log);

    expect(log.some((line) => line.startsWith('drawImage('))).toBe(false);
    expect(drawn.length).toBeGreaterThan(6);
    expect(drawn.every(([x, , width, height]) => x + width <= 200 && height === 1)).toBe(true);
    expect(new Set(drawn.map(([, y]) => y)).size).toBeGreaterThan(3);
  });

  // see-through dashes lay over the steps, the stems and a lamp that stand in the water
  it('is solid, and lies on the open water before anything that stands in it is drawn', () => {
    expect(wakeOf({ x: 200 }).some((line) => line.startsWith('globalAlpha='))).toBe(false);

    const { context, log } = createRecordingContext(null);
    const boat = { kind: 'ropeRaft', x: 200, y: 184, width: 96, mooring: 504, sailing: true };
    const game = { boats: [boat], terrain: { water }, tickCount: 0 };
    drawWakes(createPainter(context), { game, sheets, cameraX: 0 });
    expect(dashes(log)).toEqual([]);
  });

  it('never lies on the bank it leaves, and is gone once it has landed', () => {
    expect(dashes(wakeOf({ x: 60 })).every(([x]) => x >= 40)).toBe(true);
    expect(dashes(wakeOf({ x: 504 }))).toEqual([]);
    expect(wakeOf({ x: 200, kind: 'ferry' }).some((line) => line.startsWith('drawImage('))).toBe(
      true,
    );
  });
});
