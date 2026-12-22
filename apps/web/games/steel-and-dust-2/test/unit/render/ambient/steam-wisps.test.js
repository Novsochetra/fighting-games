import { describe, expect, it } from 'vitest';
import { drawSteamWisps, wispFrame } from '../../../../src/render/scene/ambient/steam-wisps.js';
import { CELLAR_STEAM } from '../../../../src/data/backdrops/bokor-water.js';

describe('steam rising in wisps', () => {
  it('plays its four frames in a loop, eight ticks each', () => {
    const frames = [0, 8, 16, 24, 32].map((tick) => wispFrame(tick).name);

    expect(frames).toEqual([
      'steam-wisp-0',
      'steam-wisp-1',
      'steam-wisp-2',
      'steam-wisp-3',
      'steam-wisp-0',
    ]);
  });

  it('rises a pixel within each frame, so it climbs rather than flickers', () => {
    expect([0, 3, 4, 7, 8].map((tick) => wispFrame(tick).rise)).toEqual([0, 0, 1, 1, 0]);
    expect(wispFrame(0, 8).name).toBe('steam-wisp-1');
  });

  const drawn = (effect) => {
    const draws = [];
    const image = { width: 18, height: 44 };
    const context = {
      save() {},
      restore() {},
      translate() {},
      scale() {},
      drawImage: (...args) => draws.push(args.slice(-4)),
    };
    const sprites = Object.fromEntries(
      [0, 1, 2, 3].map((i) => [`steam-wisp-${i}`, { ready: true, image }]),
    );
    drawSteamWisps({ context }, { effect, tick: 0, cameraX: 0, sprites });

    return draws.map(([x, y]) => [x, y + 44]);
  };

  it('stands one wisp on each source', () => {
    expect(drawn({ emitters: [{ x: 100, y: 120 }] })).toEqual([[91, 120]]);
  });

  it('stands a second wisp 10 px aside where a source asks for a pair', () => {
    expect(drawn({ emitters: [{ x: 100, y: 120, pair: true }] })).toEqual([
      [91, 120],
      [101, 120],
    ]);
  });

  it('rises from the boiler and the pipe in the Cellars, not in round puffs', () => {
    expect(CELLAR_STEAM.map(({ kind }) => kind)).toEqual(['steamWisps']);
  });
});
