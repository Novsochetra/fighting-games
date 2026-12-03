import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../../src/render/painter.js';
import { drawWindupWarning } from '../../../../src/render/fighters/enemy-markers.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';
import { drawnRects } from '../ambient/ambient-recorder.js';

function warningMiddle(def) {
  const { context, log } = createRecordingContext(null);
  const fighter = {
    state: 'attack',
    move: { startup: 20 },
    moveTime: 0,
    x: 300,
    y: 184,
    scale: 1.25,
    facing: -1,
    def,
    joints: { head: { x: 300, y: 150 } },
  };
  drawWindupWarning(createPainter(context), fighter, 0);
  const xs = drawnRects(log).map((rect) => rect.x + rect.width / 2);

  return (Math.min(...xs) + Math.max(...xs)) / 2;
}

describe("a boss's wind-up warning", () => {
  it('flashes over the head his body names, far ahead of his feet', () => {
    expect(warningMiddle({ boss: true, head: { ahead: 46, up: 22 } })).toBeCloseTo(
      300 - 46 * 1.25,
      -1,
    );
  });

  it('flashes over the head of his pose otherwise', () => {
    expect(warningMiddle({ boss: true })).toBeCloseTo(300, -1);
  });
});
