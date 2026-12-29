import { afterEach, describe, expect, it } from 'vitest';
import { PHNOM_BANAN_STREAM } from '../../../../src/data/backdrops/phnom-banan-stream.js';
import {
  drawStreamBehind,
  drawStreamFar,
  drawStreamFront,
} from '../../../../src/render/scene/bat-stream/draw-stream.js';
import { drawFires, flameOf, swingOf } from '../../../../src/render/scene/bat-stream/fires.js';
import { drawSmokeClouds, smokeDark } from '../../../../src/render/scene/bat-stream/smoke.js';
import { loadBatStream } from '../../../../src/render/scene/bat-stream/stream-art.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { callBatStream } from '../../../../src/sim/hazards/bat-stream.js';
import { leaveSmoke } from '../../../../src/sim/hazards/smoke-clouds.js';
import { updateStreamHazards } from '../../../../src/sim/hazards/stream-hazards.js';
import { createLootGame } from '../../../support/loot-game.js';
import { putOnBatRoad } from '../../../support/bat-road.js';

const MISSION_COUNT = MISSIONS.length;
const burning = { x: 100, kind: 'bowl' };

// a context that keeps what was drawn on it: the picture's name, or `fill`
function recorder() {
  const drawn = [];
  const context = {
    globalAlpha: 1,
    globalCompositeOperation: 'source-over',
    save: () => {},
    restore: () => {},
    clearRect: () => {},
    beginPath: () => {},
    rect: () => {},
    clip: () => {},
    fillRect: () => drawn.push({ name: 'fill' }),

    drawImage: (image, ...args) =>
      drawn.push({ name: image.name, args, blend: context.globalCompositeOperation }),
  };

  return { context, drawn };
}

function artOf() {
  const canvas = recorder();
  const loaders = {
    baseUrl: '',
    createImage: () => ({ width: 60, height: 40 }),

    createCanvas: (width, height) => ({
      name: 'dark',
      width,
      height,
      getContext: () => canvas.context,
    }),
  };
  const art = loadBatStream(loaders, { folder: 'phnom-banan', batStream: PHNOM_BANAN_STREAM });
  for (const [name, sheet] of Object.entries(art.sheets)) {
    sheet.image.name = name;
    sheet.image.onload();
  }

  return { art, cut: canvas.drawn };
}

function crossing(ticks) {
  const { game } = createLootGame();
  const { left } = putOnBatRoad(game);
  callBatStream(game, { lasts: 170 });
  for (let i = 0; i < ticks; i++) {
    updateStreamHazards(game);
  }

  return { game, cameraX: left };
}

const names = ({ drawn }) => drawn.map(({ name }) => name);

afterEach(() => {
  MISSIONS.length = MISSION_COUNT;
});

describe('the flame of a fire', () => {
  it('leans as far as the bats’ wind blows, and flat in any other wind', () => {
    const rowOf = (lean, bows = 0) => flameOf({ ...burning, bows }, { tick: 0, lean }).row;

    expect([rowOf(0), rowOf(0.5), rowOf(1)]).toEqual([0, 1, 2]);
    expect(rowOf(0, 5)).toBe(2);
  });

  it('never burns in step with the next', () => {
    const at = (x) => flameOf({ ...burning, x }, { tick: 0, lean: 0 }).frame;

    expect(at(100)).not.toBe(at(110));
  });

  it('hangs its lantern out to the left before the bats', () => {
    const swings = Array.from({ length: 200 }, (_, tick) => swingOf(burning, { tick, lean: 1 }));

    expect(new Set(swings)).toEqual(new Set([2, 3]));
  });
});

// the dark is filled in bands, thinner toward the floor, before any light is cut out of it
function afterFills(cut) {
  const drawn = names({ drawn: cut });
  const first = drawn.findIndex((name) => name !== 'fill');
  expect(first).toBeGreaterThan(1);

  return drawn.slice(first);
}

describe('a road with bats', () => {
  it('draws only its fires while they sleep', () => {
    const { game } = createLootGame();
    const { left } = putOnBatRoad(game);
    const { art } = artOf();
    const seen = recorder();
    drawStreamFar(seen, art, { game });
    drawStreamBehind(seen, art, { game, cameraX: left });
    drawStreamFront(seen, art, { game, cameraX: left });
    expect(seen.drawn).toEqual([]);

    drawFires(seen, art, { game, cameraX: left });
    expect(names(seen)).toEqual(['fire-glow', 'fire-glow', 'fire-bowl', 'flame-bowl']);
    expect(seen.drawn[0].blend).toBe('lighter');
  });

  it('cuts the dark at every fire', () => {
    const { game, cameraX } = crossing(150);
    const { art, cut } = artOf();
    drawStreamBehind(recorder(), art, { game, cameraX });
    expect(afterFills(cut)).toEqual(['light-hole', 'light-hole']);
  });

  it('lays the whole stream in a couple of dozen blits', () => {
    const { game, cameraX } = crossing(170);
    const { art } = artOf();
    const seen = recorder();
    drawStreamFar(seen, art, { game });
    drawStreamBehind(seen, art, { game, cameraX });
    drawStreamFront(seen, art, { game, cameraX });

    expect(names(seen)[0]).toBe('river-far');
    expect(names(seen).filter((name) => name === 'dark')).toHaveLength(2);
    expect(names(seen)).toContain('river-mid');
    expect(seen.drawn.length).toBeLessThanOrEqual(26);
  });

  it('draws nothing where the road brings no art of its own', () => {
    const { game, cameraX } = crossing(170);
    const seen = recorder();
    leaveSmoke(game, { x: 100, y: 184 });
    drawStreamFar(seen, null, { game });
    drawStreamBehind(seen, null, { game, cameraX });
    drawFires(seen, null, { game, cameraX });
    drawSmokeClouds(seen, null, game);

    expect(seen.drawn).toEqual([]);
    expect(loadBatStream({}, { folder: 'moss' })).toBeNull();
  });
});

describe('the smoke', () => {
  it('stands on the floor where its pot broke', () => {
    const { game } = createLootGame();
    const { art } = artOf();
    const seen = recorder();
    leaveSmoke(game, { x: 300, y: 152 });
    drawSmokeClouds(seen, art, game);

    const [, , , , x, y, width, height] = seen.drawn[0].args;
    expect(x + width / 2).toBe(300);
    expect(y + height).toBeGreaterThanOrEqual(152);
  });

  it('sinks with the light as the bats pour over, though not by a fire', () => {
    const { game, cameraX } = crossing(170);
    const { art } = artOf();
    const seen = recorder();
    const inTheOpen = { x: cameraX + 360, y: 152 };
    leaveSmoke(game, inTheOpen);
    drawSmokeClouds(seen, art, game);

    expect(seen.drawn).toHaveLength(1);
    expect(seen.drawn[0].args[1]).toBe(PHNOM_BANAN_STREAM.smoke.cell[1] * 3);
    expect(smokeDark(game, inTheOpen)).toBe(1);
    expect(smokeDark(game, { x: cameraX + 200 })).toBeLessThan(0.5);
    const edge = [240, 247, 254, 261, 268].map((x) => smokeDark(game, { x: cameraX + x }));
    edge.slice(1).forEach((dark, i) => expect(dark - edge[i]).toBeCloseTo(0.1625, 6));
  });
});
