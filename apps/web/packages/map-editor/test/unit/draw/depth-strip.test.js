import { describe, expect, it } from 'vitest';
import { hitAt } from '../../../src/draw/hit-test.js';
import { laneAt, laneY, stripTop } from '../../../src/draw/depth-strip.js';
import { fitView } from '../../../src/draw/view.js';
import { createEditorState, mapOf } from '../../../src/edit/editor-state.js';
import { dragTo, pressOn, release } from '../../../src/ui/pointer-edits.js';
import { TILE_KIT, tileMap } from '../../support/tile-map.js';

const kit = TILE_KIT;

describe('the depth lanes under a 2.5D map', () => {
  it('lays its lanes under the world, and keeps a spot past them in the last', () => {
    expect(stripTop(kit)).toBeGreaterThan(kit.world.height);
    expect(laneAt(kit, laneY(kit, 2))).toBe(2);
    expect(laneAt(kit, laneY(kit, 2) + 500)).toBe(2);
    expect(laneAt(kit, stripTop(kit) - 1)).toBe(0);
  });

  it('fits the lanes into the first view with the world', () => {
    const view = fitView(kit, { width: 960, height: 400 });
    const bottom = view.y + 400 / view.zoom;

    expect(bottom).toBeGreaterThanOrEqual(laneY(kit, 2));
  });

  it('picks an object by its mark in its lane, and drags it to another lane and along', () => {
    const state = createEditorState({ maps: [{ file: 'tiles.js', map: tileMap() }], view: {} });
    const hit = hitAt(mapOf(state), kit, [41, laneY(kit, 1)], { reach: 2, band: 8 });
    const pressed = pressOn(state, { hit, spot: [41, laneY(kit, 1)], kit });
    const moved = dragTo(pressed.state, { drag: pressed.drag, spot: [57, laneY(kit, 2)], kit });
    const done = release(moved, pressed.drag);

    expect(hit).toEqual({ type: 'item', layer: 'props', index: 0, strip: true });
    expect(mapOf(done).layers[1].items[0]).toEqual({ kind: 'crate', x: 56, depth: 2 });
  });

  it('gives a new object of a 2.5D kit the back lane', () => {
    const state = createEditorState({ maps: [{ file: 'tiles.js', map: tileMap() }], view: {} });
    const placed = pressOn({ ...state, tool: { kind: 'crate' } }, { spot: [80, 30], kit });

    expect(mapOf(placed.state).layers[1].items[1]).toEqual({ kind: 'crate', x: 80, depth: 0 });
  });
});
