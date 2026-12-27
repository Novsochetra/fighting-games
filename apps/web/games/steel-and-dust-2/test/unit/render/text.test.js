import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../src/render/painter.js';
import { drawText, textWidth } from '../../../src/render/text/draw-text.js';
import { createRecordingContext, RecordingCanvas } from '../../support/recording-canvas.js';

function draw(value, options) {
  const { context, log } = createRecordingContext(null);
  drawText(createPainter(context), value, { x: 50, y: 10, color: 'gold', ...options });

  return log;
}

describe('bitmap text', () => {
  it('is 4 pixels a letter minus the last gap', () => {
    expect(textWidth('ABC', 1)).toBe(11);
    expect(textWidth('ABC', 2)).toBe(22);
  });

  it('draws a dark shadow first unless told not to', () => {
    expect(draw('A').filter((call) => call.startsWith('fillStyle'))).toEqual([
      'fillStyle=#140f1a',
      'fillStyle=gold',
    ]);
    expect(draw('A', { shadow: null }).filter((call) => call.startsWith('fillStyle'))).toEqual([
      'fillStyle=gold',
    ]);
  });

  it('sets `edged` letters on a dark edge, a pixel past them on every side', () => {
    const boxes = (log) =>
      log
        .filter((call) => call.startsWith('fillRect('))
        .map((call) => call.slice(9, -1).split(',').map(Number));
    const [edge, letters] = draw('I', { edged: true, shadow: null, scale: 3 })
      .join(' ')
      .split('fillStyle=gold');
    const dark = boxes(edge.split(' '));
    const lit = boxes(letters.split(' '));
    expect(dark).toEqual(lit.map(([x, y, width, height]) => [x - 1, y - 1, width + 2, height + 2]));
  });

  it('centers and right-aligns on x', () => {
    const left = (log) =>
      Math.min(
        ...log
          .filter((call) => call.startsWith('fillRect'))
          .map((call) => Number(call.slice(9).split(',')[0])),
      );
    expect(left(draw('AB', { shadow: null }))).toBe(50);
    expect(left(draw('AB', { shadow: null, align: 'right' }))).toBe(43);
    expect(left(draw('AB', { shadow: null, align: 'center' }))).toBe(47);
  });

  it('lays a string down as two stamps, its shadow and its letters, cut once', () => {
    const { context, log } = createRecordingContext(null);
    const made = [];
    const createCanvas = () => {
      made.push(new RecordingCanvas());

      return made.at(-1);
    };
    const painter = createPainter(context, createCanvas);
    drawText(painter, 'AB', { x: 50, y: 10, color: 'gold', scale: 2 });
    drawText(painter, 'AB', { x: 50, y: 10, color: 'gold', scale: 2 });
    expect(made).toHaveLength(2);
    expect(log.some((call) => call.startsWith('fillRect('))).toBe(false);
    const laid = log.filter((call) => call.startsWith('drawImage('));
    expect(laid.map((call) => call.split(',').slice(-4).join(','))).toEqual([
      '52,12,14,10)',
      '50,10,14,10)',
      '52,12,14,10)',
      '50,10,14,10)',
    ]);
  });
});

describe('words that lie on any sky', () => {
  it('stand in one stamp on a deep edge, a pixel round every stroke and two under it', () => {
    const { context, log } = createRecordingContext(null);
    drawText(createPainter(context), '-', {
      x: 50,
      y: 10,
      color: 'gold',
      scale: 2,
      edged: 'deep',
    });
    const boxes = log
      .filter((call) => call.startsWith('fillRect'))
      .map((call) => call.slice(9, -1).split(',').map(Number));

    expect(boxes).toEqual([
      [49, 13, 4, 5],
      [51, 13, 4, 5],
      [53, 13, 4, 5],
      [50, 14, 2, 2],
      [52, 14, 2, 2],
      [54, 14, 2, 2],
    ]);
  });
});
