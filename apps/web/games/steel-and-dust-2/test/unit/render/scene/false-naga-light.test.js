import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { PAINTED_THEMES } from '../../../../src/art/painted-themes/index.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawSceneAir } from '../../../../src/render/scene/scene-air.js';
import { drawZoneGrade } from '../../../../src/render/scene/zone-grade.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';
import { ALL_COLORS } from '../ambient/ambient-recorder.js';

const THEME = 'islandLight';
const flies = { kind: 'fireflies', plane: 'back', count: 12, drift: 1, top: 90, bottom: 190 };
const GRADE = { multiply: ['noon', 0.1], phaseTwo: { multiply: ['gold', 0.2] } };
const mission = {
  theme: THEME,
  length: 768,
  zones: [{ left: 0, right: 768, scene: 'island', boss: 'falseNaga' }],
};
const byName = { island: { grade: GRADE, ambient: [], afterBoss: [flies] } };
const backdrop = { zoneScenes: { byName } };

const beatenIn = (phase) => {
  const boss = { kind: 'falseNaga', def: { inPools: true }, hp: 0, maxHp: 264, state: 'ko' };
  Object.assign(boss, { yielding: { phase, time: 1 } });

  return { boss, fighters: [boss], tickCount: 0, lootTime: 1, stage: { zoneIndex: 0 } };
};

function drawnLater(game) {
  const { context, log } = createRecordingContext({ width: 384, height: 216 });
  const painter = createPainter(context);
  drawZoneGrade(painter, { game, mission, backdrop, cameraX: 0 });
  log.length = 0;

  game.tickCount = 90;
  drawZoneGrade(painter, { game, mission, backdrop, cameraX: 0 });
  const isGolden = log.some((call) => call === 'fillStyle=khaki');
  log.length = 0;

  drawSceneAir(painter, {
    scene: { mission, backdrop, cameraX: 0, game },
    colors: ALL_COLORS,
    plane: 'back',
  });

  return { isGolden, hasAir: log.some((call) => call.startsWith('fillRect(')) };
}

describe('the golden light of the island', () => {
  beforeEach(() => {
    PAINTED_THEMES[THEME] = { grade: { noon: 'white', gold: 'khaki' } };
  });

  afterEach(() => {
    delete PAINTED_THEMES[THEME];
  });

  it('is held back with the healing water while the False Naga breaks', () => {
    for (const phase of ['falseNagaJolts', 'falseNagaLies', 'falseNagaSlides']) {
      expect(drawnLater(beatenIn(phase)), phase).toEqual({ isGolden: false, hasAir: false });
    }
  });

  it('comes with the water once it is free, and stays', () => {
    for (const phase of ['falseNagaFrees', 'rest']) {
      expect(drawnLater(beatenIn(phase)), phase).toEqual({ isGolden: true, hasAir: true });
    }
  });
});
