import { describe, expect, it } from 'vitest';
import { drawKrutTurning } from '../../../../src/render/fighters/krut-stone.js';
import { STONE_LASTS } from '../../../../src/sim/bosses/krut/calm-frames.js';

function turned(yielding, ready = { krutStonePainted: true }) {
  const drawn = [];
  const context = {
    ...Object.fromEntries(
      ['save', 'restore', 'beginPath', 'clip', 'translate', 'scale'].map((name) => [
        name,
        () => {},
      ]),
    ),
    rect: (...box) => drawn.push(['clip', ...box]),
    drawImage: () => drawn.push(['stone']),
  };
  const tints = { frames: { get: () => ({}), set() {}, delete() {} } };
  const fxSheets = { ready, images: { krutStonePainted: {} }, tints };
  const fighter = { x: 184, y: 148, facing: -1, yielding };
  drawKrutTurning({ context }, { fighter, fxSheets }, () => drawn.push(['flesh']));

  return drawn;
}

const kinds = (drawn) => drawn.map(([kind]) => kind).filter((kind) => kind !== 'clip');

describe("Krut's turn to stone", () => {
  it('is his own picture alone once he rests', () => {
    expect(turned({ ends: 'krut', phase: 'rest', time: 9 })).toEqual([['stone']]);
  });

  it('climbs him from his feet: stone under a broken line, himself over it', () => {
    const drawn = turned({ ends: 'krut', phase: 'stone', time: STONE_LASTS / 2 });
    expect(kinds(drawn)).toEqual(['stone', 'flesh', 'stone']);

    const boxes = drawn.slice(
      0,
      drawn.findIndex(([kind]) => kind === 'stone'),
    );
    const tops = boxes.map(([, , top]) => top);
    expect(new Set(tops).size).toBeGreaterThan(6);
    expect(Math.min(...tops)).toBeGreaterThan(148 - 60);
    expect(Math.max(...tops)).toBeLessThan(148 - 35);
  });

  it('leaves him as he is in every other phase, for every other boss and before the picture is in', () => {
    expect(turned({ ends: 'krut', phase: 'raise', time: 9 })).toEqual([['flesh']]);
    expect(turned({ phase: 'stone', time: 9 })).toEqual([['flesh']]);
    expect(turned(undefined)).toEqual([['flesh']]);
    expect(turned({ ends: 'krut', phase: 'rest', time: 9 }, {})).toEqual([['flesh']]);
  });
});
