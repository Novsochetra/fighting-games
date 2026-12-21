import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { TA_PROHM_DRESS } from '../../../src/data/backdrops/ta-prohm-dress.js';
import { ROOT_TUNNELS } from '../../../src/data/missions/specs/15-ta-prohm-tunnels.js';
import { pngSize } from '../../support/png-size.js';

const FOLDER = new URL('../../../assets/backdrops/ta-prohm/', import.meta.url);
const WALL_PIECES = new Set(['niche-lamp', 'niche-candles', 'candle-shelf', 'candle-shelf-out']);
const FRAME = ['lift-post-l', 'lift-post-r', 'lift-lintel'];
const END_WALL = ROOT_TUNNELS.screens * 384;

const floorAt = (x) => ROOT_TUNNELS.ground.findLast(([from]) => from <= x)[1];

function boxOf([at, name, where]) {
  const file = `${TA_PROHM_DRESS[name].file ?? `dress/${name}`}.png`;
  const { width, height } = pngSize(fileURLToPath(new URL(file, FOLDER)));
  const bottom = floorAt(at) + (typeof where === 'number' ? where : 0);

  return { left: at - width / 2, right: at + width / 2, bottom, top: bottom + height };
}

const boxesOf = (isWanted) => ROOT_TUNNELS.dress.filter(([, name]) => isWanted(name)).map(boxOf);

const touches = ({ left, right, top }, [from, to, , under]) =>
  right > from && left < to && top > under;

const holds = ([from, to, over, under], { left, right, bottom, top }) =>
  left >= from && right <= to && bottom >= under && top <= over;

describe("the walls of Ta Prohm's tunnels, as the notes from the map tour found them", () => {
  it('sets each light and niche whole on one wall, never across the edge of two', () => {
    const pieces = boxesOf((name) => WALL_PIECES.has(name));

    expect(pieces.length).toBeGreaterThan(0);
    for (const piece of pieces) {
      const touched = ROOT_TUNNELS.blocks.filter((block) => touches(piece, block));

      expect(touched.every((block) => holds(block, piece))).toBe(true);
      expect(piece.right).toBeLessThanOrEqual(END_WALL);
    }
  });

  it("stands the lift's frame clear of the stone overhead, as far from it as from the end wall", () => {
    const frame = boxesOf((name) => FRAME.includes(name));
    const left = Math.min(...frame.map((piece) => piece.left));
    const right = Math.max(...frame.map((piece) => piece.right));
    const stone = Math.max(...ROOT_TUNNELS.blocks.map(([, to]) => to));

    expect(frame).toHaveLength(FRAME.length);
    expect(left - stone).toBe(END_WALL - right);
    expect(left).toBeGreaterThanOrEqual(stone);
  });
});
