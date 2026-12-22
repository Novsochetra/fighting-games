import { describe, expect, it } from 'vitest';
import { LAKE_SPRITES } from '../../../../src/data/lake-sprites.js';
import { drawBridgePlace } from '../../../../src/render/scene/bridge-places.js';
import { loadLakeSprites } from '../../../../src/render/scene/lake-sprites.js';
import { FakeImage } from '../../../support/fake-image.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const sheets = loadLakeSprites({ createImage: () => new FakeImage(), baseUrl: '' });
const { frameWidth } = LAKE_SPRITES.pdBridge;
const terrain = { water: [{ from: 0, to: 900, level: 196, pool: true }] };

function record(plank, tick = 0) {
  const { context, log } = createRecordingContext(null);
  const place = { x: 200, y: 136, time: 0, ...plank };
  drawBridgePlace(context, sheets, { plank: place, name: 'pdBridge', tick, terrain });

  return log;
}

const framesOf = (log) =>
  log
    .filter((call) => call.startsWith('drawImage(img(pd-bridge.png)'))
    .map((call) => Number(call.split(',')[1]) / frameWidth);

describe('a place of the rope bridge', () => {
  it('has pictures of its own, as the bridge is drawn as one', () => {
    expect(framesOf(record({ place: 0, state: 'whole' }))).toEqual([0]);
    expect(framesOf(record({ place: 2, state: 'whole' }))).toEqual([16]);
    expect(framesOf(record({ place: 2, state: 'shaking' }))).toEqual([17]);
  });

  it('comes further apart as it falls, cut off where it goes into the water', () => {
    const falls = [0, 8, 30].map((time) => framesOf(record({ place: 1, state: 'falling', time })));

    expect(falls).toEqual([[10], [11], [12]]);
    expect(record({ place: 1, state: 'falling' })).toContain('clip()');
  });

  it('leaves a rope end hanging at both banks, swinging, and nothing between them', () => {
    const left = (place, tick) => framesOf(record({ place, state: 'gone' }, tick));

    expect([left(0, 0), left(0, 14)]).toEqual([[5], [6]]);
    expect(left(3, 0)).toEqual([29]);
    expect(left(1, 0)).toEqual([]);
  });
});
