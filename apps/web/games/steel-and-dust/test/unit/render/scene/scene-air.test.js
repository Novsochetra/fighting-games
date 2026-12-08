import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../../src/render/painter.js';
import { drawSceneAir } from '../../../../src/render/scene/scene-air.js';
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
