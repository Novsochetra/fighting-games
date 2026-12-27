import { describe, expect, it } from 'vitest';
import { WING_SHADOW } from '../../../../src/data/wing-shadow.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawPerchedFlock } from '../../../../src/render/scene/ambient/perched-flock.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const effect = {
  ...{ parallax: 0.5, shiftX: 100, rests: 1, wings: 2 },
  ...{ flight: { speed: 2, rise: 1 }, frames: ['sit', 'leap', 'up', 'down'] },
  birds: [
    { x: 10, y: 60 },
    { x: 60, y: 60 },
  ],
};
const REST_TICKS = 46;
const picture = (src) => ({
  ready: true,
  image: { width: 20, height: 24, recordingId: () => src },
});
const sprites = Object.fromEntries(effect.frames.map((name) => [name, picture(name)]));
const SHADOW_FROM = 1000;
const LEFT_AT = SHADOW_FROM - WING_SHADOW.wait;

function drawnAt(tickCount, { wingShadow = { from: SHADOW_FROM }, cameraX = 0, flock } = {}) {
  const { context, log } = createRecordingContext(null);
  const game = { tickCount, wingShadow };
  const air = { effect: flock ?? effect, tick: tickCount, cameraX, game, sprites };
  drawPerchedFlock(createPainter(context), air);

  return log.filter((call) => call.startsWith('drawImage('));
}

const nameOf = (call) => call.slice('drawImage('.length, call.indexOf(','));
const placeOf = (call) => call.slice(0, -1).split(',').slice(-4).map(Number);

describe('birds on a beam of the scenery', () => {
  it('sit with their feet on it, and go by at the pace of its layer', () => {
    expect(drawnAt(0, { wingShadow: null }).map(placeOf)).toEqual([
      [110, 36, 20, 24],
      [160, 36, 20, 24],
    ]);
    expect(placeOf(drawnAt(0, { wingShadow: null, cameraX: 40 })[0])[0]).toBe(90);
  });

  it('let one that has frames of its own sit in them, while the others keep to the flock’s', () => {
    const [one, other] = effect.birds;
    const flock = { ...effect, frames: ['sit', 'up', 'leap', 'up', 'down'], rests: 2 };
    const still = { ...other, frames: ['sit', 'sit', 'leap', 'up', 'down'] };
    const seen = [0, 1, 2, 3].map((rest) =>
      drawnAt(rest * REST_TICKS, { wingShadow: null, flock: { ...flock, birds: [one, still] } }),
    );
    const posesOf = (index) => new Set(seen.map((birds) => nameOf(birds[index])));

    expect(posesOf(0)).toEqual(new Set(['sit', 'up']));
    expect(posesOf(1)).toEqual(new Set(['sit']));
  });

  it('go up to the left before the shadow comes, one after another, and are gone', () => {
    const [first, second] = drawnAt(SHADOW_FROM + 10).map(placeOf);
    expect(first[0]).toBeLessThan(110);
    expect(first[1]).toBeLessThan(36);
    expect(160 - second[0]).toBeLessThan(110 - first[0]);
    expect(drawnAt(LEFT_AT - 1)).toHaveLength(2);
    expect(drawnAt(SHADOW_FROM + 200)).toHaveLength(0);
  });
});
