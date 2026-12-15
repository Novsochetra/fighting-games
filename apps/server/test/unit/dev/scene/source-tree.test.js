import { describe, expect, it } from 'vitest';
import {
  eachNode,
  endWithComma,
  loadParser,
  numberOf,
  parseSource,
  sourceOf,
} from '../../../../src/dev/scene/source-tree.js';

async function numbersOf(text) {
  const ts = await loadParser();
  const found = [];
  eachNode(ts, parseSource(ts, 'a.js', text), (node) => {
    const value = numberOf(ts, node);
    if (value !== null) {
      found.push(value);
    }
  });

  return found;
}

describe('the numbers and lists of a mission file', () => {
  it('reads a minus before a number as part of it, once', async () => {
    expect(await numbersOf("const dress = [[-86, 'bank', -64], [42, 'bank', 1.5]];")).toEqual([
      -86, -64, 42, 1.5,
    ]);
  });

  it('finds the end of a list element with its comma, past a comment, and no further when there is none', () => {
    const text = "[[630, 'egret'] /* the egret */ , [24, 'pedestal']]";
    const end = text.indexOf(']') + 1;

    expect(text.slice(0, endWithComma(text, end))).toBe("[[630, 'egret'] /* the egret */ ,");
    expect(endWithComma('[1]', 2)).toBe(2);
  });

  it('writes a value back as source, quotes and all', () => {
    expect(sourceOf('behind')).toBe("'behind'");
    expect(sourceOf("it's")).toBe("'it\\'s'");
    expect(sourceOf(-12)).toBe('-12');
  });
});
