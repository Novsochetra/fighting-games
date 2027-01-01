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
function washes(game, backdrop = BACKDROP) {
  const { context, log } = createRecordingContext({ width: 384, height: 216 });
  drawZoneGrade(createPainter(context), { game, mission: MISSION, backdrop, cameraX: 0 });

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

  it('clears as a boss who yields bows, where it says so, though he stays on the road as stone', () => {
    const clears = { ...GRADE, phaseTwo: { ...GRADE.phaseTwo, clearsAtBow: true } };
    const washesOf = (game) =>
      washes(game, { zoneScenes: { byName: { edge: { grade: clears } } } });
    const game = bossGame(40);
    washesOf(game);
    game.tickCount = 200;
    game.boss.yielding = { phase: 'bow', time: 0 };
    expect(washesOf(game)).toEqual({ crimson: 0.4 });

    game.boss.yielding.time = 30;
    expect(washesOf(game).crimson).toBeCloseTo(0.2);

    for (const phase of ['walk', 'stone', 'rest']) {
      game.boss.yielding = { phase, time: 0 };
      expect(washesOf(game), phase).toEqual({ navy: 0.2 });
      expect(washes(game), phase).toEqual({ crimson: 0.4 });
    }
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

  function sunLog(sun, more) {
    const backdrop = { zoneScenes: { byName: { edge: { grade: { sun, ...more } } } } };
    const { context, log } = createRecordingContext({ width: 384, height: 216 });
    drawZoneGrade(createPainter(context), {
      game: bossGame(100),
      mission: MISSION,
      backdrop,
      cameraX: 0,
    });

    return log;
  }

  // the columns the sun's glow is laid in, strongest first
  const sunColumns = (sun) =>
    sunLog(sun)
      .filter((call) => call.startsWith('fillRect('))
      .map((call) => Number(call.slice(9).split(',')[0]));

  it("glows along the screen's right edge, or its left for a sun on the left", () => {
    const right = sunColumns(['gold', 0.1]);
    const left = sunColumns(['gold', 0.1, 'left']);

    expect(right[0]).toBe(384 - 12);
    expect(left[0]).toBe(0);
    expect(Math.max(...left)).toBeLessThan(192);
  });

  it('falls off round, in one wash with no steps, where a grade asks for it', () => {
    const log = sunLog(['gold', 0.1, 'left', 'round']);

    expect(log.filter((call) => call.startsWith('fillRect('))).toHaveLength(1);
    expect(log.some((call) => call.startsWith('createRadialGradient(0,95,0,0,95,'))).toBe(true);
  });

  it('is round about the row the sun stands on where a grade names one', () => {
    const log = sunLog(['gold', 0.1], { sunAt: 60 });

    expect(log.filter((call) => call.startsWith('fillRect('))).toEqual(['fillRect(164,0,220,216)']);
    expect(log.some((call) => call.startsWith('createRadialGradient(384,60,0,384,60'))).toBe(true);
  });
});

describe('a zone grade handing over to the next', () => {
  const TWO = {
    theme: THEME,
    length: 1600,
    zones: [
      { left: 0, right: 768, scene: 'dusk' },
      { left: 1068, right: 1452, scene: 'night' },
    ],
  };
  const backdrop = (fadeOver) => ({
    zoneScenes: {
      byName: {
        dusk: { grade: { multiply: ['dusk', 0.2], ...(fadeOver && { fadeOver }) } },
        night: { grade: { multiply: ['blood', 0.2] } },
      },
    },
  });

  beforeEach(() => {
    PAINTED_THEMES[THEME] = { grade: { dusk: 'navy', blood: 'crimson' } };
  });

  afterEach(() => {
    delete PAINTED_THEMES[THEME];
  });

  function nightShare(fadeOver, cameraX) {
    const { context, log } = createRecordingContext({ width: 384, height: 216 });
    const game = { fighters: [], tickCount: 0, stage: { zoneIndex: 0 } };

    drawZoneGrade(createPainter(context), {
      game,
      mission: TWO,
      backdrop: backdrop(fadeOver),
      cameraX,
    });

    const index = log.indexOf('fillStyle=crimson');

    return index < 0 ? 0 : alphaBefore(log, index) / 0.2;
  }

  it('fades the next in over its last half screen, or over as long as it says', () => {
    // the dusk's scene ends halfway between the zones, at 918; the screen's middle 192 short of it
    const camera = 918 - 192 - 192;

    expect(nightShare(undefined, camera)).toBe(0);
    expect(nightShare(384, camera)).toBeCloseTo(0.5);
  });
});

describe('a zone grade that cools as it hands over', () => {
  beforeEach(() => {
    PAINTED_THEMES[THEME] = { grade: { dusk: 'navy', blood: 'crimson', cool: 'teal' } };
  });

  afterEach(() => {
    delete PAINTED_THEMES[THEME];
  });

  it('lays its own wash over the picture by the share already handed over', () => {
    const mission = {
      theme: THEME,
      length: 1600,
      zones: [
        { left: 0, right: 768, scene: 'dusk' },
        { left: 1068, right: 1452, scene: 'night' },
      ],
    };
    const backdrop = {
      zoneScenes: {
        byName: {
          dusk: { grade: { multiply: ['dusk', 0.2], fadeOver: 384, fadeTint: ['cool', 0.4] } },
          night: { grade: { multiply: ['blood', 0.2] } },
        },
      },
    };
    const { context, log } = createRecordingContext({ width: 384, height: 216 });
    const game = { fighters: [], tickCount: 0, stage: { zoneIndex: 0 } };

    drawZoneGrade(createPainter(context), { game, mission, backdrop, cameraX: 918 - 192 - 192 });

    const index = log.indexOf('fillStyle=teal');

    expect(alphaBefore(log, index)).toBeCloseTo(0.2);
  });
});

describe('a zone grade giving way to the morning once its boss is down', () => {
  const daybreak = { grade: { multiply: ['day', 0.1], lift: ['bright', 0.2] }, fade: 100 };
  const backdrop = {
    zoneScenes: { byName: { edge: { grade: { multiply: ['dusk', 0.2] }, daybreak } } },
  };

  beforeEach(() => {
    PAINTED_THEMES[THEME] = { grade: { dusk: 'navy', day: 'gold', bright: 'white' } };
  });

  afterEach(() => {
    delete PAINTED_THEMES[THEME];
  });

  function drawnAt(game, tickCount) {
    game.tickCount = tickCount;
    const { context, log } = createRecordingContext({ width: 384, height: 216 });
    drawZoneGrade(createPainter(context), { game, mission: MISSION, backdrop, cameraX: 0 });

    return log;
  }

  const strength = (log, color) => alphaBefore(log, log.indexOf(`fillStyle=${color}`));

  it("weighs the zone's grade by what is left of the night and the day's by the share come", () => {
    const game = { ...bossGame(100), lootTime: 1, clearTime: 0 };
    drawnAt(game, 0);

    const log = drawnAt(game, 50);

    expect(strength(log, 'navy')).toBeCloseTo(0.1);
    expect(strength(log, 'gold')).toBeCloseTo(0.05);
    expect(strength(log, 'white')).toBeCloseTo(0.1);
  });

  it('keeps its own grade whole under a morning that brings none', () => {
    const game = { ...bossGame(100), lootTime: 1, clearTime: 0, tickCount: 0 };
    const plain = { grade: { multiply: ['dusk', 0.2] }, daybreak: { fade: 100 } };
    const noGrade = { zoneScenes: { byName: { edge: plain } } };
    washes(game, noGrade);
    game.tickCount = 50;

    expect(washes(game, noGrade)).toEqual({ navy: 0.2 });
  });

  it("lifts the shadows with the day's light laid on as a screen", () => {
    const game = { ...bossGame(100), lootTime: 1, clearTime: 0 };
    drawnAt(game, 0);

    const log = drawnAt(game, 100);
    const lift = log.indexOf('fillStyle=white');

    expect(
      log.slice(0, lift).findLast((call) => call.startsWith('globalCompositeOperation=')),
    ).toBe('globalCompositeOperation=screen');
    expect(log.includes('fillStyle=navy')).toBe(false);
  });

  it('goes back to its own once a pair rests, though both stay on the road', () => {
    const game = bossGame(40);
    washes(game);
    game.tickCount = 200;
    Object.assign(game.boss, { hp: 0, state: 'ko', resting: { step: 'sit' } });
    expect(washes(game)).toEqual({ navy: 0.2 });
  });
});
