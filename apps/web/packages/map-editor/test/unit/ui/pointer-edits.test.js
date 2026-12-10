import { describe, expect, it } from 'vitest';
import { createEditorState, mapOf } from '../../../src/edit/editor-state.js';
import { dragTo, pressOn, release } from '../../../src/ui/pointer-edits.js';
import { KIT, testMap } from '../../support/test-map.js';

const fresh = () =>
  createEditorState({ maps: [{ file: 'a.js', map: testMap() }], view: { x: 0, y: 0, zoom: 1 } });

describe('pressing and dragging on the map', () => {
  it('picks an object and drags it by whole grid steps, recorded once', () => {
    const hit = { type: 'item', layer: 'props', index: 0 };
    const { state, drag } = pressOn(fresh(), { hit, spot: [50, 170], kit: KIT });
    const moved = dragTo(dragTo(state, { drag, spot: [60, 170], kit: KIT }), {
      drag,
      spot: [73, 170],
      kit: KIT,
    });
    const done = release(moved, drag);

    expect(state.selection).toEqual([{ layer: 'props', index: 0 }]);
    expect(mapOf(done).layers[2].items[0].x).toBe(74);
    expect(done.history.past).toHaveLength(1);
  });

  it('lifts a deck by its rise as it is dragged up, never under the ground', () => {
    const hit = { type: 'item', layer: 'props', index: 1 };
    const { state, drag } = pressOn(fresh(), { hit, spot: [410, 160], kit: KIT });
    const deckAt = (spot) => mapOf(dragTo(state, { drag, spot, kit: KIT })).layers[2].items[1];

    expect(deckAt([418, 136])).toEqual({ kind: 'deck', x: 408, props: { rise: 24 } });
    expect(deckAt([410, 200]).props.rise).toBe(0);
  });

  it('slides a kind with no lift along the ground alone', () => {
    const hit = { type: 'item', layer: 'props', index: 0 };
    const { state, drag } = pressOn(fresh(), { hit, spot: [50, 170], kit: KIT });
    const rock = mapOf(dragTo(state, { drag, spot: [50, 120], kit: KIT })).layers[2].items[0];

    expect(rock).toEqual({ kind: 'rock', x: 50 });
  });

  it('adds to the pick with shift, and clears it on open ground', () => {
    const first = pressOn(fresh(), {
      hit: { type: 'item', layer: 'props', index: 0 },
      spot: [0, 0],
      kit: KIT,
    });
    const both = pressOn(first.state, {
      hit: { type: 'item', layer: 'props', index: 1 },
      spot: [0, 0],
      kit: KIT,
      adding: true,
    });
    const open = pressOn(both.state, { hit: null, spot: [0, 0], kit: KIT });

    expect(both.state.selection).toHaveLength(2);
    expect(open.state.selection).toEqual([]);
    expect(open.drag).toEqual({ type: 'pan' });
  });

  it('drags a ground point up, never below the road', () => {
    const hit = { type: 'point', layer: 'ground', path: 0, point: 1 };
    const { state, drag } = pressOn(fresh(), { hit, spot: [240, 140], kit: KIT });
    const raised = dragTo(state, { drag, spot: [240, 100], kit: KIT });
    const sunk = dragTo(state, { drag, spot: [240, 199], kit: KIT });

    expect(mapOf(raised).layers[1].paths[0].points.slice(2, 4)).toEqual([240, 80]);
    expect(mapOf(sunk).layers[1].paths[0].points.slice(2, 4)).toEqual([240, 0]);
  });

  it('places the kind in hand, made by the kit, and lets go of it', () => {
    const state = { ...fresh(), tool: { kind: 'deck' } };
    const placed = pressOn(state, { hit: null, spot: [123, 0], kit: KIT }).state;

    expect(mapOf(placed).layers[2].items[2]).toEqual({ kind: 'deck', x: 120, props: { rise: 20 } });
    expect(placed.tool).toBeNull();
  });
});
