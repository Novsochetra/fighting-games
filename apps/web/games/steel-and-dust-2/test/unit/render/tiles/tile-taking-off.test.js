import { describe, expect, it } from 'vitest';
import { drawLive } from '../../../../src/render/tiles/tile-live.js';
import {
  drawTakingOff,
  flightFrame,
  flightPath,
} from '../../../../src/render/tiles/tile-taking-off.js';
import { pictureRecorder } from '../../../support/picture-recorder.js';

const frame = (name) => ({ ready: true, image: { name, width: 40 } });
const heron = (bolts = true) => ({
  art: {
    image: frame('stand').image,
    frames: ['stand', 'crouch', 'up', 'down'].map(frame),
    period: 5,
    bolts,
  },
  left: 100,
  top: 120,
});
const hero = (x) => ({ side: 'player', x });
const lookAt = (tick, ...fighters) => ({ tick, fighters });

function drawnWith(piece, look) {
  const { painter, drawn } = pictureRecorder();
  // two numbers are a picture's own place, as tiles lay it
  const context = {
    ...painter.context,
    drawImage: (image, x, y) => drawn.push([image.name, x, y]),
  };
  drawTakingOff(context, { piece, look });

  return drawn[0];
}

describe('a bird about the road', () => {
  it('stands till a hero comes near, and lets raiders pass', () => {
    const bird = heron();

    expect(drawnWith(bird, lookAt(0, hero(400)))).toEqual(['stand', 100, 120]);
    expect(drawnWith(bird, lookAt(1, hero(400), { side: 'enemy', x: 120 }))[0]).toBe('stand');
  });

  it('leaps, then flies up and away from the hero, faster as it goes', () => {
    const bird = heron();
    const coming = hero(60);
    const path = Array.from({ length: 90 }, (_, tick) => drawnWith(bird, lookAt(tick, coming)));
    const steps = [20, 40, 60].map((tick) => path[tick + 8][1] - path[tick][1]);

    expect(path[0]).toEqual(['crouch', 100, 120]);
    expect(path[60][1]).toBeGreaterThan(160);
    expect(path[60][2]).toBeLessThan(90);
    expect(steps[1]).toBeGreaterThan(steps[0]);
    expect(new Set(path.slice(10).map(([name]) => name))).toEqual(new Set(['up', 'down']));
  });

  it('levels off at its ceiling and goes on sideways', () => {
    const bird = heron({ ceiling: 100 });
    const coming = hero(60);
    const path = Array.from({ length: 90 }, (_, tick) => drawnWith(bird, lookAt(tick, coming)));

    expect(Math.min(...path.map(([, , y]) => y))).toBe(100);
    expect(path[89][1]).toBeGreaterThan(path[60][1]);
  });

  it('flies back over the road from a hero who comes from its right', () => {
    const bird = heron();
    const coming = hero(170);
    drawnWith(bird, lookAt(0, coming));

    expect(bird.away).toBe(-1);
    expect(drawnWith(bird, lookAt(60, coming))[2]).toBeLessThan(90);
  });

  it('is not turned round if it only stirs where it is', () => {
    const lying = heron({ speed: 0, rise: 0, ticks: Infinity, turns: false });

    expect(drawnWith(lying, lookAt(0, hero(170)))).toEqual(['crouch', 100, 120]);
    expect(drawnWith(lying, lookAt(500, hero(170))).slice(1)).toEqual([100, 120]);
  });

  it('is gone for the run once it has flown, and stands there again on the next', () => {
    const bird = heron({ ticks: 80 });
    const [first, next] = [hero(60), hero(600)];
    drawnWith(bird, lookAt(0, first));

    expect(drawnWith(bird, lookAt(80, first))).toBeUndefined();
    expect(drawnWith(bird, lookAt(900, first))).toBeUndefined();
    expect(drawnWith(bird, lookAt(901, next))).toEqual(['stand', 100, 120]);
  });

  it('may wait a while once it has seen him, so a flock goes one after another', () => {
    const bird = heron({ after: 12 });
    const coming = hero(60);
    const names = [0, 11, 12].map((tick) => drawnWith(bird, lookAt(tick, coming))[0]);

    expect(names).toEqual(['stand', 'stand', 'crouch']);
    expect(drawnWith(bird, lookAt(72, coming))[1]).toBeGreaterThan(160);
  });

  it('leaves a gate it sits on at the first blow on it, however far off he stands', () => {
    const far = hero(500);
    const struckAt = (x, hits) => ({ ...lookAt(0, far), fences: [{ x, hits }] });

    expect(drawnWith(heron({ perch: 'fence' }), struckAt(130, 0))[0]).toBe('stand');
    expect(drawnWith(heron({ perch: 'fence' }), struckAt(400, 1))[0]).toBe('stand');
    expect(drawnWith(heron(), struckAt(130, 1))[0]).toBe('stand');
    expect(drawnWith(heron({ perch: 'fence' }), struckAt(130, 1))[0]).toBe('crouch');
  });

  it('may have a way of its own, whichever side he comes from', () => {
    const bird = heron({ way: -1 });
    const coming = hero(60);
    drawnWith(bird, lookAt(0, coming));

    expect(bird.away).toBe(-1);
  });

  it('flies from a giant who comes up beside it too, and stays gone once he has fallen', () => {
    const bird = heron({ ticks: 80 });
    const far = hero(500);
    const giant = { side: 'enemy', x: 70, def: { wades: true } };

    expect(drawnWith(bird, lookAt(0, far, giant))[0]).toBe('crouch');
    expect(bird.away).toBe(1);
    expect(drawnWith(bird, lookAt(900, far))).toBeUndefined();
  });

  it('comes home, if it is one that does, once the giant is stone and nobody stands there', () => {
    const bird = heron({ ticks: 80, comesBack: 60 });
    const giant = { side: 'enemy', x: 70, def: { wades: true } };
    const stone = { ...giant, yielding: { phase: 'rest' } };
    drawnWith(bird, lookAt(0, hero(500), giant));
    const [far, near] = [hero(500), hero(130)];
    bird.startledBy = far;

    expect(drawnWith(bird, lookAt(400, far, giant))).toBeUndefined();
    expect(drawnWith(bird, lookAt(500, far, near, stone))).toBeUndefined();

    drawnWith(bird, lookAt(600, far, stone));
    const [, x, y] = drawnWith(bird, lookAt(610, far, stone));
    expect(x).toBeGreaterThan(140);
    expect(y).toBeLessThan(100);
    expect(drawnWith(bird, lookAt(660, far, stone))).toEqual(['stand', 100, 120]);
  });

  it('may keep more than one frame for its rest', () => {
    const flight = { frames: 5, period: 5, rests: 2, restPeriod: 30, wings: 2 };
    const shown = [0, 30, 60].map((tick) => flightFrame(flight, { tick, since: null }));

    expect(shown).toEqual([0, 1, 0]);
    expect(flightFrame(flight, { tick: 0, since: 0 })).toBe(2);
    expect(flightFrame(flight, { tick: 0, since: 5 })).toBe(3);
  });

  it('does not slide while it still crouches', () => {
    expect(flightPath({ speed: 2, rise: 1 }, -3)).toEqual({ across: 0, up: 0 });
  });

  it('is drawn among the live pieces, before those that only play their frames', () => {
    const { painter, drawn } = pictureRecorder();
    const names = [];
    const context = { ...painter.context, drawImage: (image) => names.push(image.name) };
    const look = lookAt(0, hero(60));
    drawLive(context, { live: [heron()], look });

    expect(names).toEqual(['crouch']);
    expect(drawn).toEqual([]);
  });
});
