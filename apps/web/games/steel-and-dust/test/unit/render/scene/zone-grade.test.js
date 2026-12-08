import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { PAINTED_THEMES } from '../../../../src/art/painted-themes/index.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawZoneGrade } from '../../../../src/render/scene/zone-grade.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const THEME = 'gradeTest';
const GRADE = { multiply: ['dusk', 0.2], phaseTwo: { multiply: ['blood', 0.4] } };
const MISSION = {
  theme: THEME,
  length: 768,
  zones: [{ left: 0, right: 768, scene: 'edge' }],
};
const BACKDROP = { zoneScenes: { byName: { edge: { grade: GRADE } } } };

function bossGame(hp) {
  const boss = { kind: 'djinn', hp, maxHp: 100 };

  return { boss, fighters: [boss], tickCount: 0, stage: { zoneIndex: 0 } };
}

// how strongly each grade colour lies over the picture
function washes(game) {
  const { context, log } = createRecordingContext({ width: 384, height: 216 });
  drawZoneGrade(createPainter(context), { game, mission: MISSION, backdrop: BACKDROP, cameraX: 0 });

  return Object.fromEntries(
    log
      .map((call, index) => [call, index])
      .filter(([call]) => call.startsWith('fillStyle='))
      .map(([call, index]) => [call.slice('fillStyle='.length), alphaBefore(log, index)]),
  );
}

const alphaBefore = (log, index) =>
  Number(
    log
      .slice(0, index)
      .findLast((call) => call.startsWith('globalAlpha='))
      .slice('globalAlpha='.length),
  );

describe('a zone grade that turns with its boss', () => {
  beforeEach(() => {
    PAINTED_THEMES[THEME] = { grade: { dusk: 'navy', blood: 'crimson' } };
  });

  afterEach(() => {
    delete PAINTED_THEMES[THEME];
  });

  it('keeps its own grade while the boss is above its phase-two share of health', () => {
    expect(washes(bossGame(80))).toEqual({ navy: 0.2 });
  });

  it('fades its phase-two grade in over a second once the boss turns', () => {
    const game = bossGame(40);
    washes(game);

    game.tickCount = 30;
    const halfway = washes(game);

    expect(halfway.navy).toBeCloseTo(0.1);
    expect(halfway.crimson).toBeCloseTo(0.2);

    game.tickCount = 90;
    expect(washes(game)).toEqual({ crimson: 0.4 });
  });

  it('goes back to its own grade with no boss on the road', () => {
    const game = bossGame(40);
    game.fighters = [];

    expect(washes(game)).toEqual({ navy: 0.2 });
  });
});

describe("a zone grade's sun", () => {
  beforeEach(() => {
    PAINTED_THEMES[THEME] = { grade: { dusk: 'navy', gold: 'gold' } };
  });

  afterEach(() => {
    delete PAINTED_THEMES[THEME];
  });

  // the columns the sun's glow is laid in, strongest first
  function sunColumns(sun) {
    const backdrop = { zoneScenes: { byName: { edge: { grade: { sun } } } } };
    const { context, log } = createRecordingContext({ width: 384, height: 216 });
    drawZoneGrade(createPainter(context), {
      game: bossGame(100),
      mission: MISSION,
      backdrop,
      cameraX: 0,
    });

    return log
      .filter((call) => call.startsWith('fillRect('))
      .map((call) => Number(call.slice(9).split(',')[0]));
  }

  it("glows along the screen's right edge, or its left for a sun on the left", () => {
    const right = sunColumns(['gold', 0.1]);
    const left = sunColumns(['gold', 0.1, 'left']);

    expect(right[0]).toBe(384 - 12);
    expect(left[0]).toBe(0);
    expect(Math.max(...left)).toBeLessThan(192);
  });
});
