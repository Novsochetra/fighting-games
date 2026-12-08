import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../../src/render/painter.js';
import { airOnRide, drawSceneAir, zonesHaveAir } from '../../../../src/render/scene/scene-air.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';
import { ALL_COLORS } from '../ambient/ambient-recorder.js';

const fireflies = { kind: 'fireflies', plane: 'front', count: 12, drift: 1, top: 90, bottom: 190 };
const MISSION = {
  length: 1200,
  zones: [{ left: 300, right: 1068, scene: 'court', boss: 'neakta' }],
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
