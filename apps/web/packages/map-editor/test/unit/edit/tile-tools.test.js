import { describe, expect, it } from 'vitest';
import { createEditorState, mapOf } from '../../../src/edit/editor-state.js';
import { dragTo, pressOn, release } from '../../../src/ui/pointer-edits.js';
import { TILE_KIT, tileMap } from '../../support/tile-map.js';

function holding(tool) {
  const state = createEditorState({
    maps: [{ file: 'tiles.js', map: tileMap() }],
    view: { x: 0, y: 0, zoom: 1 },
  });

  return { ...state, tool };
}

const kit = TILE_KIT;
const tilesOf = (state) => mapOf(state).layers[0].data;

describe('the tile tools on the map', () => {
  it('paints a stroke with the brush, recorded once when it is let go', () => {
    const { state, drag } = pressOn(holding({ paint: 'brush', tile: 2 }), { spot: [4, 4], kit });
    const stroked = dragTo(state, { drag, spot: [60, 20], kit });
    const done = release(stroked, drag);

    expect(tilesOf(done).slice(0, 12)).toEqual([2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 0, 0]);
    expect(done.history.past).toHaveLength(1);
    expect(done.tool).toEqual({ paint: 'brush', tile: 2 });
  });

  it('paints a box from where it is pressed to where the pointer is now', () => {
    const { state, drag } = pressOn(holding({ paint: 'box', tile: 2 }), { spot: [20, 4], kit });
    const wide = dragTo(state, { drag, spot: [60, 20], kit });
    const narrow = dragTo(wide, { drag, spot: [36, 4], kit });

    expect(tilesOf(narrow).slice(0, 12)).toEqual([0, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0]);
  });

  it('fills the open sky at once, and erases with tile 0', () => {
    const filled = pressOn(holding({ paint: 'fill', tile: 2 }), { spot: [4, 4], kit }).state;
    const erased = pressOn({ ...filled, tool: { paint: 'fill', tile: 0 } }, { spot: [4, 60], kit });

    expect(tilesOf(filled).filter((tile) => tile === 2)).toHaveLength(12);
    expect(tilesOf(erased.state).slice(12)).toEqual(Array(12).fill(0));
    expect(erased.drag).toBeUndefined();
  });

  it('paints nothing off the grid', () => {
    const before = holding({ paint: 'brush', tile: 2 });
    const { state } = pressOn(before, { spot: [200, 4], kit });

    expect(mapOf(state)).toBe(mapOf(before));
  });
});
