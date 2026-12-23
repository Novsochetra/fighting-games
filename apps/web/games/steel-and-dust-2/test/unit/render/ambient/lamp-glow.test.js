import { describe, expect, it } from 'vitest';
import { byLamp, glowOf, lampGlow } from '../../../../src/render/scene/ambient/lamp-glow.js';
import { drawLightSprites } from '../../../../src/render/scene/ambient/light-sprites.js';
import { drawLoops } from '../../../../src/render/scene/ambient/loops.js';
import { smokePuffs } from '../../../../src/render/scene/lamp-smoke.js';
import { pictureRecorder, picturesOf } from '../../../support/picture-recorder.js';

const LEFT = 300;
const ticks = Array.from({ length: 200 }, (_, tick) => tick);
const mean = (values) => values.reduce((sum, value) => sum + value, 0) / values.length;
const warmOf = (lamp) => ticks.map((tick) => lampGlow(lamp, { tick }).warm);
const sprites = picturesOf({ halo: [60, 60], pale: [44, 44], 'flame-0': [7, 8] });
const lamps = (over) => ({
  game: { lamps: [{ left: LEFT, place: 0, lit: 1, troubled: 0, ...over }] },
  zoneLeft: LEFT,
});

function lightsAt(over, light = {}) {
  const recorder = pictureRecorder();
  const lights = [{ name: 'halo', x: 100, y: 50, alpha: 1, flicker: 0, lamp: 0, ...light }];
  const air = { effect: { lights }, tick: 0, cameraX: 0, sprites, ...lamps(over) };
  drawLightSprites(recorder.painter, air);

  return recorder.drawn;
}

describe('how a lamp burns', () => {
  it('is steady and all its own while nothing troubles it', () => {
    expect(new Set(warmOf({ lit: 1, troubled: 0 }))).toEqual(new Set([1]));
    expect(lampGlow({ lit: 1, troubled: 0 }, { tick: 9 }).cold).toBe(0);
  });

  it('is low, pale and never still while her light is near', () => {
    const warm = warmOf({ lit: 1, troubled: 1 });

    expect(mean(warm)).toBeLessThan(0.2);
    expect(new Set(warm).size).toBeGreaterThan(20);
    expect(lampGlow({ lit: 1, troubled: 1 }, { tick: 9 }).cold).toBeGreaterThan(0.4);
  });

  it('gutters as it goes out, and is dark once it is', () => {
    expect(new Set(warmOf({ lit: 0.5, troubled: 0 })).size).toBeGreaterThan(20);
    expect(lampGlow({ lit: 0, troubled: 1 }, { tick: 3 })).toEqual({ warm: 0, cold: 0 });
  });

  it('is the same on a tick however often it is drawn', () => {
    const lamp = { lit: 1, troubled: 0.7 };

    expect(lampGlow(lamp, { tick: 77 })).toEqual(lampGlow(lamp, { tick: 77 }));
  });
});

describe('a light of the scene that belongs to a lamp', () => {
  it('burns as it does, with the pale one in the middle of it', () => {
    expect(lightsAt({}).map(({ name, alpha }) => [name, alpha])).toEqual([['halo', 1]]);

    const [warm, cold] = lightsAt({ troubled: 1 }, { cold: 'pale' });
    expect(warm.alpha).toBeLessThan(0.3);
    expect(cold).toMatchObject({ name: 'pale', x: 100 - 22, y: 50 + 8 });
  });

  it('is dark with it', () => {
    expect(lightsAt({ lit: 0 }, { cold: 'pale' })).toEqual([]);
  });

  it('is its own where it belongs to none, or its zone has no such lamp', () => {
    expect(glowOf({}, lamps({ lit: 0 }))).toEqual({ warm: 1, cold: 0 });
    expect(glowOf({ lamp: 4 }, lamps({ lit: 0 }))).toEqual({ warm: 1, cold: 0 });
    expect(glowOf({ lamp: 0 }, { game: null, zoneLeft: LEFT, tick: 0 }).warm).toBe(1);
  });

  it('takes its flame with it', () => {
    const flameAt = (over) => {
      const recorder = pictureRecorder();
      const loops = [{ frames: ['flame-0'], x: 100, foot: 60, lamp: 0 }];
      const air = { effect: { loops }, tick: 0, cameraX: 0, sprites, ...lamps(over) };
      drawLoops(recorder.painter, air);

      return recorder.drawn[0].alpha;
    };

    expect(flameAt({})).toBe(1);
    expect(flameAt({ lit: 0 })).toBe(0);
  });
});

describe('a loop that belongs to a lamp', () => {
  const dim = [
    [0.1, []],
    [0.6, ['small']],
  ];
  const round = { frames: ['whole'], lamp: 0, dim };
  const framesAt = (over, tick) => byLamp(round, { ...lamps(over), tick });

  it('goes down to a smaller one and to none, and is never thinned out', () => {
    expect(framesAt({}, 0)).toMatchObject({ loop: { frames: ['whole'] }, share: 1 });

    const guttering = ticks.map((tick) => framesAt({ troubled: 0.6 }, tick));
    expect(new Set(guttering.map(({ share }) => share))).toEqual(new Set([1]));
    expect(guttering.some(({ loop }) => loop.frames[0] === 'small')).toBe(true);
    expect(framesAt({ lit: 0 }, 0).loop.frames).toEqual([]);
  });

  it('is hers where it is the pale half of a pair', () => {
    const pale = { frames: ['pale'], lamp: 0, cold: true };

    expect(byLamp(pale, { ...lamps({}), tick: 0 }).share).toBe(0);
    expect(byLamp(pale, { ...lamps({ troubled: 1 }), tick: 0 }).share).toBeGreaterThan(0.3);
  });
});

describe('the smoke of a lamp gone out', () => {
  it('climbs from its wick, thinning, and is gone', () => {
    const early = smokePuffs({ x: 50, y: 100, out: 10 });
    const late = smokePuffs({ x: 50, y: 100, out: 40 });

    expect(early.every(({ y }) => y < 100)).toBe(true);
    expect(Math.min(...late.map(({ y }) => y))).toBeLessThan(Math.min(...early.map(({ y }) => y)));
    expect(late[0].alpha).toBeLessThan(early[0].alpha);
    expect(smokePuffs({ x: 50, y: 100, out: 90 })).toEqual([]);
  });
});
