import { describe, expect, it } from 'vitest';
import { PAINTED_THEMES } from '../../../../src/art/painted-themes/index.js';
import { FALLING_BLOCK } from '../../../../src/data/falling-blocks.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { POOL_LEVEL } from '../../../../src/data/missions/moats.js';
import { createPainter } from '../../../../src/render/painter.js';
import { blockPicture } from '../../../../src/render/scene/block-art.js';
import {
  drawFallingBlocks,
  shadowOf,
  wallHoles,
} from '../../../../src/render/scene/falling-blocks.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const NAMES = {
  block: 'stone',
  shatter: 'stone-shatter',
  propStone: 'prop',
};

describe('the picture of a block the roots hold', () => {
  it('is the same stone while it falls and once it stays on the floor', () => {
    expect(blockPicture({ stays: true, state: 'falling' }, NAMES)).toBe('stone');
    expect(blockPicture({ stays: true, state: 'landed' }, NAMES)).toBe('stone');
  });

  it('keeps the light of the lamp it hung by for the first rows of its fall', () => {
    const names = {
      ...NAMES,
      blockLit: [
        [10, 'stone-lit'],
        [30, 'stone-dim'],
      ],
    };
    const fallen = (rows) =>
      blockPicture({ stays: true, ceiling: 40, y: 40 + FALLING_BLOCK.held + rows }, names);

    expect([0, 10, 11, 30, 31].map(fallen)).toEqual([
      ...['stone-lit', 'stone-lit', 'stone-dim', 'stone-dim'],
      'stone',
    ]);
  });

  it('is a plain one while it falls where the stone at rest has light painted on it', () => {
    const names = { ...NAMES, blockLit: [[Infinity, 'stone-plain']] };
    const fallen = (block) => blockPicture({ stays: true, ceiling: 40, y: 184, ...block }, names);

    expect(fallen({ state: 'falling' })).toBe('stone-plain');
    expect(fallen({ state: 'landed' })).toBe('stone');
  });

  it('is the shattering course for a block that does not stay', () => {
    expect(blockPicture({ stays: false, state: 'falling' }, NAMES)).toBe('stone-shatter');
  });

  it('is its own stone for one that names it', () => {
    const block = { stays: false, state: 'hanging', stone: 'long-stone' };

    expect(blockPicture(block, NAMES)).toBe('long-stone');
  });

  it("is the prop's own stone for one a prop held, falling and at rest", () => {
    expect(blockPicture({ propped: true, state: 'falling' }, NAMES)).toBe('prop');
    expect(blockPicture({ propped: true, state: 'rested' }, NAMES)).toBe('prop');
    expect(blockPicture({ propped: true, stays: true, state: 'landed' }, NAMES)).toBe('prop');
  });

  it("is a prop's own look where it has one", () => {
    expect(blockPicture({ propped: true, look: 'b', state: 'falling' }, NAMES)).toBe('prop-b');
  });
});

describe('the shadow at the foot of a block that has come down', () => {
  const block = { stays: true, x: 100, size: [24, 24] };

  it('stands out a little on both sides', () => {
    expect(shadowOf(block, {})).toEqual({ left: 86, width: 28 });
  });

  it('is no wider than the block on a road with a shade of its own for it', () => {
    expect(shadowOf(block, { closeShade: true })).toEqual({ left: 88, width: 24 });
  });
});

