import { describe, expect, it } from 'vitest';
import { cloudFlashAt } from '../../../../src/render/scene/ambient/cloud-flash.js';
import { drawLightSprites } from '../../../../src/render/scene/ambient/light-sprites.js';
import { tileHash } from '../../../../src/render/tiles/tile-cells.js';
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

  it('is laid over the scene as it is painted where it is no light (`blend`)', () => {
    const blends = [undefined, 'source-over'].map((blend) => {
      const { painter } = recorder();
      let laid = null;
      painter.context.drawImage = () => (laid = painter.context.globalCompositeOperation);
      const effect = { lights: [{ ...ring, flicker: 0, blend }] };
      drawLightSprites(painter, { effect, tick: 0, cameraX: 0, sprites });

      return laid;
    });

    expect(blends).toEqual(['lighter', 'source-over']);
  });

  it('swells and fades once every `pulse` ticks', () => {
    alphas.length = 0;

    for (const tick of [0, 25, 50, 75]) {
      const effect = { lights: [{ ...ring, pulse: 100 }] };
      drawLightSprites({ context }, { effect, tick, cameraX: 0, sprites });
    }

    expect(alphas.map(({ alpha }) => Math.round(alpha * 100))).toEqual([55, 100, 55, 10]);
  });

  it('never sinks further than its `depth`, as a shaft of dust in the sun', () => {
    alphas.length = 0;

    for (const tick of [25, 75]) {
      const effect = { lights: [{ ...ring, pulse: 100, depth: 0.2 }] };
      drawLightSprites({ context }, { effect, tick, cameraX: 0, sprites });
    }

    expect(alphas.map(({ alpha }) => Math.round(alpha * 100))).toEqual([100, 60]);
  });

  it('sways from side to side as the leaves it comes through do', () => {
    alphas.length = 0;
    const effect = { lights: [{ ...ring, sway: { reach: 4, period: 100 } }] };

    for (const tick of [0, 25, 75]) {
      drawLightSprites({ context }, { effect, tick, cameraX: 0, sprites });
    }

    expect(alphas.map(({ x }) => x)).toEqual([70, 74, 66]);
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

  it('never sinks further than its `depth`, as a shaft of dust in the sun', () => {
    alphas.length = 0;

    for (const tick of [25, 75]) {
      const effect = { lights: [{ ...ring, pulse: 100, depth: 0.2 }] };
      drawLightSprites({ context }, { effect, tick, cameraX: 0, sprites });
    }

    expect(alphas.map(({ alpha }) => Math.round(alpha * 100))).toEqual([100, 60]);
  });

  it('moves with its plate, at its own parallax', () => {
    alphas.length = 0;
    const effect = { lights: [{ ...ring, parallax: 0.25 }] };

    drawLightSprites({ context }, { effect, tick: 0, cameraX: 200, sprites });

    expect(alphas[0].x).toBe(100 - 50 - 30);
  });

  it('comes up over the first two of the road it is `seen` on, and goes out over the last two', () => {
    const strengthsOf = (seen) =>
      [499, 500, 538, 576, 600, 650, 710, 770, 771].map((cameraX) => {
        alphas.length = 0;
        const effect = { lights: [{ ...ring, x: 200, parallax: 0.25, flicker: 0, seen }] };
        drawLightSprites({ context }, { effect, tick: 0, cameraX, sprites });

        return alphas[0]?.alpha ?? 0;
      });

    expect(strengthsOf([500, 576, 650, 770])).toEqual([0, 0, 0.5, 1, 1, 1, 0.5, 0, 0]);
    expect(strengthsOf()).toEqual(Array(9).fill(1));
  });

  it('sways from side to side as the leaves it comes through do', () => {
    alphas.length = 0;
    const effect = { lights: [{ ...ring, sway: { reach: 4, period: 100 } }] };

    for (const tick of [0, 25, 75]) {
      drawLightSprites({ context }, { effect, tick, cameraX: 0, sprites });
    }

    expect(alphas.map(({ x }) => x)).toEqual([70, 74, 66]);
  });

  it('swings with the lantern it comes from, on the beat that lantern keeps (`hangs`)', () => {
    alphas.length = 0;
    const period = 96;
    const [left, top, zoneLeft] = [180, 48, 7512];
    const sway = { reach: 4, period, hangs: [left, top] };
    const effect = { lights: [{ ...ring, sway }] };
    // the first tick of the lantern's first frame, by the beat its picture starts on (tile-live.js)
    const first = period - (tileHash(zoneLeft + left, top) % period);

    for (const tick of [first + 8, first + 8 + period / 4, first + 8 + (period * 3) / 4]) {
      drawLightSprites({ context }, { effect, tick, cameraX: 0, zoneLeft, sprites });
    }

    expect(alphas.map(({ x }) => Math.round(x))).toEqual([70, 74, 66]);
  });

  it('comes up over the second a fight turns in, where it belongs to that turn (`turns`)', () => {
    const effect = { turns: true, lights: [{ ...ring, flicker: 0 }] };
    const boss = { kind: 'djinn', hp: 40, maxHp: 100 };
    const game = { boss, fighters: [boss] };
    const strengths = [100, 130, 160].map((tickCount) => {
      alphas.length = 0;
      game.tickCount = tickCount;
      drawLightSprites({ context }, { effect, tick: 0, cameraX: 0, sprites, game });

      return alphas[0]?.alpha ?? 0;
    });

    expect(strengths).toEqual([0, 0.5, 1]);
  });

  it('thickens as a tower comes down (`stirs`) and eases back', () => {
    alphas.length = 0;
    const effect = { stirs: 2, lights: [{ ...ring, alpha: 0.2, flicker: 0 }] };
    const game = { tickCount: 1000, topples: [{ landedAt: null }, { landedAt: 1000 }] };

    drawLightSprites({ context }, { effect, tick: 0, cameraX: 0, sprites, game });
    drawLightSprites(
      { context },
      { effect, tick: 0, cameraX: 0, sprites, game: { ...game, tickCount: 1120 } },
    );
    drawLightSprites({ context }, { effect, tick: 0, cameraX: 0, sprites });

    expect(alphas.map(({ alpha }) => Math.round(alpha * 100))).toEqual([40, 30, 20]);
  });

  it('goes from one whole tone to the next (`tones`), each light on a step of its own', () => {
    const tones = [1, 0.8, 0.6, 0.8];
    const effect = { lights: [0, 100].map((x) => ({ ...ring, x, alpha: 1, tones, period: 50 })) };
    const alphasAt = (tick) => {
      alphas.length = 0;
      drawLightSprites({ context }, { effect, tick, cameraX: 0, sprites });

      return alphas.map(({ alpha }) => alpha);
    };

    expect(alphasAt(0)).toEqual([1, 0.8]);
    expect(alphasAt(49)).toEqual([1, 0.8]);
    expect(alphasAt(50)).toEqual([0.8, 0.6]);
    expect(alphasAt(150)).toEqual([0.8, 1]);
  });
});
