import { describe, expect, it } from 'vitest';
import { GROUND_Y, VIEW_HEIGHT } from '../../../../src/config.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawMoats } from '../../../../src/render/scene/moats.js';
import { scenePalette } from '../../../../src/render/scene/scene-palette.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const SPAN = { from: 200, to: 240, level: GROUND_Y + 20 };

function drawn(gully) {
  const { context, log } = createRecordingContext(null);
  drawMoats(createPainter(context), {
    water: [SPAN],
    cameraX: 100,
    tick: 0,
    glints: ['#ffffff'],
    gully,
    summons: [],
  });

  return log;
}

// the rectangles filled over the breach, each with the colour it was filled in
function fills(log) {
  let color = null;

  return log.flatMap((call) => {
    if (call.startsWith('fillStyle=')) {
      color = call.slice('fillStyle='.length);
    }

    const rect = call.match(/^fillRect\((.+)\)$/);

    return rect ? [{ color, box: rect[1].split(',').map(Number) }] : [];
  });
}

describe('a breach in the road', () => {
  it("fills a dry gully with its road's dark earth, from the road down off the screen", () => {
    const { gully } = scenePalette('phnomKulen');
    const laid = fills(drawn(gully));

    expect(laid.map(({ color }) => color)).toEqual([gully.rock, gully.deep]);

    const [top, deep] = laid.map(({ box }) => box);
    expect(top[0]).toBe(SPAN.from);
    expect(top[1]).toBe(GROUND_Y);
    expect(top[2]).toBe(SPAN.to - SPAN.from);
    expect(deep[1]).toBe(top[1] + top[3]);
    expect(deep[1] + deep[3]).toBeGreaterThanOrEqual(VIEW_HEIGHT);
  });

  it('leaves a moat to the water painted behind it, drawing no earth in it', () => {
    const { gully } = scenePalette('phnomKulen');
    const colors = fills(drawn(null)).map(({ color }) => color);

    expect(colors).not.toContain(gully.rock);
    expect(colors).not.toContain(gully.deep);
  });
});
