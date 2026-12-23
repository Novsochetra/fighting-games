import { describe, expect, it } from 'vitest';
import { drawWindupWarning } from '../../../src/render/fighters/enemy-markers.js';
import { isTelegraphing } from '../../../src/render/fighters/windup.js';
import { createPainter } from '../../../src/render/painter.js';
import { createRecordingContext } from '../../support/recording-canvas.js';

const winding = (move, moveTime) => ({
  side: 'enemy',
  state: 'attack',
  x: 300,
  y: 184,
  scale: 1,
  facing: -1,
  def: {},
  joints: { head: { x: 300, y: 150 } },
  moveTime,
  move: { startup: 24, ...move },
});

const warned = (move) => {
  const { context, log } = createRecordingContext(null);
  drawWindupWarning(createPainter(context), winding(move, 0), 0);

  return log.length > 0;
};

describe('a move that strikes nobody (`calm`)', () => {
  it('neither blinks red nor flashes a warning, as a blow does', () => {
    expect([isTelegraphing(winding({}, 18), 2), warned({})]).toEqual([true, true]);
    expect([isTelegraphing(winding({ calm: true }, 18), 2), warned({ calm: true })]).toEqual([
      false,
      false,
    ]);
  });
});
