import { describe, expect, it } from 'vitest';
import { readSceneEdits } from '../../../../src/dev/scene/read-scene-edits.js';

const set = (extra = {}) => ({
  op: 'set',
  zone: 1,
  list: 'dress',
  index: 4,
  path: [0],
  value: 655,
  ...extra,
});
const body = (extra = {}) => ({
  game: 'steel-and-dust-2',
  mission: 16,
  base: '22817-1a2b',
  ops: [set()],
  ...extra,
});

describe('reading an edit of a scene sent to the dev server', () => {
  it('takes a set, a removal and a copy of the lists the editor knows', () => {
    const ops = [
      set(),
      set({ list: 'platforms', path: ['top'], value: null }),
      set({ path: [2], value: 'behind' }),
      { op: 'remove', zone: 0, list: 'fences', index: 0 },
      { op: 'copy', zone: 0, list: 'dress', index: 2, value: [671, 'egret', 6] },
    ];

    expect(readSceneEdits(body({ ops }))).toEqual({ ok: true, value: body({ ops }) });
  });

  it("takes a backdrop's painted layers moved along and down", () => {
    const at = ['scenes', 'village', 'fronts', 0];
    const ops = [
      { op: 'set', at, path: ['shiftX'], value: 51 },
      { op: 'set', at, path: ['offsetY'], value: null },
    ];
    const sent = { game: 'steel-and-dust-2', backdrop: 'tonleSap', base: 'b', ops };

    expect(readSceneEdits(sent)).toEqual({ ok: true, value: sent });
  });

  it('refuses any other step on a backdrop, and a body naming both a mission and a backdrop', () => {
    const at = ['scenes', 'village', 'fronts', 0];
    const backdrop = (op, extra = {}) => ({
      game: 'steel-and-dust-2',
      backdrop: 'tonleSap',
      base: 'b',
      ops: [op],
      ...extra,
    });
    const refused = [
      backdrop({ op: 'set', at, path: ['parallax'], value: 2 }),
      backdrop({ op: 'set', at: ['ambient', 0], path: ['shiftX'], value: 2 }),
      backdrop({ op: 'remove', at }),
      backdrop({ op: 'set', at, path: ['shiftX'], value: 'far' }),
      backdrop({ op: 'set', at, path: ['shiftX'], value: 2 }, { mission: 1 }),
      backdrop({ op: 'set', at, path: ['shiftX'], value: 2 }, { backdrop: '../x' }),
    ];

    for (const sent of refused) {
      expect(readSceneEdits(sent).ok).toBe(false);
    }
  });

  it('refuses a list it does not edit, a path or value it could not write, and bad names', () => {
    const refused = [
      body({ ops: [set({ list: 'waves' })] }),
      body({ ops: [set({ path: ['__proto__'] })] }),
      body({ ops: [set({ value: "x'); evil(" })] }),
      body({ ops: [set({ value: Infinity })] }),
      body({ ops: [set({ index: -1 })] }),
      body({ ops: [{ op: 'copy', zone: 0, list: 'dress', index: 0, value: null }] }),
      body({ ops: [] }),
      body({ game: '../other' }),
      body({ mission: 1.5 }),
      body({ base: 7 }),
      null,
    ];

    for (const sent of refused) {
      expect(readSceneEdits(sent).ok).toBe(false);
    }
  });
});
