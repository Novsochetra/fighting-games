import { describe, expect, it } from 'vitest';
import { VIEW_HEIGHT } from '../../../../src/config.js';
import { CLIFF_ROAD } from '../../../../src/data/missions/specs/18-bokor-road.js';
import { drawBlockGround } from '../../../../src/render/tiles/block-ground.js';
import { groundAt } from '../../../../src/sim/stage/terrain.js';
import { buildTerrain } from '../../../support/terrain-game.js';

const equal = (drawn, wanted) => JSON.stringify(drawn) === JSON.stringify(wanted);

const TILE = { width: 32, height: 32 };
const SHADING = { color: 'shade' };

function lay(terrain, masses = [], cap = null) {
  const parts = [];
  const borders = [];
  const caps = [];
  const order = [];
  const context = {
    drawImage: (...args) => {
      const [image, sx, sy, width, height, x, y, toWidth, toHeight] = args;
      const isBorder = width === 1 && height === 1;
      order.push({ isBorder, x, y, width: toWidth, height: toHeight });
      if (image === cap) {
        caps.push({ sx, sy, width, x, y });
        return;
      }

      if (isBorder) {
        borders.push({ sx, sy, x, y, width: toWidth, height: toHeight });
        return;
      }

      parts.push({ sx, sy, width, height, x, y });
    },

    fillRect() {},
  };

  drawBlockGround(context, TILE, { terrain, masses, from: 0, to: 1152, shading: SHADING, cap });

  return { parts, borders, caps, order };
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

// a step one cell high at 96, and a wall rising a cell over it at 104
describe('a step topped by its kit’s cap', () => {
  const terrain = buildTerrain({ ground: [] });
  const masses = [
    { from: 96, to: 112, top: 128, bottom: 136 },
    { from: 104, to: 112, top: 120, bottom: 128 },
  ];
  const laid = lay(terrain, masses, { width: 58, height: 8 });
  const near = (rects) => rects.filter(({ x, y }) => x >= 96 && x <= 112 && y <= 136);
  const [parts, borders, caps] = [laid.parts, laid.borders, laid.caps].map(near);
  const has = (wanted) => borders.some((drawn) => equal(drawn, wanted));

  it('caps every open top with the cap, rounded where it meets the air, and the wall under none', () => {
    expect(caps).toEqual([
      { sx: 32, sy: 0, width: 8, x: 96, y: 128 },
      { sx: 49, sy: 0, width: 9, x: 104, y: 120 },
    ]);
    expect(parts.map(cellOf)).toEqual([{ x: 104, y: 128 }]);
  });

  it('closes the wall beside a cap with a brick end, so the cap never meets half a brick', () => {
    expect(has(line(104, 128, 1, 8))).toBe(true);
    expect(has(line(105, 129, 1, 1))).toBe(true);
    expect(has(line(105, 135, 1, 1))).toBe(true);
  });

  it('borders a capped cell only under it', () => {
    expect(borders.filter(({ x }) => x < 104)).toEqual([line(97, 136, 7, 1)]);
  });
});

// what is seen at a pixel is the last thing drawn over it
const lastOver = (order, point) => order.filter((rect) => covers([rect], point)).at(-1);
const CAP = { width: 58, height: 8 };
const GRASS_CAP = { width: 58, height: 16 };

describe('a capped step left of a wall that rises over it', () => {
  const terrain = buildTerrain({ ground: [] });
  const masses = [
    { from: 96, to: 104, top: 120, bottom: 136 },
    { from: 104, to: 112, top: 128, bottom: 136 },
  ];

  it('keeps the joint’s line, which the cap laid after the wall would cover', () => {
    const { order } = lay(terrain, masses, CAP);

    [129, 132, 135].forEach((y) => expect(lastOver(order, [104, y]).isBorder).toBe(true));
  });
});

describe('a column under a cap with grass blocks', () => {
  const terrain = buildTerrain({ ground: [] });
  const column = { from: 96, to: 104, top: 112, bottom: 136 };

  it('lays a grass block, outline and all, over every cell of an open side under the top', () => {
    const { caps, order } = lay(terrain, [column], GRASS_CAP);
    const grass = caps.filter(({ sy }) => sy === 8);

    expect(grass).toEqual([
      { sx: 0, sy: 8, width: 9, x: 96, y: 120 },
      { sx: 0, sy: 8, width: 9, x: 96, y: 128 },
    ]);
    expect(lastOver(order, [97, 121]).isBorder).toBe(false);
  });

  it('lays none from a cap one cell tall', () => {
    const { caps } = lay(terrain, [column], CAP);

    expect(caps.filter(({ sy }) => sy > 0)).toEqual([]);
  });

  it('closes the stone beside a grass block with a brick end', () => {
    const wide = { from: 96, to: 112, top: 112, bottom: 136 };
    const { borders } = lay(terrain, [wide], GRASS_CAP);
    const has = (wanted) => borders.some((drawn) => equal(drawn, wanted));

    expect(has(line(104, 120, 1, 8))).toBe(true);
    expect(has(line(105, 121, 1, 1))).toBe(true);
  });
});
