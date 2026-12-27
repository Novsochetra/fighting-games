import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../../src/config.js';
import { drawWindCurl } from '../../../../src/render/scene/ambient/wind-curl.js';
import { pictureRecorder } from '../../../support/picture-recorder.js';

const colors = { windCurl: ['shadow', 'body', 'lit', 'head', 'tail', 'leaf'] };
const effect = { period: 300, warn: 60, gust: 100, road: [[-400, GROUND_Y]] };

function drawAt(tick) {
  const { painter, rects } = pictureRecorder();
  drawWindCurl(painter, { effect, tick, cameraX: 0, colors });

  return rects;
}

describe('the drawn picture of a gust', () => {
  it('is calm between two, warns, then blows, by its own beat', () => {
    expect(drawAt(100)).toEqual([]);

    const warning = drawAt(170);
    const blowing = drawAt(220);
    expect(warning.length).toBeGreaterThan(blowing.length);
    expect(blowing.every(({ height }) => height === 2)).toBe(true);
  });
});