describe("a crane's crate at rest in a pool", () => {
  const water = PAINTED_THEMES.preahKhan.pool.body;
  const pool = {
    theme: 'preahKhan',
    zones: [{ left: 0, right: 960 }],
    shallows: [{ from: 200, to: 600 }],
  };
  const crate = { ready: true, image: { width: 24, height: 20, src: 'crate' } };
  const cranes = { fallingBlocks: { propStone: 'crate' }, tiles: { dress: { crate }, kits: {} } };

  function layersOf(block, { mission = pool, cameraX = 200, backdrop = cranes } = {}) {
    const { context, log } = createRecordingContext(null);
    const game = { tickCount: 0, fallingBlocks: [{ x: 300, y: 200, propped: true, ...block }] };
    drawFallingBlocks(createPainter(context), {
      ...{ game, backdrop, mission, cameraX },
    });

    return log;
  }

  it('has the water over its foot, laid after it, from the pool’s line down to its floor', () => {
    const log = layersOf({ state: 'rested', floor: 200 });
    const [stone, over] = [
      log.findIndex((call) => call.startsWith('drawImage(')),
      log.indexOf(`fillRect(288,${POOL_LEVEL},24,${200 - POOL_LEVEL})`),
    ];

    expect(stone).toBeGreaterThan(-1);
    expect(over).toBeGreaterThan(stone);
    expect(log).toContain(`fillStyle=${water}`);
  });

  it('has none while it falls, on dry stone, or beside the pool', () => {
    const dry = [
      { state: 'falling', floor: 200 },
      { state: 'rested', floor: 184 },
      { state: 'rested', floor: 200, x: 190 },
    ].map(layersOf);

    dry.forEach((log) => expect(log).not.toContain(`fillStyle=${water}`));
  });

  it('has the brown water of the galleries over its foot there, and no ruled line', () => {
    const { fade, lap } = PAINTED_THEMES.preahKhan.pools.hall;
    const mission = MISSIONS.find(({ theme }) => theme === 'preahKhan');
    const log = layersOf({ state: 'rested', floor: 200, x: 5333 }, { mission, cameraX: 5169 });

    expect(log).toContain(`fillStyle=${fade[0]}`);
    expect(lap.some((color) => log.includes(`fillStyle=${color}`))).toBe(true);
    expect(log).not.toContain(`fillRect(5321,${POOL_LEVEL},24,1)`);
    expect(log).not.toContain(`fillStyle=${water}`);
  });

  it('is seen in the water before it, once it is at rest there', () => {
    const shown = { ready: true, image: { width: 24, height: 9, recordingId: () => 'img(shown)' } };
    const backdrop = {
      fallingBlocks: { propStone: 'crate', propStoneShown: 'shown' },
      tiles: { dress: { crate, shown }, kits: {} },
    };
    const inTheWater = `drawImage(img(shown),288,${POOL_LEVEL + 1})`;

    expect(layersOf({ state: 'rested', floor: 200 }, { backdrop })).toContain(inTheWater);
    expect(layersOf({ state: 'falling', floor: 200 }, { backdrop })).not.toContain(inTheWater);
  });
});

describe('a load that hangs in the open', () => {
  const image = (name) => ({ width: 28, height: 58, recordingId: () => `img(${name})` });
  const hung = (name) => ({ ready: true, image: image(name) });
  const load = { ...hung('still'), frames: [hung('still'), hung('right')], period: 14 };
  const names = { hanger: 'load', open: 'rope', block: 'crate' };
  const dress = { load, rope: hung('rope'), crate: hung('crate') };
  const mission = { theme: 'preahKhan', zones: [{ left: 0, right: 960 }] };

  function drawnAt(tickCount, state) {
    const { context, log } = createRecordingContext(null);
    const block = { x: 300, ceiling: 34, y: 92, floor: 168, stays: true, time: 0, state };
    drawFallingBlocks(createPainter(context), {
      game: { tickCount, fallingBlocks: [block] },
      ...{ backdrop: { fallingBlocks: names, tiles: { dress, kits: {} } }, mission, cameraX: 200 },
    });

    return log.flatMap((call) => call.match(/^drawImage\(img\(([^)]*)\)/)?.slice(1) ?? []);
  }

  it('sways by its own frames until it lets go, and leaves its rope behind', () => {
    expect([drawnAt(0, 'hanging'), drawnAt(14, 'hanging'), drawnAt(28, 'hanging')]).toEqual([
      ['still'],
      ['right'],
      ['still'],
    ]);
    expect(drawnAt(14, 'falling')).toEqual(['rope', 'crate']);
  });
});

