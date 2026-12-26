import { describe, expect, it } from 'vitest';
import { NEAK_PEAN_AIR } from '../../../src/data/backdrops/neak-pean-air.js';
import { CURTAIN, CURTAIN_BEAT } from '../../../src/data/backdrops/neak-pean-air-conduit-falls.js';
import { NEAK_PEAN_LIFE } from '../../../src/data/backdrops/neak-pean-life.js';
import { NEAK_PEAN } from '../../../src/data/backdrops/neak-pean.js';
import { THE_CONDUIT } from '../../../src/data/missions/specs/25-neak-pean-conduit.js';
import { emitterSpots } from '../../../src/render/scene/ambient/emitters.js';

const effectsOf = ({ ambient, afterBoss = [] }) => [...ambient, ...afterBoss];

function picturesOf(effect) {
  const loops = effect.loops ?? [];
  const ends = loops.flatMap(({ fall }) => [fall?.lip, fall?.foam]).filter(Boolean);
  const playing = [...loops, ...ends, ...(effect.movers ?? [])].flatMap(({ frames }) => frames);

  return [...playing, ...(effect.lights ?? []).map(({ name }) => name)];
}

const zones = Object.entries(NEAK_PEAN_AIR);
const named = zones.flatMap(([, own]) => effectsOf(own).flatMap(picturesOf));

describe('the air of Neak Pean', () => {
  it('loads every picture a zone plays', () => {
    const loaded = new Set(NEAK_PEAN.fx);
    const missing = named.filter((name) => name !== 'air-off' && !loaded.has(name));

    expect([...new Set(missing)]).toEqual([]);
  });

  it('gives every zone light or water that moves and something alive', () => {
    for (const [zone, own] of zones) {
      // on the open lake the sun's road is the lake's own, behind everything that lives
      const all = [...effectsOf(own), ...(NEAK_PEAN_LIFE[zone]?.far ?? [])];
      const kinds = all.map(({ kind }) => kind);

      expect(kinds, zone).toContain('npLife');
      expect(kinds, zone).toContain('loops');
      expect(kinds, zone).toContain('hideTell');
    }
  });

  it("lets the Conduit's drops fall where their rings spread, wherever the camera is", () => {
    const { ambient } = NEAK_PEAN_AIR.conduit;
    const [drops, rings] = ['trickle', 'puddleRings'].map((one) =>
      ambient.find(({ kind }) => kind === one),
    );

    for (const cameraX of [0, 139, 480]) {
      for (const { x, index } of emitterSpots(drops, cameraX)) {
        expect(x).toBe(rings.spots[index].x - cameraX);
      }
    }
  });

  it("pours the Conduit's curtain on the beat its wind strikes with", () => {
    const { period, warn, gust } = THE_CONDUIT.wind;
    const tickOf = (name) => CURTAIN_BEAT.indexOf(name) * CURTAIN.period;

    expect(CURTAIN_BEAT.length * CURTAIN.period).toBe(period);
    expect(tickOf('conduit-burst')).toBe(period - gust);
    expect(tickOf('conduit-swell-0')).toBe(period - gust - warn);
  });
});
