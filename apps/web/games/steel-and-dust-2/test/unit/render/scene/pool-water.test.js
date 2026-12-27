import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { PAINTED_THEMES } from '../../../../src/art/painted-themes/index.js';
import { VIEW_WIDTH } from '../../../../src/config.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { POOL_LEVEL } from '../../../../src/data/missions/moats.js';
import { drawPools } from '../../../../src/render/scene/pool-water.js';

const THEME = 'poolTest';

function recorder() {
  const rects = [];
  const painter = {
    color: null,

    use(color) {
      this.color = color;

      return this;
    },

    alpha() {
      return this;
    },

    rect(x, y, width, height) {
      rects.push([this.color, x, y, width, height]);

      return this;
    },
  };

  return { painter, rects };
}

const bodies = (rects) => rects.filter(([color]) => color === 'jade');

describe("a moat's seen water", () => {
  beforeEach(() => {
    PAINTED_THEMES[THEME] = { pool: { body: 'jade', line: 'pale', glint: 'white' } };
  });
  afterEach(() => {
    delete PAINTED_THEMES[THEME];
  });

  it('lies in its pools from its level to the screen foot, with a pale line on top', () => {
    const { painter, rects } = recorder();
    const water = [
      { from: 100, to: 132, level: POOL_LEVEL, pool: true },
      { from: 200, to: 240, level: 300 },
    ];
    drawPools(painter, { water, theme: THEME, cameraX: 0, tick: 0 });

    expect(bodies(rects)).toEqual([['jade', 100, POOL_LEVEL, 32, 216]]);
    expect(rects).toContainEqual(['pale', 100, POOL_LEVEL, 32, 1]);
  });

  it('darkens in steps toward the viewer where its colours name a fade', () => {
    PAINTED_THEMES[THEME].pool.fade = ['mist', 'reed'];
    const { painter, rects } = recorder();
    const water = [{ from: 100, to: 132, level: POOL_LEVEL, pool: true }];
    drawPools(painter, { water, theme: THEME, cameraX: 0, tick: 0 });

    expect(rects.slice(0, 3)).toEqual([
      ['mist', 100, POOL_LEVEL, 32, 3],
      ['reed', 100, POOL_LEVEL + 3, 32, 3],
      ['jade', 100, POOL_LEVEL + 6, 32, 210],
    ]);
  });

  it('runs along the shallows, and draws a pool inside them only once', () => {
    const { painter, rects } = recorder();
    const water = [{ from: 140, to: 160, level: POOL_LEVEL, pool: true }];
    drawPools(painter, {
      water,
      shallows: [{ from: 120, to: 300 }],
      theme: THEME,
      cameraX: 0,
      tick: 0,
    });

    expect(bodies(rects)).toEqual([['jade', 120, POOL_LEVEL, 180, 216]]);
  });

  it('has a line in lengths, none past its end, where it is a little standing water', () => {
    const { painter, rects } = recorder();
    const lake = { shallows: [{ from: 100, to: 184, dashed: true }], theme: THEME, cameraX: 0 };
    drawPools(painter, { ...lake, tick: 0 });

    const lengths = rects.filter(([color, , , width]) => color === 'pale' && width < 84);
    const gaps = lengths.slice(1).map(([, x], turn) => x - lengths[turn][1] - lengths[turn][3]);
    expect(lengths.length).toBeGreaterThan(5);
    expect(Math.min(...gaps)).toBeGreaterThan(0);
    expect(Math.max(...lengths.map(([, x, , width]) => x + width))).toBeLessThanOrEqual(184);
  });

  it('is left out of sight and on a road with no pool colours', () => {
    const far = recorder();
    drawPools(far.painter, {
      shallows: [{ from: 900, to: 1000 }],
      theme: THEME,
      cameraX: 0,
      tick: 0,
    });
    const plain = recorder();
    drawPools(plain.painter, {
      shallows: [{ from: 0, to: 100 }],
      theme: 'pineRidge',
      cameraX: 0,
      tick: 0,
    });

    expect([...far.rects, ...plain.rects]).toEqual([]);
  });
});

describe('the water of a zone with colours of its own', () => {
  const { pools } = PAINTED_THEMES.preahKhan;
  const galleries = MISSIONS.find(({ theme }) => theme === 'preahKhan').shallows;
  const colorsAt = (cameraX) => {
    const { painter, rects } = recorder();
    drawPools(painter, { shallows: galleries, theme: 'preahKhan', cameraX, tick: 0 });

    return new Set(rects.map(([color]) => color));
  };

  it('is drawn in them, its body, its strokes and its lapping edge', () => {
    const seen = colorsAt(5323);

    const { body, strokes, line, fade, lap } = pools.hall;

    expect(seen).toEqual(new Set([body, ...strokes, line, ...fade, ...lap]));
  });

  it("is the moat's own where the scene of the moat begins", () => {
    const [{ to }] = galleries;
    const seen = colorsAt(to - VIEW_WIDTH);

    const { body, strokes, line, fade } = pools.moat;

    expect(seen).toEqual(new Set([body, ...strokes, line, ...fade]));
  });
});
