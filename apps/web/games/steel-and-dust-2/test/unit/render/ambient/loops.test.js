import { describe, expect, it } from 'vitest';
import { drawAmbient } from '../../../../src/render/scene/ambient/index.js';
import { drawLoops } from '../../../../src/render/scene/ambient/loops.js';
import { pictureRecorder, picturesOf } from '../../../support/picture-recorder.js';

const sprites = picturesOf({ 'dog-0': [20, 12], 'dog-1': [20, 12] });
const dog = { frames: ['dog-0', 'dog-1'], period: 10, x: 200, foot: 150 };

function drawnBy(loop, { tick = 0, cameraX = 0 } = {}) {
  const { painter, drawn } = pictureRecorder();
  drawLoops(painter, { effect: { loops: [loop] }, tick, cameraX, sprites, game: null });

  return drawn;
}

describe('a picture that plays on its spot', () => {
  it('stands with its middle on its spot and its foot on its row, a frame after another', () => {
    expect(drawnBy(dog)[0]).toMatchObject({ name: 'dog-0', x: 190, y: 138, alpha: 1 });
    expect(drawnBy(dog, { tick: 10 })[0].name).toBe('dog-1');
  });

  it('is laid as it is unless its blend says otherwise', () => {
    expect(drawnBy(dog)[0].blend).toBe('source-over');
    expect(drawnBy({ ...dog, blend: 'lighter', alpha: 0.4 })[0]).toMatchObject({
      blend: 'lighter',
      alpha: 0.4,
    });
  });

  it('moves with the camera as a layer of its parallax does', () => {
    expect(drawnBy({ ...dog, parallax: 0.25 }, { cameraX: 102 })[0].x).toBe(
      200 + Math.round(-102 * 0.25) - 10,
    );
  });

  it("shows a boat's wash only while she sails", () => {
    const wash = { ...dog, x: 40, aboard: true, underWay: true };
    const { painter, drawn } = pictureRecorder();
    const crossing = (boat) =>
      drawLoops(painter, {
        effect: { loops: [wash] },
        tick: 0,
        cameraX: 0,
        sprites,
        game: { boats: [{ x: 100, mooring: 300, ...boat }] },
      });

    crossing({ sailing: false });
    crossing({ sailing: true, x: 300 });
    expect(drawn).toEqual([]);

    crossing({ sailing: true });
    expect(drawn[0].x).toBe(130);
  });

  it('comes on between two places of the camera where it says so', () => {
    const lit = { ...dog, alpha: 0.8, comesOn: [100, 200], parallax: 0 };
    const shown = [0, 150, 300].map((cameraX) => drawnBy(lit, { cameraX })[0].alpha);

    expect(shown).toEqual([0, 0.4, 0.8]);
  });

  it('draws nothing off the screen or before its picture has come', () => {
    expect(drawnBy(dog, { cameraX: 400 })).toEqual([]);
    expect(drawnBy({ ...dog, frames: ['late'] })).toEqual([]);
  });

  it('lies on the water wherever the flood has brought it, and nowhere without one', () => {
    const light = { ...dog, foot: undefined, y: 2, onWater: true };
    const { painter, drawn } = pictureRecorder();
    const terrain = { water: [{ from: 0, to: 400, level: 170, pool: true }], platforms: [] };
    drawLoops(painter, {
      effect: { loops: [light] },
      tick: 0,
      cameraX: 0,
      sprites,
      game: { terrain },
    });

    expect(drawn[0].y).toBe(172);
    expect(drawnBy(light)).toEqual([]);
  });

  it('may show only while the water stands high, coming between the two rows it is given', () => {
    const mirror = { ...dog, foot: undefined, y: 1, onWater: true, alpha: 0.8, shows: [172, 156] };
    const alphaWith = (level) => {
      const { painter, drawn } = pictureRecorder();
      const game = { terrain: { water: [{ from: 0, to: 400, level, pool: true }], platforms: [] } };
      drawLoops(painter, { effect: { loops: [mirror] }, tick: 0, cameraX: 0, sprites, game });

      return drawn[0].alpha;
    };

    expect(alphaWith(190)).toBe(0);
    expect(alphaWith(164)).toBeCloseTo(0.4);
    expect(alphaWith(149)).toBeCloseTo(0.8);
  });

  it('may show only as the water goes over it, staying on its own row', () => {
    const steam = { ...dog, shows: [186, 184, 172, 164] };
    const drawnWith = (level) => {
      const { painter, drawn } = pictureRecorder();
      const game = { terrain: { water: [{ from: 0, to: 400, level, pool: true }], platforms: [] } };
      drawLoops(painter, { effect: { loops: [steam] }, tick: 0, cameraX: 0, sprites, game });

      return drawn[0];
    };

    expect([192, 178, 168, 149].map((level) => drawnWith(level).alpha)).toEqual([0, 1, 0.5, 0]);
    expect(drawnWith(178).y).toBe(dog.foot - 12);
  });

  it('goes with the boat that carries the heroes, and shows nowhere without one', () => {
    const { painter, drawn } = pictureRecorder();
    const game = { boats: [{ x: 500, raiders: [] }, { x: 640 }] };
    const effect = { loops: [{ ...dog, x: 48, aboard: true }] };
    drawLoops(painter, { effect, tick: 0, cameraX: 100, zoneLeft: 400, sprites, game });

    expect(drawn.map(({ x }) => x)).toEqual([640 - 400 + 48 - 10 - 100]);
    expect(drawnBy({ ...dog, aboard: true })).toEqual([]);
  });

  it('needs no colour of its road', () => {
    const { painter, drawn } = pictureRecorder();
    const effects = [{ kind: 'loops', plane: 'back', loops: [dog] }];
    drawAmbient(painter, { effects, plane: 'back', tick: 0, cameraX: 0, colors: {}, sprites });

    expect(drawn).toHaveLength(1);
  });
});
