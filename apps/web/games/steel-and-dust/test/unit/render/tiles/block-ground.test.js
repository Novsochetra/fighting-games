import { describe, expect, it } from 'vitest';
import { VIEW_HEIGHT } from '../../../../src/config.js';
import { CLIFF_ROAD } from '../../../../src/data/missions/specs/18-bokor-road.js';
import { drawBlockGround } from '../../../../src/render/tiles/block-ground.js';
import { groundAt } from '../../../../src/sim/stage/terrain.js';
import { buildTerrain } from '../../../support/terrain-game.js';

const equal = (drawn, wanted) => JSON.stringify(drawn) === JSON.stringify(wanted);

const TILE = { width: 32, height: 32 };
const SHADING = { color: 'shade' };

function lay(terrain, masses = []) {
  const parts = [];
  const borders = [];
  const context = {
    drawImage: (...args) => {
      const [, sx, sy, width, height, x, y, toWidth, toHeight] = args;
      const isBorder = width === 1 && height === 1;
      if (isBorder) {
        borders.push({ sx, sy, x, y, width: toWidth, height: toHeight });
        return;
      }

      parts.push({ sx, sy, width, height, x, y });
    },

    fillRect() {},
  };

  drawBlockGround(context, TILE, { terrain, masses, from: 0, to: 1152, shading: SHADING });

  return { parts, borders };
}

const line = (x, y, width, height) => ({ sx: 0, sy: 0, x, y, width, height });
const cellOf = ({ x, y }) => ({ x: x - (x % 8), y: y - (y % 8) });
const covers = (rects, [px, py]) =>
  rects.some(({ x, y, width, height }) => px >= x && px < x + width && py >= y && py < y + height);

describe('Cliff Road laid from its one tile', () => {
  const terrain = buildTerrain({ ground: CLIFF_ROAD.ground });
  const { parts, borders } = lay(terrain);

  it('lays every part from inside the tile at its place in the world', () => {
    expect(parts.every(({ sx, sy, width, height }) => sx + width <= 32 && sy + height <= 32)).toBe(
      true,
    );
    expect(parts.every(({ sx, sy, x, y }) => sx === x % 32 && sy === y % 32)).toBe(true);
  });

  it('draws the ground to the walk line of every column, no higher and no lower', () => {
    const tops = new Map();
    parts.map(cellOf).forEach(({ x, y }) => tops.set(x, Math.min(tops.get(x) ?? Infinity, y)));

    for (let x = 0; x < 1152; x += 8) {
      expect(tops.get(x), `x ${x}`).toBe(Math.min(groundAt(terrain, x + 4), VIEW_HEIGHT));
    }
  });

  it('borders the walk line and the riser of a step in the tile’s mortar', () => {
    const top = groundAt(terrain, 300);
    const has = (wanted) => borders.some((drawn) => equal(drawn, wanted));

    expect(has(line(296, top, 8, 1))).toBe(true);
    expect(has(line(288, top + 1, 1, 7))).toBe(true);
  });
});

describe('a block over open air', () => {
  const terrain = buildTerrain({ ground: [] });
  const { parts, borders } = lay(terrain, [{ from: 96, to: 120, top: 120, bottom: 136 }]);
  const has = (wanted) => borders.some((drawn) => equal(drawn, wanted));
  const outline = [...parts, ...borders];

  it('is the tile bordered in its mortar on all four sides', () => {
    expect(has(line(104, 120, 8, 1))).toBe(true);
    expect(has(line(104, 136, 8, 1))).toBe(true);
    expect(has(line(96, 128, 1, 8))).toBe(true);
    expect(has(line(120, 128, 1, 8))).toBe(true);
  });

  it('rounds its four corners, leaving each corner pixel of its outline out', () => {
    const corners = [
      [96, 120],
      [120, 120],
      [96, 136],
      [120, 136],
    ];

    corners.forEach((corner) => expect(covers(outline, corner), `${corner}`).toBe(false));
    expect(covers(borders, [97, 121])).toBe(true);
    expect(covers(borders, [119, 135])).toBe(true);
  });

  it('draws no line between two of its own cells', () => {
    expect(has(line(104, 120, 1, 8))).toBe(false);
    expect(has(line(104, 128, 8, 1))).toBe(false);
  });
});