describe('the shade that gathers under a stone about to fall', () => {
  function shadeOf(theme) {
    const { context, log } = createRecordingContext(null);
    const block = { x: 300, ceiling: 34, y: 92, floor: 168, time: 30, state: 'warning' };
    drawFallingBlocks(createPainter(context), {
      ...{ game: { tickCount: 0, fallingBlocks: [block] }, cameraX: 200 },
      ...{ backdrop: { tiles: { dress: {}, kits: {} } }, mission: { theme, zones: [] } },
    });

    return log
      .find((call) => call.startsWith('fillRect('))
      ?.match(/[\d.]+/g)
      .map(Number);
  }

  it('lies over the edge of the floor, and on that edge before a dark wall', () => {
    const [, over, , high] = shadeOf('taProhm');
    const [, on, , deep] = shadeOf('preahKhan');

    expect([over, high]).toEqual([166, 2]);
    expect([on, deep]).toEqual([168, 4]);
  });
});

const bricks = { width: 24, course: 16, shifts: [0, 8, 16, 8] };
const kit = {
  ready: true,
  block: { ready: true, image: { width: 144, height: 64 } },
  shading: { bricks },
};
const backdrop = { tiles: { kits: { stone: kit } } };
const mission = { zones: [{ left: 1368, right: 2436, tiles: { kit: 'stone' } }] };
const holesOf = (block) =>
  wallHoles({
    game: { fallingBlocks: [{ x: 1988, ceiling: 120, ...block }] },
    backdrop,
    mission,
  });

describe('the holes fallen bricks leave in the wall', () => {
  it('open as a brick comes loose and stay once it has shattered', () => {
    const hole = { x: 1977, y: 113, width: 23, height: 8 };

    expect(holesOf({ state: 'falling' })).toEqual([hole]);
    expect(holesOf({ state: 'gone' })).toEqual([hole]);
  });

  it('are not there while the brick still hangs or only shakes', () => {
    expect(holesOf({ state: 'hanging' })).toEqual([]);
    expect(holesOf({ state: 'warning' })).toEqual([]);
  });

  it('are none for a stone that was no brick of the wall, or without a game', () => {
    expect(holesOf({ state: 'landed', stays: true })).toEqual([]);
    expect(holesOf({ state: 'falling', propped: true })).toEqual([]);
    expect(wallHoles({ backdrop, mission })).toEqual([]);
  });
});

describe('how far off the screen a block is still drawn', () => {
  const stone = { ready: true, image: { width: 32, height: 32, recordingId: () => 'stone' } };
  const isDrawn = (block) => {
    const { context, log } = createRecordingContext(null);
    const landed = { ceiling: 40, floor: 184, y: 184, stays: true, state: 'landed', ...block };
    drawFallingBlocks(createPainter(context), {
      game: { tickCount: 0, fallingBlocks: [landed] },
      backdrop: { tiles: { dress: { stone }, kits: {} }, fallingBlocks: { block: 'stone' } },
      mission: { theme: 'taProhm', zones: [] },
      cameraX: 1000,
    });

    return log.some((entry) => entry.startsWith('drawImage(stone'));
  };

  it('is as far as its own picture reaches', () => {
    expect(isDrawn({ x: 970 })).toBe(true);
    expect(isDrawn({ x: 950 })).toBe(false);
    expect(isDrawn({ x: 1384 + 50 })).toBe(false);
  });

  it('is as far as its dust rolls where it comes down in crumbs', () => {
    expect(isDrawn({ x: 950, crumbs: true })).toBe(true);
    expect(isDrawn({ x: 1384 + 80, crumbs: true })).toBe(true);
    expect(isDrawn({ x: 900, crumbs: true })).toBe(false);
  });
});
