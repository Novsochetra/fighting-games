import { describe, expect, it } from 'vitest';
import { CLEAR_WATER_COLORS } from '../../../../src/art/clear-water-colors.js';
import { drawAmbient } from '../../../../src/render/scene/ambient/index.js';
import { foamPiece, spoutFrame } from '../../../../src/render/scene/ambient/np-refill.js';
import {
  filledShare,
  floorsUnder,
  openSpans,
  settledShare,
} from '../../../../src/render/scene/ambient/np-refill-water.js';
import { pictureRecorder, picturesOf } from '../../../support/picture-recorder.js';

const STEPS = [
  [48, 88],
  [208, 184],
  [240, 168],
  [300, 120],
];
// a bed at the row 184 from 48 to 208, a step of 16 beside it and then a wall
const heights = STEPS.flatMap(([to, row], i) => Array(to - (STEPS[i - 1]?.[0] ?? 0)).fill(row));
const pool = (level) => ({
  basin: true,
  from: 48,
  to: 256,
  bed: 184,
  target: 144,
  level,
  joined: { before: false, after: false },
});
const terrainAt = (level) => ({ heights, water: [], platforms: [], floods: [pool(level)] });

const one = (name) => ({ frames: [name], period: 4 });
const effect = {
  kind: 'npRefill',
  pool: 100,
  mouth: [90, 138],
  lands: 124,
  spout: ['thread', 'swollen', 'flood', 'ending'],
  burst: one('burst'),
};

// `ages` are the ticks it is drawn on, the last of them answered
function drawnAt(level, ages = [0]) {
  const game = { terrain: terrainAt(level) };

  return ages.map((tick) => drawnOn(game, tick)).at(-1);
}

function drawnOn(game, tick) {
  const { painter, drawn } = pictureRecorder();
  const fills = [];
  painter.context.fillRect = (x, y, width, height) =>
    fills.push({
      color: painter.context.fillStyle,
      alpha: painter.context.globalAlpha,
      x,
      y,
      width,
      height,
    });
  const spouts = Object.fromEntries(effect.spout.map((name) => [name, [46, 47]]));
  const sprites = picturesOf({ ...spouts, burst: [72, 34] });
  drawAmbient(painter, { effects: [effect], tick, cameraX: 0, sprites, game });

  return { drawn, fills };
}

describe('how far a pool has come back', () => {
  it('is nothing while it is dry, and its share of the way once it rises', () => {
    expect(filledShare(pool(184))).toBeNull();
    expect(filledShare(pool(174))).toBe(0.25);
    expect(filledShare(pool(144))).toBe(1);
  });

  it('has its silt settle on the way, with none left as it stands full', () => {
    expect(settledShare(0.1)).toBe(0);
    expect(settledShare(0.6)).toBeCloseTo(0.5);
    expect(settledShare(1)).toBe(1);
  });
});

describe('where the water of a pool that comes back lies', () => {
  it('is between its walls, and over a step only once it stands higher', () => {
    expect(openSpans(terrainAt(176), pool(176), 176)).toEqual([{ from: 48, to: 208 }]);
    expect(openSpans(terrainAt(150), pool(150), 150)).toEqual([{ from: 48, to: 240 }]);
  });

  it('reaches down to the floor under each part of it', () => {
    expect(floorsUnder(terrainAt(150), [{ from: 48, to: 240 }])).toEqual([
      { from: 48, to: 208, foot: 184 },
      { from: 208, to: 240, foot: 168 },
    ]);
  });
});

describe('the foam on a pool that comes back', () => {
  const span = { from: 48, to: 208 };
  const pieces = (share) =>
    Array.from({ length: 12 }, (_, i) =>
      Array.from({ length: 80 }, (__, tick) => foamPiece(i, { tick, span, share })),
    )
      .flat()
      .filter(Boolean);

  it('is in pieces no wider than five, none of them over a wall', () => {
    for (const { x, wide } of pieces(0.5)) {
      expect(wide).toBeLessThanOrEqual(5);
      expect(x).toBeGreaterThanOrEqual(span.from);
      expect(x + wide).toBeLessThanOrEqual(span.to);
    }
  });

  it('thins out once the pool is full', () => {
    expect(pieces(1).length).toBeLessThan(pieces(0.5).length / 3);
  });
});

describe('the spout a pool comes back by', () => {
  const RISING = 0.2;
  const shownOver = (ticks) => new Set(ticks.map((age) => spoutFrame(age, RISING)));

  it('swells from a thread to a flood', () => {
    expect([0, 30].map((age) => spoutFrame(age, RISING))).toEqual([0, 1]);
    expect(shownOver(Array.from({ length: 60 }, (_, i) => 60 + i))).toEqual(new Set([1, 2]));
  });

  it('dies down in the end even while the water is held back for a hero', () => {
    expect(spoutFrame(320, RISING)).toBe(3);
    expect(spoutFrame(400, RISING)).toBeNull();
  });

  it('dies down sooner where the pool fills', () => {
    expect(spoutFrame(100, 0.5)).toBe(3);
    expect(spoutFrame(100, 0.7)).toBeNull();
  });
});

describe('a pool that comes back out of its holy mouth', () => {
  it('shows nothing while it is dry', () => {
    expect(drawnAt(184)).toEqual({ drawn: [], fills: [] });
  });

  it('gushes at first, brown with the silt it stirs up', () => {
    const { drawn, fills } = drawnAt(176, [0, 60]);
    expect(new Set(drawn.map(({ name }) => name))).toEqual(new Set(['flood', 'burst']));
    expect(new Set(fills.map(({ color }) => color))).toEqual(new Set([CLEAR_WATER_COLORS.silt]));
  });

  it('has only its foam left once the spout has given out', () => {
    expect(drawnAt(176, [0, 400]).drawn).toEqual([]);
  });

  it('has cleared to jade as it stands full, with no gush any more', () => {
    const { drawn, fills } = drawnAt(144);
    expect(drawn).toEqual([]);
    expect(fills.map(({ color }) => color)).not.toContain(CLEAR_WATER_COLORS.silt);
  });

  it('takes on the more jade the deeper it is, and never as much as hides what lies in it', () => {
    const { fills } = drawnAt(144);
    const rows = fills.filter(({ x }) => x === 48);

    expect(rows[0]).toMatchObject({ y: 144, width: 160 });
    expect(rows.reduce((sum, { height }) => sum + height, 0)).toBe(40);
    expect(rows.map(({ alpha }) => alpha)).toEqual(
      rows.map(({ alpha }) => alpha).toSorted((lighter, darker) => lighter - darker),
    );
    expect(rows.at(-1).alpha).toBeLessThan(0.5);
  });
});
