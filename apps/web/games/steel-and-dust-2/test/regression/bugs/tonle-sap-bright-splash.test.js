import { describe, expect, it } from 'vitest';
import { FX_SPRITES, WORLD_SIZE } from '../../../src/data/fx-sprites.js';
import { washNamed } from '../../../src/data/lake-washes.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { drawMoatSplashes } from '../../../src/render/scene/moat-splashes.js';

const tonleSap = MISSIONS.find(({ theme }) => theme === 'tonleSap');

// what drew it: the first lake's bright blue splash went up in every gap of the grey and green zones
describe('a fall into the water of Tonle Sap', () => {
  it('throws up the painted splash in the colours of its water, in every gap', () => {
    const { water } = tonleSap.terrain;
    expect(water.length).toBeGreaterThan(10);
    for (const { wash } of water) {
      expect(washNamed(wash)).toMatchObject({ splash: 'kingSplash', splashScale: WORLD_SIZE });
    }
  });

  it('is gone with the last frame of its strip', () => {
    const { frames, ticks } = FX_SPRITES.kingSplash;
    const drawsAt = (time) => {
      const draws = [];
      const context = new Proxy({}, { get: (_, name) => () => draws.push(name) });
      const sheets = { ready: { kingSplash: true }, images: { kingSplash: {} }, tints: new Map() };
      const splash = { kind: 'splash', x: 20, y: 188, time };
      drawMoatSplashes(
        { context },
        { from: 0, to: 40, wash: 'grey' },
        { summons: [splash], sheets },
      );

      return draws.filter((name) => name === 'drawImage').length;
    };

    expect(drawsAt(1)).toBe(1);
    expect(drawsAt(frames * ticks)).toBe(0);
  });
});
