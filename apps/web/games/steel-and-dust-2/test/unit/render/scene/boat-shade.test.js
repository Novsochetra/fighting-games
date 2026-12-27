import { describe, expect, it } from 'vitest';
import { BOAT_KINDS } from '../../../../src/data/boats.js';
import { shadeSpans } from '../../../../src/render/scene/boat-shade.js';

const roads = [
  { from: 100, to: 200 },
  { from: 300, to: 900 },
];

describe("a beast's shadow on the dry lake", () => {
  it('is the one of the open bed where no road is laid', () => {
    expect(shadeSpans({}, { cameraX: 0 })).toEqual([[0, 384, 0]]);
  });

  it('changes to the one of the road over its stones, and back', () => {
    const spans = shadeSpans({}, { cameraX: 0, roads });

    expect(spans.toSorted(([from], [other]) => from - other)).toEqual([
      [0, 100, 0],
      [100, 200, 1],
      [200, 300, 0],
      [300, 384, 1],
    ]);
  });

  it('leaves out the pool he wades through', () => {
    const spans = shadeSpans({ x: 0, wallow: { from: 50, to: 150 } }, { cameraX: 0, roads });

    expect(spans.toSorted(([from], [other]) => from - other)).toEqual([
      [0, 50, 0],
      [150, 200, 1],
      [200, 300, 0],
      [300, 384, 1],
    ]);
  });

  // Bug: a dark band went on lying on the shore behind him while he waded.
  it('goes from the shore behind him as his last foot goes into the water, and is on the next one before his first', () => {
    const wallow = { from: 500, to: 800 };
    const spansAt = (x) => shadeSpans({ kind: 'elephant', x, wallow }, { cameraX: x - 109 });
    const [first, last] = BOAT_KINDS.elephant.shade.feet;

    expect(spansAt(400)[0][0]).toBeLessThan(400 - 24);
    expect(spansAt(500 - first)).toEqual([]);
    expect(spansAt(800 - last)).toEqual([]);
    expect(spansAt(800 - last + 20)).toEqual([[800, 830, 0]]);
  });

  // Bug: a stump of it lay on the shore for ten steps after that foot had left it, and went out all at once.
  it('goes with that foot in a few steps', () => {
    const wallow = { from: 500, to: 800 };
    const [first] = BOAT_KINDS.elephant.shade.feet;
    const widths = [12, 9, 6, 3, 1].map((left) => {
      const x = 500 - first - left;
      const [span] = shadeSpans({ kind: 'elephant', x, wallow }, { cameraX: x - 109 });

      return span ? span[1] - span[0] : 0;
    });

    expect(widths).toEqual([36, 27, 18, 9, 0]);
  });

  // Bug: the last of it was an upright brown line on a plate of the shore.
  it('is gone from a shore before it is only a stroke wide', () => {
    const wallow = { from: 500, to: 800 };
    const [first, last] = BOAT_KINDS.elephant.shade.feet;
    const widths = Array.from({ length: 700 }, (_, i) => 250 + i).flatMap((x) =>
      shadeSpans({ kind: 'elephant', x, wallow }, { cameraX: x - 109 }).map(
        ([from, to]) => to - from,
      ),
    );

    expect(Math.min(...widths)).toBeGreaterThanOrEqual(6);
    expect(shadeSpans({ kind: 'elephant', x: 499 - first, wallow }, { cameraX: 300 })).toEqual([]);
    expect(last).toBeGreaterThan(first);
  });
});
