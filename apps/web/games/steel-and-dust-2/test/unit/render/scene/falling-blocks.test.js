import { describe, expect, it } from 'vitest';
import { FALLING_BLOCK } from '../../../../src/data/falling-blocks.js';
import { createPainter } from '../../../../src/render/painter.js';
import {
  blockPicture,
  drawFallingBlocks,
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
