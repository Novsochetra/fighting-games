import { describe, expect, it } from 'vitest';
import { fallFoot, fallSlices } from '../../../../src/render/scene/ambient/falling-water.js';
import { drawLoops } from '../../../../src/render/scene/ambient/loops.js';
import { pictureRecorder, picturesOf } from '../../../support/picture-recorder.js';

const sprites = picturesOf({ stream: [6, 32], lip: [10, 4], 'foam-0': [14, 8], 'foam-1': [14, 8] });
const poolGame = (level) => ({
  terrain: { heights: null, platforms: [], water: [{ from: 0, to: 900, level, pool: true }] },
});
const fall = {
  frames: ['stream'],
  x: 100,
  y: 60,
  fall: { to: 190, foam: { frames: ['foam-0', 'foam-1'], period: 5, sink: 2 } },
};

function drawnBy(loop, { tick = 0, game = null } = {}) {
  const { painter, drawn } = pictureRecorder();
  const air = { effect: { loops: [loop] }, tick, cameraX: 0, zoneLeft: 0, sprites, game };
  drawLoops(painter, air);

  return drawn;
}

describe('water falling down a face', () => {
  it('covers every row from its top to its foot once, whatever it has run', () => {
    for (const run of [0, 7, 31, 32, 205]) {
      const slices = fallSlices({ top: 60, foot: 190, height: 32, run });
      const rows = slices.flatMap(({ y, rows: count }) =>
        Array.from({ length: count }, (_, i) => y + i),
      );

      expect(rows).toEqual(Array.from({ length: 130 }, (_, i) => 60 + i));
      expect(slices.every(({ sourceY, rows: count }) => sourceY + count <= 32)).toBe(true);
    }
  });

  it('runs down: the row of the picture at its top moves up through the picture', () => {
    const topRow = (run) => fallSlices({ top: 60, foot: 190, height: 32, run })[0].sourceY;

    expect([topRow(1), topRow(3)]).toEqual([31, 29]);
  });

  it('ends in its foam on its floor, or on the water that has risen over it', () => {
    const foamOf = (game) => drawnBy(fall, { game }).find(({ name }) => name === 'foam-0');

    expect(foamOf(null)).toMatchObject({ x: 93, y: 190 - 8 + 2 });
    expect(foamOf(poolGame(170)).y).toBe(170 - 8 + 2);
    expect(foamOf(poolGame(200)).y).toBe(190 - 8 + 2);
  });

  it('keeps its own floor on a far layer, whatever the road floods', () => {
    const far = { ...fall, parallax: 0.3 };

    expect(fallFoot(far, { game: poolGame(100) })).toBe(190);
    expect(fallFoot({ ...far, fall: {} }, { game: null })).toBe(216);
  });

  it("keeps its own floor down the outside of a full pool's wall", () => {
    const outside = { ...fall, fall: { ...fall.fall, outside: true } };

    expect(fallFoot(outside, { game: poolGame(100) })).toBe(190);
  });

  it('is gone once the water stands over its top', () => {
    expect(drawnBy(fall, { game: poolGame(50) })).toEqual([]);
  });

  it('spills over its lip', () => {
    const spilling = { ...fall, fall: { to: 190, lip: { frames: ['lip'], sink: 1 } } };

    expect(drawnBy(spilling).at(-1)).toMatchObject({ name: 'lip', x: 95, y: 60 - 4 + 1 });
  });
});
