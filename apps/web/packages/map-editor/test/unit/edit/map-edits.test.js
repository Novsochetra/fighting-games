import { describe, expect, it } from 'vitest';
import {
  addItem,
  addPath,
  insertPoint,
  movePoint,
  moveItems,
  removeItems,
  removePath,
  removePoint,
  setItemField,
  setItemProp,
} from '../../../src/edit/map-edits.js';
import { testMap } from '../../support/test-map.js';

const props = (map) => map.layers[2].items;
const points = (map) => map.layers[1].paths[0].points;

describe('editing a map', () => {
  it('moves, changes, adds and removes items, leaving the old map as it was', () => {
    const map = testMap();
    const refs = [{ layer: 'props', index: 0 }];

    expect(props(moveItems(map, refs, [30, 12]))[0]).toEqual({ kind: 'rock', x: 80 });
    expect(props(setItemProp(map, refs[0], { key: 'rise', value: 9 }))[0].props).toEqual({
      rise: 9,
    });
    expect(props(setItemField(map, refs[0], { key: 'note', value: 'big' }))[0].note).toBe('big');
    expect(props(addItem(map, 'props', { kind: 'rock', x: 9 }))).toHaveLength(3);
    expect(props(removeItems(map, [...refs, { layer: 'props', index: 1 }]))).toEqual([]);

    const floating = addItem(map, 'props', { kind: 'rock', x: 0, y: 40 });
    const lifted = moveItems(floating, [{ layer: 'props', index: 2 }], [5, -8]);
    expect(props(lifted)[2]).toEqual({ kind: 'rock', x: 5, y: 32 });
    expect(props(map)[0]).toEqual({ kind: 'rock', x: 50 });
  });

  it('moves a ground point only as far as its neighbours', () => {
    const ref = { layer: 'ground', path: 0, point: 1 };

    expect(points(movePoint(testMap(), ref, [230, 30]))).toEqual([
      200, 0, 230, 30, 280, 40, 320, 0,
    ]);
    expect(points(movePoint(testMap(), ref, [500, 30])).slice(2, 4)).toEqual([280, 30]);
  });

  it('puts points in and takes them out, never below two', () => {
    const map = insertPoint(testMap(), { layer: 'ground', path: 0, point: 1 }, [220, 10]);

    expect(points(map).slice(0, 6)).toEqual([200, 0, 220, 10, 240, 40]);
    expect(points(removePoint(map, { layer: 'ground', path: 0, point: 1 }))).toEqual(
      points(testMap()),
    );

    const short = {
      ...testMap(),
      layers: [{ id: 'ground', type: 'ground', paths: [{ points: [0, 0, 9, 0] }] }],
    };
    expect(removePoint(short, { layer: 'ground', path: 0, point: 0 })).toEqual(short);
  });

  it('adds and removes whole paths', () => {
    const map = addPath(testMap(), 'ground', [0, 0, 10, 5]);

    expect(map.layers[1].paths).toHaveLength(2);
    expect(removePath(map, { layer: 'ground', path: 0 }).layers[1].paths).toEqual([
      { points: [0, 0, 10, 5] },
    ]);
  });
});
