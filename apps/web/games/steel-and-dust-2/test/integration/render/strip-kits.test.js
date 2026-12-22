import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { GROUND_Y, VIEW_HEIGHT } from '../../../src/config.js';
import { layoutTerrain } from '../../../src/data/missions/terrain.js';
import { layoutZoneTiles } from '../../../src/data/missions/tile-layout.js';
import { loadTileKits } from '../../../src/render/tiles/tile-kits.js';
import { drawTileStretches, tileStretches } from '../../../src/render/tiles/tile-stretches.js';
import { FakeImage } from '../../support/fake-image.js';
import { pngSize } from '../../support/png-size.js';
import { RecordingCanvas } from '../../support/recording-canvas.js';

const kit = (name) => ({
  name,
  autotile: true,
  strip: true,
  fringe: true,
  depthShade: 1,
  depthMax: 0.3,
  shade: name,
});

// a bank of clay hollow over the water, a gap, a lower way under an upper one, then a timber deck
const pad = 4;
const at = (block) => block * 16 + pad;
const BANK = {
  tiles: 'pd-fields',
  ground: [
    [-300, 0],
    [at(2), 0],
    [at(2), 48],
    [at(26), 48],
    [at(26), 0],
    [at(36), 0],
    [at(36), 48],
    [918, 48],
  ],
  moats: [[at(20), at(23), 'pool']],
  hollows: [
    [at(4), at(8), 24],
    [at(8), at(12), 32],
  ],
  backs: [
    [at(4), at(8), 40, -32],
    [at(26), at(36), 40, 0],
  ],
  blocks: [[at(26), at(36), 48, 32]],
  platforms: [{ at: at(26), width: 160, top: 48, kind: 'tile', bare: true, roof: true }],
  dress: [[at(6), 'root', 'hang']],
};
const DECK = {
  tiles: 'pd-village',
  ground: [
    [-150, 48],
    [384, 48],
  ],
};
const WALLS = [
  { left: 300, right: 1068 },
  { left: 1368, right: 1752 },
];
const mission = {
  length: 1752,
  zones: [BANK, DECK].map((spec, i) => ({ ...WALLS[i], tiles: layoutZoneTiles(spec, WALLS[i]) })),
  terrain: layoutTerrain([BANK, DECK], WALLS, 1752),
};
const LEFT = 300;
const FILL = pngSize(
  join(import.meta.dirname, '../../../assets/backdrops/phnom-da/fill-pd-fields.png'),
).width;

const DRAW = /^drawImage\((?:img\()?([\w-]+)(?:\.png\))?,(.*)\)$/;

const drawsOf = (canvas) =>
  (canvas.recording?.log ?? [])
    .map((call) => call.match(DRAW))
    .filter(Boolean)
    .map(([, file, args]) => ({ file, args: args.split(',').map(Number) }))
    .filter(({ args }) => args.length === 8);

function draw(cameraX) {
  // a sheet has no size once it is let go, so the one it was made with is kept
  const made = [];
  const createCanvas = (width, height) => {
    const canvas = Object.assign(new RecordingCanvas(), { width, height });
    made.push({ canvas, height });

    return canvas;
  };
  const tiles = loadTileKits(
    { createImage: () => new FakeImage(), createCanvas, baseUrl: '' },
    {
      folder: 'phnom-da',
      tileKits: [kit('pd-fields'), kit('pd-village')],
      dress: { root: { file: 'fringe-pd-fields' } },
    },
  );
  const { terrain } = mission;
  const stretches = tileStretches(mission, tiles, cameraX);
  const context = createCanvas(384, VIEW_HEIGHT).getContext('2d');
  const look = { shade: { color: 'grey', kits: {} }, tick: 0, fighters: [], holes: [] };
  drawTileStretches({ context }, { stretches, terrain, tiles, cameraX, look });

  const ground = made
    .filter(({ height }) => height > VIEW_HEIGHT * 2)
    .map(({ canvas }) => canvas)
    .filter((canvas) => drawsOf(canvas).some(({ args }) => args[3] <= 8));

  return {
    stretches,
    sheets: ground.map(drawsOf),
    log: ground.flatMap((sheet) => sheet.recording.log),
  };
}

const inBox = ([, , , , x, y], { from, to, top, bottom }) =>
  x >= from && x < to && y >= top && y < bottom;

describe('a zone laid from strip kits', () => {
  const { stretches, sheets } = draw(LEFT);
  const [bank] = sheets;

  it('lays every fill on the world’s own pixels, on sheets of their own', () => {
    const fills = bank.filter(({ file }) => file === 'fill-pd-fields');

    expect(stretches).toHaveLength(1);
    expect(fills.length).toBeGreaterThan(500);
    expect(fills.every(({ args: [sx, , , , x] }) => (x - sx) % FILL === 0)).toBe(true);
  });

  it('opens the ground under its walk line where it is hollow, down past the screen', () => {
    const box = { from: LEFT + at(4), to: LEFT + at(8), top: GROUND_Y - 24, bottom: VIEW_HEIGHT };
    const solid = { ...box, from: LEFT + at(12), to: LEFT + at(19) };
    const pieces = bank.filter(({ file }) => !file.startsWith('fringe'));

    expect(pieces.filter(({ args }) => inBox(args, box))).toEqual([]);
    expect(pieces.filter(({ args }) => inBox(args, solid)).length).toBeGreaterThan(0);
  });

  it('hangs its strip under a hollow and closes the bank at the water with its own sides', () => {
    const under = bank.filter(
      ({ file, args }) => file.startsWith('fringe') && args[4] < LEFT + at(8),
    );
    const face = { from: LEFT + at(19), to: LEFT + at(20), top: GROUND_Y, bottom: VIEW_HEIGHT };
    const sides = bank.filter(({ file, args }) => file.startsWith('kit') && inBox(args, face));

    expect(new Set(under.map(({ args }) => args[5]))).toContain(GROUND_Y - 24 - 5);
    expect(sides.length).toBeGreaterThan(0);
    expect(sides.every(({ args: [sx, sy] }) => sx >= 96 && sy >= 32 && sy < 48)).toBe(true);
  });

  it('hangs a piece from the underside of the hollow over its spot', () => {
    const [stretch] = stretches;
    const [root] = stretch.zone.tiles.dress;

    expect(root).toMatchObject({ on: 'hang', x: LEFT + at(6) });
    expect(stretch.zone.tiles.hollows[0].bottom).toBe(GROUND_Y - 24);
  });
});

describe('two zones of two strip kits', () => {
  it('meet in stones of both on the line between them, each stretch holding the other’s', () => {
    const { stretches, sheets } = draw(mission.zones[0].right - 40);
    const line = 1216;

    expect(stretches).toHaveLength(2);
    expect(sheets).toHaveLength(2);
    sheets.forEach((sheet) => {
      const near = sheet.filter(({ args }) => Math.abs(args[4] - line) <= 16);
      const files = new Set(near.map(({ file }) => file));

      expect(files).toContain('fill-pd-fields');
      expect(files).toContain('fill-pd-village');
    });
  });
});
