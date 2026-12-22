import { describe, expect, it } from 'vitest';
import { FX_COLORS } from '../../../../src/art/fx-colors.js';
import { SAMBOR_PREI_KUK_TOPPLES } from '../../../../src/data/backdrops/sambor-prei-kuk-topples.js';
import { layoutTerrain } from '../../../../src/data/missions/terrain.js';
import { TOPPLE, toppleProgress } from '../../../../src/data/topples.js';
import { createPainter } from '../../../../src/render/painter.js';
import { loadTopples, topplePieces } from '../../../../src/render/scene/topple-art.js';
import { insideCrown, overShare } from '../../../../src/render/scene/topple-over.js';
import { lodged } from '../../../../src/render/scene/topple-shores.js';
import {
  drawFallingTopples,
  drawTopples,
  fallFrame,
  toppleFrame,
} from '../../../../src/render/scene/topples.js';
import { FakeImage } from '../../../support/fake-image.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const loaders = { createImage: () => new FakeImage(), baseUrl: '' };
const SPEC = { folder: 'sambor-prei-kuk', topples: SAMBOR_PREI_KUK_TOPPLES };
const topples = loadTopples(loaders, SPEC);
const terrain = layoutTerrain([{ ground: [[0, 0]] }], [{ left: 0, right: 1200 }], 1200);

const tower = (changes) => ({
  x: 300,
  y: 120,
  length: 128,
  look: 'tower',
  deck: 'spTowerBridge',
  direction: 1,
  state: 'standing',
  time: 0,
  shores: [{ x: 340, y: 184, standing: true, time: 0 }],
  ...changes,
});

function record(draw, topple, cameraX = 100) {
  const { context, log } = createRecordingContext(null);
  const game = { tickCount: 8, missionIndex: 0, terrain, topples: [topple] };
  draw(createPainter(context), { game, topples, cameraX });

  return log;
}

const drawn = (log, file) => log.filter((line) => line.startsWith(`drawImage(img(${file}.png)`));
const frameOf = (log, look) =>
  Number(drawn(log, topples[look].file.split('/').at(-1))[0].split(',')[1]) /
  topples[look].frame[0];

describe('the picture of a thing that falls', () => {
  const art = SAMBOR_PREI_KUK_TOPPLES.tower;

  it('stands, leans, gives way in two, then goes over by the angle it has reached', () => {
    const frames = [
      { state: 'standing', time: 0 },
      { state: 'leaning', time: 3 },
      { state: 'giving', time: 0 },
      { state: 'giving', time: TOPPLE.give - 1 },
      { state: 'falling', time: 0 },
      { state: 'falling', time: TOPPLE.fall - 1 },
    ].map((topple) => toppleFrame(topple, art));

    expect(frames).toEqual([0, 1, 2, 3, 4, 3 + art.fall.length]);
  });

  it('shows every frame of its fall, in order, slow at first and then all at once', () => {
    const shown = Array.from({ length: TOPPLE.fall }, (_, time) =>
      toppleFrame({ state: 'falling', time }, art),
    );
    const held = (frame) => shown.filter((each) => each === frame).length;

    expect(new Set(shown).size).toBe(art.fall.length);
    expect(shown).toEqual([...shown].sort((first, second) => first - second));
    expect(held(4)).toBeGreaterThan(held(3 + art.fall.length));
    expect(fallFrame(art, 0)).toBe(4);
    expect(toppleProgress({ state: 'falling', time: TOPPLE.fall })).toBe(1);
  });
});

