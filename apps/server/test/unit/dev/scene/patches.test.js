import { describe, expect, it } from 'vitest';
import { changedNumber } from '../../../../src/dev/scene/element-patches.js';
import { namesOf, nearness, placeOf } from '../../../../src/dev/scene/entry-shape.js';
import { fieldPatches } from '../../../../src/dev/scene/field-patches.js';
import {
  eachNode,
  loadParser,
  numberOf,
  parseSource,
} from '../../../../src/dev/scene/source-tree.js';

const FILE = 'zone.js';

async function sourcesOf(text) {
  const ts = await loadParser();

  return { ts, sources: new Map([[FILE, { text, tree: parseSource(ts, FILE, text) }]]) };
}

const applied = (text, patch) => text.slice(0, patch.start) + patch.text + text.slice(patch.end);

describe('what an entry is', () => {
  it('has a place and names', () => {
    expect(placeOf([630, 'egret'])).toBe(630);
    expect(placeOf({ at: 488, width: 88 })).toBe(488);
    expect(placeOf(300)).toBe(300);
    expect(namesOf([630, 'egret', 'behind'])).toEqual(['egret', 'behind']);
    expect(namesOf({ at: 1, kind: 'raft' })).toEqual(['raft']);
  });

  it('is a copy of another with one number changed, or none, but not two', () => {
    expect(changedNumber([630, 'egret'], [646, 'egret'])).toEqual({ was: 630, now: 646 });
    expect(changedNumber([630, 'egret'], [630, 'egret'])).toEqual({ was: null, now: null });
    expect(changedNumber([630, 'egret', 2], [646, 'egret', 4])).toBeNull();
    expect(changedNumber([630, 'egret'], [630, 'heron'])).toBeNull();
  });
});

describe('how near a number is written to its name', () => {
  it("counts the steps up to a part of the tree that names the entry's piece", async () => {
    const text = "const a = [[630, 'egret'], ...piers('buttress', 48, [148, 236])];";
    const { ts, sources } = await sourcesOf(text);
    const found = {};
    eachNode(ts, sources.get(FILE).tree, (node) => {
      found[numberOf(ts, node)] = node;
    });

    expect(nearness(ts, found[630], ['egret'])).toBe(0);
    expect(nearness(ts, found[148], ['buttress-48'])).toBe(1);
    expect(nearness(ts, found[630], ['heron'])).toBe(99);
  });
});

describe('a field set to another kind of value', () => {
  it('adds, changes and takes away the field of an entry written out in full', async () => {
    const text =
      "const d = [[630, 'egret'], [24, 'pedestal', 'behind']]; const p = [{ at: 1, top: 0, kind: 'raft' }];";
    const { ts, sources } = await sourcesOf(text);
    const patch = (entry, path, value) =>
      applied(text, fieldPatches(ts, { sources, entry, op: { path, value } })[0]);

    expect(patch([630, 'egret'], [2], 'behind')).toContain("[630, 'egret', 'behind']");
    expect(patch([24, 'pedestal', 'behind'], [2], null)).toContain("[24, 'pedestal']]");
    expect(patch({ at: 1, top: 0, kind: 'raft' }, ['top'], 6)).toContain('{ at: 1, top: 6, ');
    expect(patch({ at: 1, top: 0, kind: 'raft' }, ['top'], null)).toContain(
      "{ at: 1, kind: 'raft' }",
    );
    expect(patch({ at: 1, top: 0, kind: 'raft' }, ['depth'], 16)).toContain(
      "kind: 'raft', depth: 16 }",
    );
  });

  it('finds no entry it is not written out as', async () => {
    const { ts, sources } = await sourcesOf("const d = [cover(232, 'lintel')];");

    expect(
      fieldPatches(ts, { sources, entry: [232, 'cover-lintel', {}], op: { path: [2], value: 1 } }),
    ).toEqual([]);
  });
});
