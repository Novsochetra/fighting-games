import { describe, expect, it } from 'vitest';

import {
  behindOps,
  canCopy,
  copyOps,
  fieldOps,
  moveOps,
} from '../../../../../dev/tour/src/editor/moves.js';
import { applyOps } from '../../../../../dev/tour/src/editor/spec-ops.js';

const SPEC = {
  zones: [
    {
      dress: [
        [630, 'egret'],
        [24, 'pedestal', 'behind'],
        [540, 'frog', 'top'],
        [866, 'spout', -22],
      ],
      platforms: [
        { at: 488, width: 88, top: 0, kind: 'raft' },
        { at: 100, width: 32, rise: 16, kind: 'tile' },
      ],
      fences: [300],
      blocks: [[10, 60, 80, 64]],
      hollows: [
        [16, 64, 8],
        [80, 96, 32, 0],
      ],
    },
  ],
};

const ref = (list, index) => ({ zone: 0, list, index });
const moved = (list, index, move) => applyOps(SPEC, moveOps(SPEC, ref(list, index), move));

describe('dragging a thing in the scene', () => {
  it('moves a piece of dressing along the road and raises it, up the screen being up', () => {
    expect(moved('dress', 0, { dx: 25, dy: -6 }).zones[0].dress[0]).toEqual([655, 'egret', 6]);
    expect(moved('dress', 3, { dx: 0, dy: 2 }).zones[0].dress[3]).toEqual([866, 'spout', -24]);
  });

  it('moves a hollow with its floor, and always writes the rise of a wall, 0 too', () => {
    expect(moved('hollows', 0, { dx: 16, dy: 8 }).zones[0].hollows[0]).toEqual([32, 80, 0]);
    expect(moved('hollows', 1, { dx: 0, dy: -8 }).zones[0].hollows[1]).toEqual([80, 96, 40, 8]);
    expect(moved('blocks', 0, { dx: 0, dy: 64 }).zones[0].blocks[0]).toEqual([10, 60, 16, 0]);
  });

  it('takes a height of 0 away again, so a piece dragged up and back is as it was', () => {
    const raised = applyOps(SPEC, moveOps(SPEC, ref('dress', 0), { dx: 0, dy: -6 }));
    const back = applyOps(raised, moveOps(raised, ref('dress', 0), { dx: 0, dy: 6 }));

    expect(back.zones[0].dress[0]).toEqual([630, 'egret']);
  });

  it('lifts a piece set behind or on a ledge by a field after its word', () => {
    expect(moved('dress', 1, { dx: 4, dy: -9 }).zones[0].dress[1]).toEqual([
      28,
      'pedestal',
      'behind',
      9,
    ]);
    expect(moved('dress', 2, { dx: 4, dy: -9 }).zones[0].dress[2]).toEqual([544, 'frog', 'top', 9]);
  });

  it('raises a fence written as its place alone into [place, height], and moves it on from there', () => {
    expect(moved('fences', 0, { dx: -5, dy: 0 }).zones[0].fences).toEqual([295]);
    const raised = moved('fences', 0, { dx: -5, dy: -9 });
    expect(raised.zones[0].fences).toEqual([[295, 9]]);
    expect(
      applyOps(raised, moveOps(raised, ref('fences', 0), { dx: 2, dy: -1 })).zones[0].fences,
    ).toEqual([[297, 10]]);
  });

  it('moves a thing to fell with every shore that holds it, and never copies it without them', () => {
    const tower = { at: 288, top: 48, look: 'tower', shores: [{ at: 328 }, { at: 376 }] };
    const tree = { at: 500, top: 32, look: 'tree' };
    const spec = { zones: [{ topples: [tower, tree] }] };
    const drag = (index) =>
      applyOps(spec, moveOps(spec, ref('topples', index), { dx: 16, dy: -8 })).zones[0].topples[
        index
      ];

    expect(drag(0)).toEqual({
      at: 304,
      top: 56,
      look: 'tower',
      shores: [{ at: 344 }, { at: 392 }],
    });
    expect(drag(1)).toEqual({ at: 516, top: 40, look: 'tree' });
    expect(canCopy(ref('topples', 0))).toBe(false);
    expect(canCopy(ref('platforms', 0))).toBe(true);
  });

  it('raises a cover by its `where`, and a deck on legs with its legs', () => {
    const spec = {
      zones: [
        {
          covers: [[232, 'cover-lintel', { width: 41, height: 40 }]],
          platforms: [{ at: 60, width: 80, rise: 30, kind: 'oldtimber' }],
        },
      ],
    };
    const lift = (list) =>
      applyOps(spec, moveOps(spec, ref(list, 0), { dx: 0, dy: -20 })).zones[0][list][0];

    expect(lift('covers')).toEqual([232, 'cover-lintel', { width: 41, height: 40, where: 20 }]);
    expect(lift('platforms')).toEqual({
      at: 60,
      width: 80,
      rise: 50,
      kind: 'oldtimber',
      legsUp: 20,
    });
  });

  it('moves a painted layer along and down the screen, writing no shift of 0', () => {
    const spec = { scenes: { yard: { fronts: [{ name: 'post', parallax: 1.2, offsetY: 46 }] } } };
    const layer = { doc: 'yard', list: 'layers', at: ['scenes', 'yard', 'fronts', 0] };
    const ops = moveOps(spec, layer, { dx: 12, dy: -6 });

    expect(ops.map(({ at, path, value }) => [at, path, value])).toEqual([
      [layer.at, ['shiftX'], 12],
      [layer.at, ['offsetY'], 40],
    ]);
    const shifted = applyOps(spec, ops);
    const back = applyOps(shifted, moveOps(shifted, layer, { dx: -12, dy: 0 }));
    expect(back.scenes.yard.fronts[0]).toEqual({ name: 'post', parallax: 1.2, offsetY: 40 });
  });

  it("raises a deck by its top or its rise, and moves a block's two ends and rows together", () => {
    const decks = moved('platforms', 0, { dx: 2, dy: -8 }).zones[0].platforms;
    expect(decks[0]).toEqual({ at: 490, width: 88, top: 8, kind: 'raft' });
    expect(moved('platforms', 1, { dx: 0, dy: 4 }).zones[0].platforms[1].rise).toBe(12);
    expect(moved('blocks', 0, { dx: 5, dy: -2 }).zones[0].blocks[0]).toEqual([15, 65, 82, 66]);
  });

  it('makes no step for no move', () => {
    expect(moveOps(SPEC, ref('dress', 0), { dx: 0, dy: 0 })).toEqual([]);
  });
});