describe('a thing to fell on the road', () => {
  it('is drawn behind the fighters till it falls, then over them, never turned by the canvas', () => {
    const standing = tower();
    const falling = tower({ state: 'falling', time: TOPPLE.fall - 1 });

    expect(frameOf(record(drawTopples, standing), 'tower')).toBe(0);
    expect(record(drawFallingTopples, standing)).toEqual([]);
    expect(drawn(record(drawTopples, falling), 'sp-tower')).toEqual([]);
    expect(frameOf(record(drawFallingTopples, falling), 'tower')).toBeGreaterThan(8);
    expect(record(drawFallingTopples, falling).some((line) => line.includes('rotate'))).toBe(false);
  });

  it('warns whoever is under it once it leans, and never before', () => {
    const warns = (state) =>
      record(drawTopples, tower({ state })).includes(`fillStyle=${FX_COLORS.dangerLight}`);

    expect(['standing', 'leaning', 'giving', 'falling'].map(warns)).toEqual([
      false,
      true,
      true,
      true,
    ]);
  });

  it('draws nothing out of sight, nor on a road with nothing to fell', () => {
    expect(record(drawTopples, tower(), 900)).toEqual([]);
    expect(record(drawFallingTopples, tower({ state: 'falling' }), 900)).toEqual([]);

    const { context, log } = createRecordingContext(null);
    drawTopples(createPainter(context), { game: { terrain, tickCount: 0 }, topples: null });

    expect(log).toEqual([]);
  });

  it('lies as rubble where it left no bridge; a bridge is drawn with the decks', () => {
    const down = { state: 'down', shores: [] };
    const pier = record(drawTopples, tower({ ...down, look: 'terracePier', deck: null }));

    expect(drawn(pier, 'sp-terrace-rubble')).toHaveLength(1);
    expect(record(drawTopples, tower(down))).toEqual([]);
  });

  it('comes down onto the ground, though its foot stands a tread over that', () => {
    const heightOf = (changes) => {
      const pier = tower({ look: 'terracePier', deck: null, y: 176, shores: [], ...changes });
      const [line] = drawn(record(drawFallingTopples, pier), 'sp-terrace-pier');

      return Number(line.split(',').at(-3));
    };
    const [start, end] = [0, TOPPLE.fall].map((time) => heightOf({ state: 'falling', time }));

    expect(end - start).toBe(8);
  });

  it('is turned round where it falls left, from the strip lit for that', () => {
    const pier = tower({ look: 'terracePier', deck: null });
    const left = record(drawTopples, { ...pier, direction: -1 });

    expect(left.some((line) => line.startsWith('scale(-1,1'))).toBe(true);
    expect(drawn(left, 'sp-terrace-pier-left')).toHaveLength(1);
    expect(drawn(record(drawTopples, pier), 'sp-terrace-pier-left')).toEqual([]);
  });

  it('leans on a shore of its own where it falls left, its sun on the same side', () => {
    const pier = tower({ look: 'terracePier', deck: null });
    const left = record(drawTopples, { ...pier, direction: -1 });

    expect(drawn(left, 'sp-terrace-shore-left')).toHaveLength(1);
    expect(drawn(left, 'sp-terrace-shore')).toEqual([]);
    expect(drawn(record(drawTopples, pier), 'sp-terrace-shore')).toHaveLength(1);
  });

  it('lies as rubble of its own where it fell left', () => {
    const down = { state: 'down', shores: [], deck: null };
    const fallen = tower({ ...down, look: 'terracePier', direction: -1 });
    const left = record(drawTopples, fallen);

    expect(drawn(left, 'sp-terrace-rubble-left')).toHaveLength(1);
    expect(drawn(left, 'sp-terrace-rubble')).toEqual([]);
  });
});

