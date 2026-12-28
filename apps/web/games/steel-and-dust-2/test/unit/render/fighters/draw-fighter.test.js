import { describe, expect, it } from 'vitest';
import { BODY_ART } from '../../../../src/art/weapon-art.js';
import { ENEMY_SPRITES } from '../../../../src/data/enemies/enemy-sprites.js';
import { YIELDING } from '../../../../src/data/wall-soldiers.js';
import { drawFighter } from '../../../../src/render/fighters/draw-fighter.js';
import { loadEnemySprites } from '../../../../src/render/fighters/enemy-sheets.js';
import { createFighter } from '../../../../src/sim/fighters/create-fighter.js';
import { FakeImage } from '../../../support/fake-image.js';
import { drawnRects, recordingPainter } from '../fx/fx-recorder.js';

const ROAD = 184;
const enemySheets = loadEnemySprites({
  createImage: () => new FakeImage(),
  createCanvas: null,
  baseUrl: '',
});

const pictureOf = (kind) => ENEMY_SPRITES[kind].file.split('/').at(-1);

function drawn(kind, fields = {}) {
  const { painter, log } = recordingPainter();
  const fighter = { ...createFighter('enemy', kind, 200, ROAD), joints: {}, ...fields };
  drawFighter(painter, { fighter, sheet: null, enemySheets, tickCount: 0, floor: ROAD });

  return {
    isSeen: log.some((call) => call.startsWith(`drawImage(img(${pictureOf(kind)})`)),
    shadows: drawnRects(log).filter(({ color }) => color === BODY_ART.shadow),
  };
}

describe('a boss who is beaten', () => {
  const ticks = Array.from({ length: 40 }, (_, i) => 31 + i);
  const seenAt = (kind, fields) =>
    ticks.filter((stateTime) => drawn(kind, { state: 'ko', stateTime, ...fields }).isSeen);

  it('blinks out where he fell, but not one who yields or goes home', () => {
    const blinking = seenAt('khan');
    expect(blinking.length).toBeGreaterThan(0);
    expect(blinking.length).toBeLessThan(ticks.length);

    expect(seenAt('yeak')).toEqual(blinking);
    expect(seenAt('yeak', { yielding: { phase: 'bow', time: 40, sunk: 0 } })).toEqual(ticks);
    expect(seenAt('singha', { resting: { step: 'shake', time: 40 } })).toEqual(ticks);
    expect(seenAt('stonespear', { goingHome: { parts: YIELDING, time: 20 } })).toEqual(ticks);
  });
});

describe('a hero gone in the middle of his ultimate', () => {
  it('is not drawn, nor his shadow', () => {
    expect(drawn('khan', { vanished: false }).isSeen).toBe(true);
    expect(drawn('khan', { vanished: true })).toEqual({ isSeen: false, shadows: [] });
  });
});

describe("a boss's shadow", () => {
  it('lies on the road under one who stands on it', () => {
    const [shadow, ...more] = drawn('khan').shadows;

    expect(more).toEqual([]);
    expect(shadow.y).toBe(ROAD);
    expect(Math.abs(shadow.x + shadow.width / 2 - 200)).toBeLessThanOrEqual(1);
  });

  it('is not on the road beside which one wades', () => {
    expect(drawn('yeak')).toEqual({ isSeen: true, shadows: [] });
  });
});
