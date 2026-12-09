import { describe, expect, it } from 'vitest';
import { mapProblems } from '../../src/map-problems.js';

const map = (layers) => ({ format: 'arcade-map', version: 1, kit: 'test', name: 'Test', layers });

const KIT = {
  id: 'test',
  layers: {
    props: { type: 'objects', kinds: ['tree'] },
    road: { type: 'ground' },
  },
  problems: (checked) => (checked.layers.length > 1 ? [] : ['the road needs ground']),
};

describe('checking a map against the shared format', () => {
  it('finds nothing wrong with a map of every layer type', () => {
    const layers = [
      { id: 'grid', type: 'tiles', tileSize: 16, columns: 2, rows: 1, data: [0, 3] },
      { id: 'road', type: 'ground', paths: [{ points: [0, 0, 40, 12, 40, 0] }] },
      { id: 'props', type: 'objects', items: [{ kind: 'tree', x: 10, depth: 2, props: {} }] },
      { id: 'zones', type: 'regions', items: [{ kind: 'zone', x: 0, width: 384, note: 'start' }] },
    ];

    expect(mapProblems(map(layers))).toEqual([]);
  });

  it('names a wrong header and a missing list of layers', () => {
    expect(mapProblems(null)).toEqual(['a map is an object']);
    expect(mapProblems({ format: 'tiled', version: 9, name: '' })).toEqual([
      'format is not arcade-map',
      'version is not a whole number from 1 to 1',
      'kit is missing',
      'name is missing',
      'layers is not a list',
    ]);
  });

  it('names layers with no id, listed twice or of no known type', () => {
    const layers = [
      { type: 'objects', items: [] },
      { id: 'props', type: 'objects', items: [] },
      { id: 'props', type: 'objects', items: [] },
      { id: 'sky', type: 'clouds' },
    ];

    expect(mapProblems(map(layers))).toEqual([
      'a layer has no id',
      'layer props is listed twice',
      'layer sky has a type that is not one of tiles, ground, objects, regions',
    ]);
  });

  it('names objects and regions missing a kind, a spot or a size', () => {
    const layers = [
      {
        id: 'props',
        type: 'objects',
        items: [{ x: 'left' }, 'tree', { kind: 'keg', x: 0, y: 'up' }],
      },
      { id: 'zones', type: 'regions', items: [{ kind: 'zone', x: 0, width: 0, height: -1 }] },
      { id: 'water', type: 'regions' },
    ];

    expect(mapProblems(map(layers))).toEqual([
      'layer props item 0 has no kind',
      'layer props item 0 has no x',
      'layer props item 1 is not an object',
      'layer props item 2 has a y that is not a number',
      'layer zones item 0 has no width above 0',
      'layer zones item 0 has no height above 0',
      'layer water has no items',
    ]);
  });

  it('names ground paths that are too short, odd, not numbers or turn back', () => {
    const paths = [
      { points: [0, 0] },
      { points: [0, 0, 10] },
      { points: [0, 0, 10, 'high'] },
      { points: [0, 0, 20, 10, 10, 0] },
    ];

    expect(mapProblems(map([{ id: 'road', type: 'ground', paths }]))).toEqual([
      'layer road path 0 needs points as x, height pairs, two at least',
      'layer road path 1 needs points as x, height pairs, two at least',
      'layer road path 2 has a point that is not a number',
      'layer road path 3 goes back on itself',
    ]);
  });

  it('names a tile grid of the wrong size or with ids below 0', () => {
    const grid = { id: 'grid', type: 'tiles', tileSize: 16, columns: 2, rows: 2 };

    expect(mapProblems(map([{ ...grid, data: [0, 0, 0] }]))).toEqual([
      'layer grid needs one tile id for each of its 4 cells',
    ]);
    expect(mapProblems(map([{ ...grid, data: [0, 0, -1, 2] }]))).toEqual([
      'layer grid has a tile id below 0',
    ]);
    expect(mapProblems(map([{ ...grid, columns: 0, data: [] }]))).toEqual([
      'layer grid has no columns above 0',
    ]);
  });

  it("holds a map to its kit's layers and kinds, then the kit's own rules", () => {
    const road = { id: 'road', type: 'ground', paths: [] };
    const props = { id: 'props', type: 'objects', items: [{ kind: 'rock', x: 0 }] };

    expect(mapProblems({ ...map([road]), kit: 'other' }, KIT)).toEqual(['kit is other, not test']);
    expect(mapProblems(map([{ ...road, id: 'sky' }]), KIT)).toEqual([
      'layer sky is not one test reads',
      'the road needs ground',
    ]);
    expect(mapProblems(map([road, { ...props, type: 'regions', items: [] }]), KIT)).toEqual([
      'layer props should be objects, not regions',
    ]);
    expect(mapProblems(map([road, props]), KIT)).toEqual([
      'layer props holds a rock, which test has no kind for',
    ]);
  });

  it("leaves the kit's rules for a map that breaks the format", () => {
    expect(mapProblems(map([{ id: 'road', type: 'ground' }]), KIT)).toEqual([
      'layer road has no paths',
    ]);
  });
});
