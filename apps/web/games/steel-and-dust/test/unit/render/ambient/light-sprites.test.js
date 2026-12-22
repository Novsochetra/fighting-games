import { describe, expect, it } from 'vitest';
import { cloudFlashAt } from '../../../../src/render/scene/ambient/cloud-flash.js';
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

describe('a light that breathes, or sits on a far plate', () => {
  const ring = { name: 'halo-amber', x: 100, y: 150, alpha: 1 };
  const alphas = [];
  const context = {
    save: () => {},
    restore: () => {},

    drawImage: (_image, ...args) =>
      alphas.push({ x: args[4] ?? args[0], alpha: context.globalAlpha }),
  };

  it('swells and fades once every `pulse` ticks', () => {
    alphas.length = 0;

    for (const tick of [0, 25, 50, 75]) {
      const effect = { lights: [{ ...ring, pulse: 100 }] };
      drawLightSprites({ context }, { effect, tick, cameraX: 0, sprites });
    }

    expect(alphas.map(({ alpha }) => Math.round(alpha * 100))).toEqual([55, 100, 55, 10]);
  });

  it('shows a rim of lightning only while its cloud flashes, as bright as the flash', () => {
    alphas.length = 0;
    const flash = { period: 300, soft: true };
    const effect = { lights: [{ ...ring, alpha: 0.8, flash }] };
    const ticks = Array.from({ length: 300 }, (_, tick) => tick);

    for (const tick of ticks) {
      drawLightSprites({ context }, { effect, tick, cameraX: 0, sprites });
    }

    const lit = ticks.filter((tick) => cloudFlashAt(flash, tick)?.lit);
    expect(alphas).toHaveLength(lit.length);
    expect(alphas[3].alpha).toBeCloseTo(0.8 * cloudFlashAt(flash, lit[3]).strength);
  });

  it('is put out by a flood that climbs over it (`shows`)', () => {
    const effect = { lights: [{ ...ring, flicker: 0, shows: [186, 190] }] };
    const lit = [192, 188, 170].map((level) => {
      alphas.length = 0;
      const game = { terrain: { water: [{ from: 0, to: 400, level, pool: true }], platforms: [] } };
      drawLightSprites({ context }, { effect, tick: 0, cameraX: 0, sprites, game });

      return alphas[0]?.alpha ?? 0;
    });

    expect(lit).toEqual([1, 0.5, 0]);
  });

  it('moves with its plate, at its own parallax', () => {
    alphas.length = 0;
    const effect = { lights: [{ ...ring, parallax: 0.25 }] };

    drawLightSprites({ context }, { effect, tick: 0, cameraX: 200, sprites });

    expect(alphas[0].x).toBe(100 - 50 - 30);
  });
});
