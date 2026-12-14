import { describe, expect, it } from 'vitest';
import {
  drawLampIntro,
  haloBox,
  lampShare,
} from '../../../../src/render/scene/ambient/lamp-intro.js';
import { ROOF_LAMPS } from '../../../../src/data/backdrops/bokor-lights.js';

const effect = ROOF_LAMPS;

describe("the roof's lamps lighting one by one", () => {
  it('stay dark as the heroes step off the lift', () => {
    expect(
      [0, 1, 2].map((index) => lampShare({ effect, heroOffset: 10, boss: null, index })),
    ).toEqual([0, 0, 0]);
  });

  it('light from the right as the hero comes on, the beacon house first', () => {
    const shares = [0, 1, 2].map((index) =>
      lampShare({ effect, heroOffset: 70, boss: null, index }),
    );

    expect(shares[0]).toBe(1);
    expect(shares[1]).toBeGreaterThan(0);
    expect(shares[2]).toBe(0);
  });

  it('are all lit while the boss stands, and out while he has turned', () => {
    const boss = { kind: 'lamplighter', hp: 300, maxHp: 320, state: 'idle' };
    const turned = { ...boss, hp: 100 };

    expect(lampShare({ effect, heroOffset: 0, boss, index: 2 })).toBe(1);
    expect(lampShare({ effect, heroOffset: 0, boss: turned, index: 2 })).toBe(0);
  });

  it('lays a pool and a halo under each lit lamp and fills a post glass', () => {
    const drawn = [];
    const piece = (name) => ({ ready: true, image: { width: 60, height: 14, name } });
    const context = {
      save: () => {},
      restore: () => {},
      translate: () => {},
      scale: () => {},
      drawImage: (image) => drawn.push(image.name),
    };
    Object.defineProperty(context, 'globalAlpha', { set: () => {} });
    const painter = {
      context,
      use: () => painter,
      alpha: () => painter,
      rect: () => drawn.push('glass') && painter,
    };
    const game = { player: { x: 300 }, camera: { x: 0 }, boss: null };
    const sprites = { 'pool-amber': piece('pool'), 'halo-amber': piece('halo') };
    drawLampIntro(painter, {
      effect,
      tick: 0,
      cameraX: 0,
      colors: { lamps: ['a', 'h'] },
      game,
      sprites,
    });

    expect(drawn.filter((name) => name === 'pool')).toHaveLength(3);
    expect(drawn.filter((name) => name === 'halo')).toHaveLength(3);
    expect(drawn).toContain('glass');
  });

  it("draws a lamp's halo at its own size round its flame, the picture's size by default", () => {
    const halo = { width: 40, height: 30 };

    expect(haloBox(halo, { head: 100 }, 50)).toEqual({ x: 30, y: 85, width: 40, height: 30 });
    expect(haloBox(halo, { head: 100, halo: 0.5 }, 50)).toEqual({
      x: 40,
      y: 92.5,
      width: 20,
      height: 15,
    });
  });
});
