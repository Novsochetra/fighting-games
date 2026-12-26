import { describe, expect, it } from 'vitest';
import { drawRuns, loopedRuns, passedBy } from '../../../../src/render/scene/layer-loops.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const VIEW = 384;
const layer = { parallax: 0.5, loop: [200, 900] };

function columnsShown(runs) {
  const shown = new Array(VIEW).fill(null);
  for (const { x, left, right } of runs) {
    for (let at = Math.max(0, left); at < Math.min(VIEW, right); at++) {
      expect(shown[at]).toBeNull();
      shown[at] = at - x;
    }
  }

  return shown;
}

describe('a layer that runs by at a gallop', () => {
  it('fills the screen once over, wherever in its loop it is', () => {
    for (let passed = 0; passed < 5000; passed += 137) {
      const shown = columnsShown(loopedRuns(layer, 0, passed));

      expect(shown).not.toContain(null);
      expect(Math.max(...shown)).toBeLessThan(900);
    }
  });

  it('never comes back to its first part once that has gone by', () => {
    const shown = columnsShown(loopedRuns(layer, 0, 2300));

    expect(Math.min(...shown)).toBeGreaterThanOrEqual(200);
  });

  it('goes by as fast as it drifts, and only when it has a loop', () => {
    const game = { gallop: { run: { rush: 600 } } };

    expect(passedBy(layer, game)).toBe(300);
    expect(passedBy({ parallax: 0.5 }, game)).toBe(0);
    expect(passedBy(layer, { gallop: null })).toBe(0);
  });

  it('is drawn as any other, unclipped, while nothing has gone by', () => {
    const { context, log } = createRecordingContext(null);
    const at = [];
    drawRuns(context, { layer, x: 12, passed: 0 }, (x) => at.push(x));

    expect(at).toEqual([12]);
    expect(log).toEqual([]);
  });
});
