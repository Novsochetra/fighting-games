import { describe, expect, it } from 'vitest';
import { PLUG_CHUNKS, ROOF_BREAKS } from '../../../../../src/data/stone-breaks.js';
import { chunkAt, timesOf } from '../../../../../src/render/scene/breaking/chunk-paths.js';

const DROP = 80;
const CRUMB = 7;
const ages = Array.from({ length: 160 }, (_, age) => age);

describe.each([
  ['the roof', ROOF_BREAKS.slab],
  ['the other roof', ROOF_BREAKS.slabB],
  ['the plug', PLUG_CHUNKS],
])('the chunks %s breaks into', (_, chunks) => {
  it('are of several sizes, and fly to both sides', () => {
    expect(new Set(chunks.map(({ look }) => look)).size).toBeGreaterThanOrEqual(5);
    expect(chunks.some(({ vx }) => vx < 0) && chunks.some(({ vx }) => vx > 0)).toBe(true);
  });

  it.each(chunks)(
    'start in the whole, turn as they fall, and lie still in the end: $look',
    (chunk) => {
      const drop = DROP - chunk.foot;
      const { strikes, rests } = timesOf(chunk, drop);
      const path = ages.map((age) => chunkAt(chunk, { age, drop }));
      const start = path[0];
      const end = path.at(-1);

      expect([start.dx, start.up]).toEqual([chunk.dx, drop]);
      expect(
        new Set(path.slice(0, Math.ceil(strikes)).map(({ turn }) => turn)).size,
      ).toBeGreaterThan(1);
      expect(path.every(({ up }) => up >= 0)).toBe(true);
      expect(rests).toBeLessThan(70);
      expect(end).toEqual({ ...path.at(-40), up: 0, turn: chunk.lies });
    },
  );
});

describe('the two heaps beside the split', () => {
  const lying = (chunks) => chunks.filter(({ off }) => !off);

  it('are no twins: but for a crumb no stone of one lies in the other on the same side', () => {
    const [here, there] = [ROOF_BREAKS.slab, ROOF_BREAKS.slabB].map((chunks) =>
      lying(chunks).map(({ look, lies }) => `${look} on ${lies}`),
    );

    expect(there.filter((stone) => here.includes(stone))).toEqual([`${CRUMB} on 0`]);
  });
});
