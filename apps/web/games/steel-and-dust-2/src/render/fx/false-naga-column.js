import { COLUMN_TELL } from '../../sim/hazards/false-naga-columns.js';
import { drawTell } from './false-naga-tell.js';
import { drawFxFrame, fxFrameAt } from './fx-sheets.js';

export function drawColumnMark(painter, { x, y, time }, sheets) {
  if (time < 0 && time >= -COLUMN_TELL) {
    drawTell(painter, sheets, { x, y, time });
  }
}

export function drawFalseNagaColumn(painter, column, sheets) {
  if (column.time < 0) {
    return;
  }

  const { x, y, time, direction } = column;
  const frame = fxFrameAt('falseNagaColumn', time);
  drawFxFrame(painter, sheets, {
    name: 'falseNagaColumn',
    frame,
    x,
    y: y + 2,
    facing: direction,
  });
}

// one that stands up beside the snake is drawn behind it (render/fighters/false-naga-overload.js)
export function drawColumnBefore(painter, column, sheets) {
  if (!column.behind) {
    drawFalseNagaColumn(painter, column, sheets);
  }
}
