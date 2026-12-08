import { describe, expect, it } from 'vitest';
import { drawLightSprites } from '../../../../src/render/scene/ambient/light-sprites.js';
import { ROAD_GLOW } from '../../../../src/data/backdrops/bokor-lights.js';

function recorder() {
  const drawn = [];
  const context = {
    save: () => {},
    restore: () => {},
    drawImage: (image, ...args) => drawn.push([image.name, ...args]),
  };

  return { painter: { context }, drawn };
}

const piece = (name) => ({ ready: true, image: { width: 60, height: 14, name } });
const sprites = {
  'pool-amber': piece('pool'),
  'halo-candle': piece('candle'),
  'halo-amber': piece('halo'),
};

describe("a zone's painted light", () => {
  it("lights the cable car's lamp only once the car is ready", () => {
    const waiting = recorder();
    drawLightSprites(waiting.painter, {
      effect: ROAD_GLOW,
      tick: 0,
      cameraX: 800,
      sprites,
      game: { stage: {} },
    });
    const ready = recorder();
    drawLightSprites(ready.painter, {
      effect: ROAD_GLOW,
      tick: 0,
      cameraX: 800,
      sprites,
      game: { stage: { exit: {} } },
    });

    expect(waiting.drawn.some(([name]) => name === 'halo')).toBe(false);
    expect(ready.drawn.some(([name]) => name === 'halo')).toBe(true);
  });

  it('spreads a pool to its own width', () => {
    const { painter, drawn } = recorder();
    drawLightSprites(painter, {
      effect: ROAD_GLOW,
      tick: 0,
      cameraX: 800,
      sprites,
      game: { stage: {} },
    });
    const pool = drawn.find(([name]) => name === 'pool');

    expect(pool.at(-2)).toBe(44);
  });
});
