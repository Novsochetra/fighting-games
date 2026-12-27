import { existsSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { PREAH_KHAN } from '../../../src/art/painted-themes/preah-khan.js';
import { STORM_FX } from '../../../src/data/backdrops/preah-khan-court-storm.js';
import * as glowing from '../../../src/data/backdrops/preah-khan-glow.js';
import * as weather from '../../../src/data/backdrops/preah-khan-weather.js';
import { drawAmbientEffect } from '../../../src/render/scene/ambient/index.js';
import { picturesOf, pictureRecorder } from '../../support/picture-recorder.js';

const FX = fileURLToPath(new URL('../../../assets/backdrops/preah-khan/fx/', import.meta.url));
const ALL_FX = [...weather.PREAH_KHAN_FX, ...STORM_FX];
const sprites = picturesOf(Object.fromEntries(ALL_FX.map((name) => [name, [40, 40]])));

const FLOOR = 184;
const lights = [
  glowing.sunGlow(300, 90),
  glowing.pool(150, FLOOR),
  glowing.candle(220, FLOOR),
  glowing.furnace(260, FLOOR),
].flat();

const effects = [
  weather.windStreaks(),
  weather.hoppingSand(),
  weather.blownLeaves(),
  glowing.glow(lights),
  glowing.risingSparks([[200, 150]]),
];

describe("Preah Khan's air", () => {
  it('names only pictures that are there, and lists every one its lights need', () => {
    expect(ALL_FX.filter((name) => !existsSync(`${FX}${name}.png`))).toEqual([]);
    expect(lights.filter(({ name }) => !ALL_FX.includes(name))).toEqual([]);
  });

  it.each(effects.map((effect, i) => [`${effect.kind} ${effect.name ?? ''} ${i}`, effect]))(
    '%s has its colour in the theme and draws something',
    (_name, effect) => {
      const { painter, drawn, rects } = pictureRecorder();
      const colors = PREAH_KHAN.ambient;
      drawAmbientEffect(painter, { effect, tick: 1700, cameraX: 0, colors, sprites, game: null });

      expect(drawn.length + rects.length).toBeGreaterThan(0);
    },
  );

  it('lays the light of flames on the wall behind the fighters, and less than a quarter of it on them', () => {
    const [behind, before] = glowing.flames([glowing.furnace(200, FLOOR)]);
    const halo = ({ lights: all }) => all.find(({ name }) => name === 'halo-furnace').alpha;

    expect([behind.plane, before.plane]).toEqual(['wall', 'front']);
    expect(halo(before)).toBeLessThan(halo(behind) / 4);
    expect(before.lights.some(({ name }) => name.startsWith('pool-'))).toBe(false);
  });
});
