import { describe, expect, it } from 'vitest';
import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../../src/config.js';
import { WING_SHADOW } from '../../../../src/data/wing-shadow.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawWingShadow } from '../../../../src/render/scene/wing-shadow.js';
import { readPngAlpha } from '../../../support/png-alpha.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const FX = new URL('../../../../assets/backdrops/preah-khan/fx/', import.meta.url);
const WIDTH = 167;
const picture = (src) => ({ ready: true, image: { width: WIDTH, height: 89, src } });
const fx = Object.fromEntries(WING_SHADOW.prints.map(({ name }) => [name, picture(name)]));
const backdrop = { zoneScenes: { fx } };

function recordAt(age, view = backdrop) {
  const { context, log } = createRecordingContext(null);
  const game = { tickCount: 500 + age, wingShadow: { from: 500 } };
  drawWingShadow(createPainter(context), { game, backdrop: view, cameraX: 1000 });

  return log;
}

const leftsAt = (age) =>
  recordAt(age)
    .filter((call) => call.startsWith('drawImage('))
    .map((call) => Number(call.slice(0, -1).split(',').at(-4)));

describe('the wide shadow over a zone', () => {
  // Bug: it was nearly as wide as the screen, and nobody could tell that it was a bird.
  it('is a print that one sees whole, wings, crown and claws, with the zone on both sides of it', () => {
    for (const { name, top } of WING_SHADOW.prints) {
      const { width, height } = readPngAlpha(new URL(`${name}.png`, FX));

      expect(width).toBe(WIDTH);
      expect(width).toBeLessThan(VIEW_WIDTH / 2);
      expect(top + height).toBeLessThan(VIEW_HEIGHT);
    }
  });

  it('comes in whole from the right edge and is gone past the left one', () => {
    expect(leftsAt(0)).toEqual([1384]);
    expect(leftsAt(WING_SHADOW.ticks)).toEqual([1000 - WIDTH]);
    expect(leftsAt(WING_SHADOW.ticks / 2)[0]).toBe(Math.round(1192 - WIDTH / 2));
  });

  it('is laid on as shade, not light, and not at all before, after or without its picture', () => {
    expect(recordAt(10)).toContain('globalCompositeOperation=source-over');
    expect(recordAt(-1)).toEqual([]);
    expect(recordAt(WING_SHADOW.ticks + 1)).toEqual([]);
    expect(recordAt(10, null)).toEqual([]);
  });
});
