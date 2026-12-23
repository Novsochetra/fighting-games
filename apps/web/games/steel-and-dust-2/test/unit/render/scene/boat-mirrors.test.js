import { describe, expect, it } from 'vitest';
import { BOAT_DECK_Y, BOAT_KINDS, RAIDER_LANE } from '../../../../src/data/boats.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawBoatMirrors } from '../../../../src/render/scene/boat-mirrors.js';
import { loadBoatSprites } from '../../../../src/render/scene/boats.js';
import { waterlineOf } from '../../../../src/render/scene/boats-under-way.js';
import { FakeImage } from '../../../support/fake-image.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const sheets = loadBoatSprites({ createImage: () => new FakeImage(), baseUrl: '' });
const dugout = {
  kind: 'bmDugout',
  x: 200,
  y: BOAT_DECK_Y - RAIDER_LANE,
  width: BOAT_KINDS.bmDugout.width,
  side: -1,
  state: 'arriving',
  raiders: [],
};

function record(boat, tick = 0) {
  const { context, log } = createRecordingContext(null);
  drawBoatMirrors(createPainter(context), {
    boats: [{ ...dugout, ...boat }],
    sheets,
    cameraX: 100,
    tick,
  });

  return log;
}

const pictures = (log) => log.flatMap((call) => call.match(/img\((.*?)\)/)?.[1] ?? []);
const leftOf = (log, file) => {
  const at = log.findIndex((call) => call.includes(`img(${file})`));
  const moved = log.slice(0, at).filter((call) => call.startsWith('translate('));

  return Number(moved[moved.length - 1].slice('translate('.length).split(',')[0]);
};

describe('what a boat shows on the near water', () => {
  it('is its hull, the curl at its bow and the wake behind it, on its own waterline', () => {
    const log = record({});

    expect(pictures(log)).toEqual([
      'bm-dugout-mirror.png',
      'bm-dugout-bow.png',
      'bm-dugout-wake.png',
    ]);
    expect(log.some((call) => call.endsWith(`,${waterlineOf(dugout) - 1})`))).toBe(true);
    expect(leftOf(log, 'bm-dugout-bow.png')).toBeGreaterThan(dugout.x + dugout.width / 2);
    expect(leftOf(log, 'bm-dugout-wake.png')).toBeLessThan(dugout.x);
  });

  it('turns round with a boat that comes in from the right', () => {
    const log = record({ side: 1 });

    expect(log.filter((call) => call === 'scale(-1,1)')).toHaveLength(3);
  });

  it('is its hull alone once it lies still, and nothing once it goes down', () => {
    expect(pictures(record({ state: 'docked' }))).toEqual(['bm-dugout-mirror.png']);
    expect(record({ state: 'sinking' })).toEqual([]);
    expect(record({ state: 'foundering' })).toEqual([]);
  });

  it('is nothing for a boat that has no pictures of it', () => {
    expect(record({ kind: 'speedboat' })).toEqual([]);
  });

  it('moves with the ripples', () => {
    expect(record({ state: 'docked' }, 13)).not.toEqual(record({ state: 'docked' }, 0));
  });
});