describe('a falling thing coming out over the fighters', () => {
  const falling = (time) => ({ state: 'falling', time });
  const shares = Array.from({ length: TOPPLE.fall }, (_, time) => overShare(falling(time)));

  // the rows of what is drawn over them, each as far as it reaches back toward its foot
  function crownRows(direction, from) {
    const rows = [];
    const context = { rect: (x, y, width) => rows.push({ x, y, width }) };
    for (const name of ['save', 'beginPath', 'clip', 'restore']) {
      context[name] = () => {};
    }

    insideCrown(context, { x: 300, y: 120, direction, degrees: 30, tall: 80, from }, () => {});

    return rows;
  }

  it('never jumps from behind them to before them: it comes over from its crown to its foot', () => {
    const steps = shares.map((share, i) => share - (shares[i - 1] ?? 0));

    expect(shares[0]).toBe(0);
    expect(shares.at(-1)).toBe(1);
    expect(Math.min(...steps)).toBeGreaterThanOrEqual(0);
    expect(Math.max(...steps)).toBeLessThan(0.2);
    expect(overShare({ state: 'giving', time: 9 })).toBe(0);
  });

  it('is on both sides of them for as long as only its crown is over them', () => {
    const halfway = tower(falling(shares.findIndex((share) => share > 0.4)));

    expect(drawn(record(drawTopples, halfway), 'sp-tower')).toHaveLength(1);
    expect(drawn(record(drawFallingTopples, halfway), 'sp-tower')).toHaveLength(1);
    expect(record(drawFallingTopples, halfway).some((line) => line.startsWith('clip('))).toBe(true);
  });

  it('has its crown alone laid over them, further down it the further it has fallen', () => {
    const widest = (from) => Math.max(...crownRows(1, from).map(({ width }) => width));
    const left = crownRows(-1, 40);

    expect(crownRows(1, 40).every(({ x, y }) => x === Math.round(x) && y === Math.round(y))).toBe(
      true,
    );
    expect(crownRows(1, 0).length).toBeGreaterThanOrEqual(crownRows(1, 70).length);
    expect(widest(0)).toBeGreaterThanOrEqual(widest(70));
    expect(left.every(({ x, width }) => x + width <= 300 + 240)).toBe(true);
  });
});

describe('the timber that shores a leaning thing', () => {
  it('goes over the side of a stump too narrow for it to lie on', () => {
    const ground = [
      [0, 0],
      [330, 32],
      [350, 0],
    ];
    const stump = layoutTerrain([{ ground }], [{ left: 0, right: 1200 }], 1200);
    const down = { x: 340, y: 152, standing: false, time: 40 };

    expect(lodged(down, { terrain: stump, direction: 1 })).toBe(false);
    expect(lodged({ ...down, standing: true }, { terrain: stump, direction: 1 })).toBe(true);
    expect(lodged({ ...down, y: 184 }, { terrain, direction: 1 })).toBe(true);
  });
});

describe('a thing held by timbers of its own', () => {
  const { tower: art } = SAMBOR_PREI_KUK_TOPPLES;
  const [fork, strut] = art.shores.map(({ file }) => file.split('/').at(-1));
  const shores = [324, 356].map((x) => ({ x, y: 200, standing: true, time: 0 }));
  const frameIn = (log, file, [width]) => Number(drawn(log, file)[0].split(',')[1]) / width;

  it('has each of them drawn once, at its own spot', () => {
    const log = record(drawTopples, tower({ shores }));

    expect([drawn(log, fork), drawn(log, strut)].map((lines) => lines.length)).toEqual([1, 1]);
  });

  it('shows the one knocked out going over while the other still stands', () => {
    const [first, second] = shores;
    const log = record(
      drawTopples,
      tower({ shores: [first, { ...second, standing: false, time: 3 }] }),
    );

    expect(frameIn(log, fork, art.shores[0].frame)).toBe(0);
    expect(frameIn(log, strut, art.shores[1].frame)).toBe(1);
  });
});

describe('the pictures of all a road has to fell', () => {
  it('load once each, and the loading screen waits for every one', () => {
    const pieces = topplePieces(loadTopples(loaders, SPEC));

    expect(pieces.every((piece) => piece.ready && piece.settled)).toBe(true);
    // five looks, one of them for falling left too, the shell's two shores and the tower's, the pier's
    // own and its fall off the ledge, the terrace's for each way its piers fall, and a heap of rubble
    // for each way
    expect(pieces).toHaveLength(16);
    expect(loadTopples(loaders, { folder: 'x' })).toBeNull();
    expect(topplePieces(null)).toEqual([]);
  });
});