describe('copying, setting behind and typing in the fields', () => {
  it('copies a piece a little to the right, or where it was dragged to and lifted', () => {
    expect(applyOps(SPEC, copyOps(SPEC, ref('dress', 0))).zones[0].dress[1]).toEqual([
      646,
      'egret',
    ]);
    const ops = copyOps(SPEC, ref('dress', 0), { dx: 0, dy: -4 });
    expect(ops.map((op) => op.op)).toEqual(['copy', 'set']);
    expect(applyOps(SPEC, ops).zones[0].dress.slice(0, 2)).toEqual([
      [630, 'egret'],
      [630, 'egret', 4],
    ]);
  });

  it('sets a piece on the ground behind the others and back, keeping its height as a lift', () => {
    expect(applyOps(SPEC, behindOps(SPEC, ref('dress', 0))).zones[0].dress[0]).toEqual([
      630,
      'egret',
      'behind',
    ]);
    expect(applyOps(SPEC, behindOps(SPEC, ref('dress', 1))).zones[0].dress[1]).toEqual([
      24,
      'pedestal',
    ]);
    const behind = applyOps(SPEC, behindOps(SPEC, ref('dress', 3)));
    expect(behind.zones[0].dress[3]).toEqual([866, 'spout', 'behind', -22]);
    expect(applyOps(behind, behindOps(behind, ref('dress', 3))).zones[0].dress[3]).toEqual([
      866,
      'spout',
      -22,
    ]);
    expect(behindOps(SPEC, ref('dress', 2))).toEqual([]);
  });

  it('sets the place as the zone writes it, the height and a deck width', () => {
    const typed = (list, index, field, value) =>
      applyOps(SPEC, fieldOps(SPEC, ref(list, index), { field, value })).zones[0][list][index];

    expect(typed('dress', 0, 'x', 700)).toEqual([700, 'egret']);
    expect(typed('dress', 3, 'y', 0)).toEqual([866, 'spout']);
    expect(typed('platforms', 0, 'width', 64).width).toBe(64);
    expect(typed('dress', 2, 'y', 5)).toEqual([540, 'frog', 'top', 5]);
  });
});
