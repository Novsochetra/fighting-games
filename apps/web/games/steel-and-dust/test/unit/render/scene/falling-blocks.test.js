import { describe, expect, it } from 'vitest';
import { blockPicture, wallHoles } from '../../../../src/render/scene/falling-blocks.js';

const NAMES = {
  block: 'stone',
  landed: 'stone-landed',
  shatter: 'stone-shatter',
  propStone: 'prop',
};

describe('the picture of a block the roots hold', () => {
  it('is the stone while it hangs and falls, and the landed stone once it stays on the floor', () => {
    expect(blockPicture({ stays: true, state: 'falling' }, NAMES)).toBe('stone');
    expect(blockPicture({ stays: true, state: 'landed' }, NAMES)).toBe('stone-landed');
    expect(blockPicture({ stays: true, state: 'landed' }, { block: 'stone' })).toBe('stone');
  });

  it('is the shattering course for a block that does not stay', () => {
    expect(blockPicture({ stays: false, state: 'falling' }, NAMES)).toBe('stone-shatter');
  });

  it("is the prop's own stone for one a prop held, falling and at rest", () => {
    expect(blockPicture({ propped: true, state: 'falling' }, NAMES)).toBe('prop');
    expect(blockPicture({ propped: true, state: 'rested' }, NAMES)).toBe('prop');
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
