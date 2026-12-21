import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../../src/render/painter.js';
import { drawHoleShaft, drawLiftOpening, drawSeam } from '../../../../src/render/ride/seams.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const colors = { shaft: '#111', wash: '#345' };
const deck = { x: 100, width: 88 };
const picture = (id, width, height) => ({
  ready: true,
  image: { width, height, recordingId: () => id },
});

function drawn(art) {
  const { context, log } = createRecordingContext(null);
  drawLiftOpening(createPainter(context), { kit: null, deck, top: 120, bottom: 216, colors, art });

  return log;
}

describe('the opening a lift comes up by', () => {
  it('is a dark shaft unless the ride art has its own pictures', () => {
    expect(drawn(null).some((call) => call.startsWith('fillRect(92,120'))).toBe(true);
  });

  it('lays its shaft under the deck and its curb along the tile line over it', () => {
    const art = { shaft: picture('shaft', 104, 64), curb: picture('curb', 112, 8) };
    const log = drawn(art);

    expect(log).toContain('drawImage(shaft,92,120)');
    expect(log).toContain('drawImage(curb,88,116)');
    expect(log.some((call) => call.startsWith('fillRect('))).toBe(false);
  });
});

describe("a fall's own pit sides", () => {
  it('tile down from the cut edge over the courses, centred on the hole', () => {
    const { context, log } = createRecordingContext(null);
    const gap = { from: 100, to: 180 };
    drawHoleShaft(createPainter(context), { picture: picture('pit', 96, 16), gap, edge: 40 });

    expect(log.filter((call) => call.startsWith('drawImage(pit,92,'))).toHaveLength(5);
    expect(log).toContain('drawImage(pit,92,40)');
  });
});

// where on the kit each cell is cut from, whatever row of the screen it lands on
const cellsOf = (log) =>
  log.filter((call) => call.startsWith('drawImage(')).map((call) => call.split(',').slice(1, 5));

describe('the masonry a kit of cells carries past a zone', () => {
  const seamAt = (edge, below) => {
    const { context, log } = createRecordingContext(null);
    const kit = picture('kit', 128, 128).image;
    drawSeam(createPainter(context), { kit, cameraX: 40, edge, below, gap: null, shade: '#345' });

    return cellsOf(log);
  };

  it.each([true, false])('keeps every stone as the ride scrolls it (below: %s)', (below) => {
    expect(seamAt(60, below).length).toBeGreaterThan(20);
    expect(seamAt(61, below)).toEqual(seamAt(60, below));
    expect(seamAt(93, below)).toEqual(seamAt(60, below));
  });
});
