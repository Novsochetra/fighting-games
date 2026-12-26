import { describe, expect, it } from 'vitest';
import { ISLAND_SCENE } from '../../../../src/data/backdrops/neak-pean-scene-island.js';
import {
  airUnderLight,
  drawLayerTones,
  tonesOf,
} from '../../../../src/render/scene/robbed-light.js';
import { loadZoneScenes, zoneScenePieces } from '../../../../src/render/scene/zone-scenes.js';
import { readPngAlpha } from '../../../support/png-alpha.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const fightIn = (phase, time = 1) => ({
  boss: { def: { inPools: true }, surfacing: 0, ...(phase && { yielding: { phase, time } }) },
});
const FIGHT = fightIn(null);
const FREED = fightIn('rest');
const COMING_BACK = fightIn('falseNagaFrees', 23);

const robbed = { name: 'temple-robbed', ready: true, image: { recordingId: () => 'robbed' } };
const temple = { name: 'temple', ready: true, image: { recordingId: () => 'gold' }, robbed };

describe('a picture with a second palette', () => {
  it('is drawn once, in the one or the other, while the light does not change', () => {
    expect(tonesOf(temple, FREED)).toEqual([{ piece: temple, alpha: 1 }]);
    expect(tonesOf(temple, FIGHT)).toEqual([{ piece: robbed, alpha: 1 }]);
    expect(tonesOf(temple, undefined)).toEqual([{ piece: temple, alpha: 1 }]);
  });

  it('is laid over itself while the light comes back', () => {
    expect(tonesOf(temple, COMING_BACK)).toEqual([
      { piece: temple, alpha: 1 },
      { piece: robbed, alpha: 0.5 },
    ]);
  });

  it('keeps its gold until the other has loaded', () => {
    const waiting = { ...temple, robbed: { ...robbed, ready: false } };

    expect(tonesOf(waiting, FIGHT)).toEqual([{ piece: waiting, alpha: 1 }]);
  });

  it('is laid at its share, and what follows it is drawn as before', () => {
    const { context, log } = createRecordingContext({ width: 384, height: 216 });
    context.globalAlpha = 0.5;
    drawLayerTones(context, temple, { x: 0, y: 0, tick: 0, game: COMING_BACK });

    expect(log.filter((call) => call.startsWith('drawImage')).length).toBe(2);
    expect(context.globalAlpha).toBe(0.5);
  });
});

describe('the air under the robbed light', () => {
  const lamp = { kind: 'loops', underLight: 'gold', loops: [{ x: 1, alpha: 0.5 }] };
  const lapping = { kind: 'loops', underLight: 'robbed', loops: [{ x: 2 }] };
  const birds = { kind: 'birds' };
  const air = [lamp, lapping, birds];

  it('has the loops of the light that is there', () => {
    expect(airUnderLight(air, FREED)).toEqual([lamp, birds]);
    expect(airUnderLight(air, FIGHT)).toEqual([lapping, birds]);
  });

  it('has both by their share as one turns into the other', () => {
    const [first, second] = airUnderLight(air, COMING_BACK);

    expect(first.loops).toEqual([{ x: 1, alpha: 0.25 }]);
    expect(second.loops).toEqual([{ x: 2, alpha: 0.5 }]);
  });
});

describe('the island', () => {
  const loadedNames = (scene) => {
    const loaders = { createImage: () => ({}), createCanvas: () => null, baseUrl: '' };
    const scenes = loadZoneScenes(loaders, { folder: 'isle', scenes: { island: scene } });

    return zoneScenePieces(scenes).map(({ name }) => name);
  };

  it('has a robbed picture for its sky and each of its layers, waited for with them', () => {
    const { plate, layers } = ISLAND_SCENE;
    const names = loadedNames(ISLAND_SCENE);

    for (const { name, robbed: other } of [plate, ...layers]) {
      expect(other).toBe(`${name}-robbed`);
      expect(names).toContain(other);
    }
  });

  // built from the finished picture (np_zone_island_robbed.py): one that is built again and this left as
  // it was would show two of everything as the light comes back
  it.each(['island-temple', 'island-far', 'island-cloudbank', 'island-clouds'])(
    'has %s pixel for pixel where it was',
    (name) => {
      const folder = new URL('../../../../assets/backdrops/neak-pean/', import.meta.url);
      const [gold, other] = ['', '-robbed'].map((end) =>
        readPngAlpha(new URL(`${name}${end}.png`, folder)),
      );
      expect([other.width, other.height]).toEqual([gold.width, gold.height]);

      let apart = 0;
      for (let y = 0; y < gold.height; y++) {
        for (let x = 0; x < gold.width; x++) {
          apart += gold.alpha(x, y) === other.alpha(x, y) ? 0 : 1;
        }
      }

      expect(apart).toBe(0);
    },
  );
});
