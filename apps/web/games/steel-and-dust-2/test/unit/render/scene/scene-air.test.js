import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../../src/render/painter.js';
import { airOnRide, drawSceneAir, zonesHaveAir } from '../../../../src/render/scene/scene-air.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';
import { ALL_COLORS } from '../ambient/ambient-recorder.js';

const fireflies = { kind: 'fireflies', plane: 'front', count: 12, drift: 1, top: 90, bottom: 190 };
const MISSION = {
  length: 1200,
  zones: [{ left: 300, right: 1068, scene: 'court', boss: 'guardian' }],
};
const backdrop = { zoneScenes: { byName: { court: { ambient: [], afterBoss: [fireflies] } } } };

function rectsDrawn(game) {
  const { context, log } = createRecordingContext(null);
  const scene = { mission: MISSION, backdrop, cameraX: 400, game };
  drawSceneAir(createPainter(context), { scene, colors: ALL_COLORS, plane: 'front' });

  return log.filter((entry) => entry.startsWith('fillRect(')).length;
}

describe("a zone's own air", () => {
  it('comes more alive once the zone boss is down', () => {
    expect(rectsDrawn({ tickCount: 120, lootTime: 0, clearTime: 0 })).toBe(0);
    expect(rectsDrawn({ tickCount: 120, lootTime: 1, clearTime: 0 })).toBeGreaterThan(0);
  });
});

describe("a zone's air as its boss turns", () => {
  const storm = { kind: 'fireflies', plane: 'front', count: 12, drift: 1, top: 90, bottom: 190 };
  const summit = {
    length: 1200,
    zones: [{ left: 300, right: 1068, scene: 'summit', boss: 'khan' }],
  };
  const turning = { zoneScenes: { byName: { summit: { ambient: [], phaseTwo: [storm] } } } };

  function stormDrawn(hp) {
    const boss = { kind: 'khan', hp, maxHp: 100, state: 'idle' };
    const { context, log } = createRecordingContext(null);
    const game = { tickCount: 120, lootTime: 0, clearTime: 0, boss };
    const scene = { mission: summit, backdrop: turning, cameraX: 400, game };
    drawSceneAir(createPainter(context), { scene, colors: ALL_COLORS, plane: 'front' });

    return log.filter((entry) => entry.startsWith('fillRect(')).length;
  }

  it('breaks into its phase-two air once he is under his kit share of health', () => {
    expect(stormDrawn(80)).toBe(0);
    expect(stormDrawn(40)).toBeGreaterThan(0);
  });
});

describe('air over the fronts', () => {
  it('is drawn only on a road where some zone has it, at any point of its fight', () => {
    const over = { ...fireflies, plane: 'over' };
    const turning = { zoneScenes: { byName: { court: { ambient: [], phaseTwo: [over] } } } };

    expect(zonesHaveAir(backdrop, 'over')).toBe(false);
    expect(zonesHaveAir(turning, 'over')).toBe(true);
    expect(zonesHaveAir({}, 'over')).toBe(false);
  });
});

describe("a zone's air under a ride's open sky", () => {
  it('leaves out what belongs to its ground while the heroes ride, and nothing otherwise', () => {
    const flames = { kind: 'flames', ride: false };
    const birds = { kind: 'birds' };

    expect(airOnRide([flames, birds], true)).toEqual([birds]);
    expect(airOnRide([flames, birds], false)).toEqual([flames, birds]);
  });
});

describe("a zone's air that has nothing to do with the light a boss holds", () => {
  // every zone of a road is asked in every frame, so on a phone each look at its air is felt
  it('is looked through for it once, however many frames are drawn', () => {
    let looks = 0;
    const birds = {
      ...fireflies,

      get underLight() {
        looks++;

        return undefined;
      },
    };

    const own = { zoneScenes: { byName: { court: { ambient: [birds] } } } };
    const game = { tickCount: 120, lootTime: 0, clearTime: 0 };
    const scene = { mission: MISSION, backdrop: own, cameraX: 400, game };

    const painter = createPainter(createRecordingContext(null).context);
    for (let frame = 0; frame < 5; frame++) {
      drawSceneAir(painter, { scene, colors: ALL_COLORS, plane: 'front' });
    }

    expect(looks).toBe(1);
  });
});

