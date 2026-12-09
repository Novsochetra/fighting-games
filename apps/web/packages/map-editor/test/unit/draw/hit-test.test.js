import { describe, expect, it } from 'vitest';
import { itemBox, regionBox } from '../../../src/draw/boxes.js';
import { heightAt } from '../../../src/draw/ground.js';
import { hitAt } from '../../../src/draw/hit-test.js';
import { segmentAt } from '../../../src/ui/segments.js';
import { KIT, testMap } from '../../support/test-map.js';

const map = testMap();
const ground = map.layers[1];
const near = { reach: 3, band: 10 };

describe('finding what lies under a spot', () => {
  it('reads the height of the ground anywhere, 0 off its paths', () => {
    expect([heightAt(ground, 100), heightAt(ground, 220), heightAt(ground, 260)]).toEqual([
      0, 20, 40,
    ]);
    expect(heightAt(null, 5)).toBe(0);
  });

  it("boxes an object by its kit's shape, else a square on the ground, and a region its full height", () => {
    expect(itemBox(map, KIT, { kind: 'deck', x: 240 })).toEqual({
      x: 240,
      y: 120,
      width: 40,
      height: 4,
    });
    expect(itemBox(map, KIT, { kind: 'rock', x: 50 })).toEqual({
      x: 42,
      y: 164,
      width: 16,
      height: 16,
    });
    expect(regionBox(KIT, { x: 100, width: 320 })).toEqual({
      x: 100,
      y: 0,
      width: 320,
      height: 200,
    });
  });

  it('finds a ground point first, then an object, then a region by its band', () => {
    expect(hitAt(map, KIT, [241, 141], near)).toEqual({
      type: 'point',
      layer: 'ground',
      path: 0,
      point: 1,
    });
    expect(hitAt(map, KIT, [50, 170], near)).toEqual({ type: 'item', layer: 'props', index: 0 });
    expect(hitAt(map, KIT, [150, 5], near)).toEqual({ type: 'item', layer: 'zones', index: 0 });
    expect(hitAt(map, KIT, [150, 100], near)).toBeNull();
  });

  it('finds the segment of a path near a spot, by the point a new one goes before', () => {
    expect(segmentAt(map, KIT, [260, 140], 2)).toEqual({ layer: 'ground', path: 0, point: 2 });
    expect(segmentAt(map, KIT, [260, 100], 2)).toBeNull();
  });
});
