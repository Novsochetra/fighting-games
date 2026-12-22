import { describe, expect, it } from 'vitest';
import {
  drawSeaStrip,
  givenBack,
  seaTiles,
  shoreAt,
  surfaceAt,
} from '../../../../src/render/scene/ambient/sea-strip.js';

const SEA = { from: 0, to: 1000, cameraX: 0, width: 128, shift: 0 };

describe('the open sea tiled along a zone', () => {
  it('lays tiles edge to edge across the screen, cut to the stretch', () => {
    const tiles = seaTiles(SEA);

    expect(tiles.map(({ x }) => x)).toEqual([0, 128, 256]);
    expect(tiles.at(-1).clipWidth).toBe(384 - 256);
  });

  it('starts at the stretch, not the screen, where the stretch starts on it', () => {
    const tiles = seaTiles({ ...SEA, from: 100, cameraX: 0 });

    expect(tiles[0].clipLeft).toBe(100);
    expect(tiles.reduce((sum, tile) => sum + tile.clipWidth, 0)).toBe(284);
  });

  it('swells sideways with its drift, the tiles keeping their width', () => {
    const tiles = seaTiles({ ...SEA, shift: 40 });

    expect(tiles.map(({ x }) => x)).toEqual([-88, 40, 168, 296]);
    expect(tiles[0].clipLeft).toBe(0);
  });

  it('lays nothing off its stretch or before its picture is in', () => {
    expect(seaTiles({ ...SEA, cameraX: 2000 })).toEqual([]);
    expect(seaTiles({ ...SEA, width: 0 })).toEqual([]);
  });

  it('draws its picture as it is, never added on, on its waterline', () => {
    const drawn = [];
    const context = {
      save: () => {},
      restore: () => {},
      beginPath: () => {},
      rect: () => {},
      clip: () => {},
      translate: () => {},
      scale: () => {},
      drawImage: (...args) => drawn.push({ args, blend: context.globalCompositeOperation }),
    };
    const sprites = { sea: { ready: true, image: { width: 256, height: 20 } } };
    const effect = { sprite: 'sea', from: 0, to: 300, surface: 196 };

    drawSeaStrip({ context }, { effect, tick: 0, cameraX: 0, sprites });

    expect(drawn).toHaveLength(2);
    expect(drawn.every(({ blend }) => blend === 'source-over')).toBe(true);
    expect(drawn[0].args[6]).toBe(196);
  });
});

describe('surf that runs up the sand and back', () => {
  const surf = { surface: 196, swash: { reach: 3, period: 160 } };

  it('lifts and lowers its waterline by its reach once a period', () => {
    expect([0, 40, 80, 120].map((tick) => surfaceAt(surf, tick))).toEqual([196, 199, 196, 193]);
  });

  it('keeps a sea without swash on its line', () => {
    expect(surfaceAt({ surface: 196 }, 40)).toBe(196);
  });
});

describe('the swell under a boss who has turned', () => {
  it('lifts the waterline by its own reach once he is under half health', () => {
    const drawn = [];
    const context = {
      save: () => {},
      restore: () => {},
      beginPath: () => {},
      rect: () => {},
      clip: () => {},
      translate: () => {},
      scale: () => {},
      drawImage: (...args) => drawn.push(args[6]),
    };
    const sprites = { sea: { ready: true, image: { width: 400, height: 20 } } };
    const effect = {
      sprite: 'sea',
      from: 0,
      to: 300,
      surface: 196,
      turnSwash: { reach: 4, period: 160 },
    };
    const boss = (hp) => ({ kind: 'yutthka', hp, maxHp: 100 });

    for (const hp of [90, 40]) {
      drawSeaStrip(
        { context },
        { effect, tick: 40, cameraX: 0, sprites, game: { boss: boss(hp) } },
      );
    }

    expect(drawn).toEqual([196, 200]);
  });
});

describe('a sea that comes in against a slope of sand (`shore`)', () => {
  const shore = [
    [1200, 184],
    [1230, 202],
  ];

  it('starts on the slope at the row of its waterline', () => {
    expect(shoreAt(shore, 184)).toBe(1200);
    expect(shoreAt(shore, 193)).toBe(1215);
    expect(shoreAt(shore, 202)).toBe(1230);
  });

  it('runs straight down past the ends of the slope', () => {
    expect(shoreAt(shore, 170)).toBe(1200);
    expect(shoreAt(shore, 215)).toBe(1230);
  });
});

describe('a swell that lifts the sea (`rise`)', () => {
  it('rises and falls about a line that many rows over its own', () => {
    const swell = { surface: 196, swash: { reach: 4, period: 160, rise: 4 } };

    expect([0, 40, 80, 120].map((tick) => surfaceAt(swell, tick))).toEqual([192, 196, 192, 188]);
  });
});

describe('what a thing the hero fells gives back in the water (`topple`)', () => {
  const stands = { topple: { look: 'shell', down: false } };
  const lies = { topple: { look: 'shell', down: true } };
  const roadWith = (state) => ({
    topples: [
      { look: 'tree', state: 'down' },
      { look: 'shell', state },
    ],
  });

  it('shows the upright one until it is down, also where no game is on', () => {
    expect(givenBack(stands, null)).toBe(true);
    expect(givenBack(stands, roadWith('leaning'))).toBe(true);
    expect(givenBack(lies, roadWith('falling'))).toBe(false);
  });

  it('changes to the other once it lies there', () => {
    expect(givenBack(stands, roadWith('down'))).toBe(false);
    expect(givenBack(lies, roadWith('down'))).toBe(true);
  });

  it('leaves a strip with no such thing alone', () => {
    expect(givenBack({}, roadWith('down'))).toBe(true);
  });
});
