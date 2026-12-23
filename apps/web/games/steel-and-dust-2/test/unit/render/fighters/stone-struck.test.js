import { describe, expect, it } from 'vitest';
import { drawStoneStruck, struckLight } from '../../../../src/render/fighters/stone-struck.js';
import { createPainter } from '../../../../src/render/painter.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const STRIKES = 32;
// she hangs 50 over the floor at 200
const lashing = (moveTime, stone = { edge: 246, top: 184, foot: 200 }) => ({
  ...{ x: 200, y: 150, moveTime, move: { beats: 'lash', lashes: [STRIKES, 78] }, ai: { stone } },
});

function edgesOf(fighter) {
  const { context, log } = createRecordingContext(null);
  drawStoneStruck(createPainter(context), { fighter, turned: 0 });

  // the soft light round them is laid on first
  const edges = log.slice(log.lastIndexOf('globalCompositeOperation=lighter'));

  return edges.filter((line) => line.startsWith('fillRect'));
}

const lengthOf = (spans) =>
  spans.reduce((sum, [, , width, height]) => sum + (width === 1 ? height : 0), 0);

describe('the light her hair strikes out of a stone', () => {
  it('lasts six ticks from each blow of it, and only fades', () => {
    const left = Array.from({ length: 9 }, (_, i) => struckLight(lashing(STRIKES - 1 + i)));
    expect(left[0]).toBe(0);
    expect(left[1]).toBe(1);
    expect(left.slice(1, 7).every((share, i, all) => share > 0 && share <= (all[i - 1] ?? 1))).toBe(
      true,
    );
    expect(left.slice(7)).toEqual([0, 0]);
    expect(struckLight(lashing(78))).toBe(1);
  });

  it('lies along the edge as far as her hair does, and along the top of one that is low', () => {
    const spans = (stone) =>
      edgesOf(lashing(STRIKES, stone)).map((line) => line.slice(9, -1).split(',').map(Number));
    const low = spans();
    expect(low.filter(([, , width]) => width === 1).every(([x]) => x === 246)).toBe(true);
    expect(lengthOf(low)).toBe(14);
    expect(low.filter(([, , width]) => width > 1)).toEqual([[246, 184, 12, 1]]);

    const tall = spans({ edge: 246, top: 136, foot: 200 });
    expect(lengthOf(tall)).toBe(40);
    expect(tall.every(([, , width]) => width === 1)).toBe(true);
  });

  it('is not there while nothing stops her', () => {
    expect(edgesOf(lashing(STRIKES, null))).toEqual([]);
  });
});