describe("a zone's own lights where its air gives way to the next one's", () => {
  const light = { name: 'halo', y: 60, alpha: 1, flicker: 0 };
  const lit = (more, x) => ({
    ...{ kind: 'lightSprites', plane: 'front', lit: true },
    lights: [{ ...light, x, ...more }],
  });
  const road = {
    theme: 'any',
    length: 1600,
    zones: [
      { left: 0, right: 600, scene: 'dusk' },
      { left: 900, right: 1500, scene: 'night' },
    ],
  };

  function alphasOf(effect, cameraX) {
    const drawn = [];
    const context = {
      ...{ canvas: null, save: () => {}, restore: () => {}, beginPath: () => {} },
      ...{ rect: () => {}, clip: () => {}, globalAlpha: 1 },
      drawImage: () => drawn.push([context.globalAlpha, context.globalCompositeOperation]),
    };
    const dusk = { ambient: [effect], airBlend: 160 };
    const fx = { halo: { ready: true, image: { width: 40, height: 40 } } };
    const own = { zoneScenes: { byName: { dusk, night: { ambient: [] } }, fx } };
    const game = { tickCount: 0, lootTime: 0, clearTime: 0 };
    const scene = { mission: road, backdrop: own, cameraX, game };
    drawSceneAir({ context }, { scene, colors: ALL_COLORS, plane: 'front' });

    return drawn;
  }

  it('are added onto the picture, one on a spot as strong as the air is there', () => {
    expect(alphasOf(lit({}, 500), 400)).toEqual([[1, 'lighter']]);
    expect(alphasOf(lit({}, 750), 600)[0][0]).toBeCloseTo(0.5, 5);
  });

  it("fade with the zone's plate where they stand on it", () => {
    const sun = lit({ parallax: 0 }, 300);

    expect(alphasOf(sun, 300)[0][0]).toBe(1);
    expect(alphasOf(sun, 462)[0][0]).toBeCloseTo(0.5, 5);
  });
});

describe("what stands on a zone's far scenery, the last to have any", () => {
  // the last scene ends on its own layers, and its cut has no end on the right
  const bird = {
    ...{ kind: 'perchedFlock', plane: 'back', withLayers: true, parallax: 1, shiftX: 0 },
    ...{ frames: ['bird'], rests: 1, wings: 0, birds: [{ x: 40, y: 60 }] },
    flight: { speed: 1, rise: 0 },
  };
  const road = {
    theme: 'any',
    length: 1600,
    zones: [
      { left: 0, right: 600, scene: 'dusk' },
      { left: 900, right: 1500, scene: 'night' },
    ],
  };

  it('is drawn, inside a clip the canvas can take', () => {
    const { context, log } = createRecordingContext(null);
    const fx = { bird: { ready: true, image: { width: 10, height: 10 } } };
    const byName = { dusk: { ambient: [], cutAt: 0 }, night: { ambient: [bird], layers: [{}] } };
    const scene = { mission: road, backdrop: { zoneScenes: { byName, fx } }, cameraX: 900 };
    const game = { tickCount: 0, lootTime: 0, clearTime: 0 };
    drawSceneAir(createPainter(context), {
      ...{ scene: { ...scene, game }, colors: ALL_COLORS, plane: 'back' },
    });
    const clips = log.filter((entry) => entry.startsWith('rect('));

    expect(clips.length).toBeGreaterThan(0);
    expect(clips.join()).not.toMatch(/Infinity|NaN/);
    expect(log.some((entry) => entry.startsWith('drawImage('))).toBe(true);
  });
});
