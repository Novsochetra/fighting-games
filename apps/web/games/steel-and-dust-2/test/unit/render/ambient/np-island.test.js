import { describe, expect, it } from 'vitest';
import {
  BOSS_WATER,
  DRAGONFLY,
  EGRETS,
  FOOTINGS,
} from '../../../../src/data/backdrops/neak-pean-air-island-life.js';
import { NEAK_PEAN } from '../../../../src/data/backdrops/neak-pean.js';
import { drawNpIsland } from '../../../../src/render/scene/ambient/np-island/index.js';
import { flownShare } from '../../../../src/render/scene/ambient/np-island/take-off.js';
import { wakeShare } from '../../../../src/render/scene/ambient/np-island/wake.js';
import { soakedCells } from '../../../../src/render/scene/ambient/np-island/wet-stone.js';
import { SLAB_COMES, setSlab } from '../../../../src/sim/hazards/false-naga-slab-back.js';
import { runTicks } from '../../../support/test-game.js';
import { ISLAND, across, atTheIsland, itIsUp } from '../../../support/false-naga-game.js';
import { pictureRecorder, picturesOf } from '../../../support/picture-recorder.js';

const [WAKE, WET_STONE] = BOSS_WATER;
const EGRET = [24, 22];
const FLY = [12, 8];
const RING = [84, 11];
const STONE = [28, 16];
const PIERS = [
  [24, 10],
  [24, 20],
];
const sprites = picturesOf({
  ...Object.fromEntries([...EGRETS.frames, ...EGRETS.stands].map((name) => [name, EGRET])),
  ...Object.fromEntries(DRAGONFLY.frames.map((name) => [name, FLY])),
  ...Object.fromEntries(WAKE.frames.map((name) => [name, RING])),
  ...Object.fromEntries(FOOTINGS.frames.map((name, i) => [name, PIERS[i]])),
  ...Object.fromEntries(FOOTINGS.stones.map((name) => [name, STONE])),
});
const colors = { cisternWater: ['#000', '#111', '#222', '#333'] };

function drawnBy(effect, { game = null, tick = 0 } = {}) {
  const { painter, drawn, rects } = pictureRecorder();
  drawNpIsland(painter, { effect, game, tick, cameraX: 0, zoneLeft: ISLAND.left, sprites, colors });

  return { drawn, rects };
}

const wave = (x) => ({ kind: 'falseNagaWave', x });

describe("the Island's own air", () => {
  it('loads every picture it plays', () => {
    const played = [EGRETS, DRAGONFLY, FOOTINGS, WAKE].flatMap(
      ({ frames, stands = [], stones = [] }) => [...frames, ...stands, ...stones],
    );

    expect(played.filter((name) => !NEAK_PEAN.fx.includes(name))).toEqual([]);
  });
});

describe('the egrets about the paving', () => {
  it('stand in the shallows till the False Naga comes, and are gone once it is up', () => {
    const { game, boss } = atTheIsland();
    const standing = drawnBy(EGRETS, { game }).drawn;

    expect(standing.map(({ name }) => EGRETS.stands.includes(name))).toEqual([true, true]);
    expect(standing.map(({ y }) => y + EGRET[1])).toEqual(EGRETS.birds.map(({ spot }) => spot[1]));

    boss.surfacing = 0;
    expect(drawnBy(EGRETS, { game }).drawn).toEqual([]);
  });

  it('go up one after the other, each turned the way it flies', () => {
    const { game, boss } = atTheIsland();
    boss.surfacing = boss.def.surfaces.ticks - EGRETS.after - 3;
    const [first, second] = drawnBy(EGRETS, { game }).drawn;

    expect(EGRETS.frames).toContain(first.name);
    expect(EGRETS.stands).toContain(second.name);
    expect([first.isFlipped, second.isFlipped]).toEqual([true, true]);
  });

  it('are not back when it has gone', () => {
    const { game } = atTheIsland();
    game.boss = null;
    game.stage.spawnQueue = [];

    expect(flownShare(game, EGRETS)).toBe(1);
  });
});

describe('the dragonfly over the reeds', () => {
  it('darts from reed to reed, and is off after the egrets, not to come back while it fights', () => {
    const { game, boss } = atTheIsland();
    const before = [0, 100, 200].map((tick) => drawnBy(DRAGONFLY, { game, tick }).drawn[0].x);
    expect(new Set(before).size).toBe(3);

    boss.surfacing = boss.def.surfaces.ticks - DRAGONFLY.after - DRAGONFLY.ticks + 1;
    const [leaving] = drawnBy(DRAGONFLY, { game }).drawn;
    expect(leaving.x).toBeGreaterThan(Math.max(...before));

    boss.surfacing = 0;
    expect(drawnBy(DRAGONFLY, { game }).drawn).toEqual([]);
  });
});

describe('its ring on the lake', () => {
  it('lies round it behind the paving, its foot on the paving’s top', () => {
    const { game, boss } = itIsUp();
    const [ring] = drawnBy(WAKE, { game }).drawn;

    expect(wakeShare(game)).toBe(1);
    expect(ring).toMatchObject({ x: boss.x - ISLAND.left - RING[0] / 2, y: 136 - RING[1] });
  });

  it('leaves the open pool to its foam there, and closes as it sinks, swims or leaps', () => {
    expect(wakeShare(itIsUp({ at: 'right' }).game)).toBe(0);

    const { game, boss } = itIsUp();
    boss.pool.sunk = 29;
    expect(wakeShare(game)).toBe(0.5);

    boss.pool.sunk = 0;
    boss.pool.leap = {};
    expect(wakeShare(game)).toBe(0);
    expect(wakeShare({ boss: null })).toBe(0);
  });
});

describe('the paving after a wave of its blades', () => {
  it('is wet where the wave went, and dries', () => {
    const { game } = itIsUp();
    game.projectiles = [wave(across(60))];
    drawnBy(WET_STONE, { game, tick: 100 });
    game.projectiles = [wave(across(120))];
    const wet = drawnBy(WET_STONE, { game, tick: 200 }).rects.map(({ x }) => x);

    expect(Math.min(...wet)).toBeLessThan(60);
    expect(Math.max(...wet)).toBeGreaterThan(120);
    expect(wet.some((x) => x > 80 && x < 100)).toBe(false);

    game.projectiles = [];
    expect(soakedCells(game, 280).size).toBeLessThan(wet.length);
    expect(soakedCells(game, 500).size).toBe(0);
  });

  it('is never wet past its right end, where the pool is', () => {
    const { game } = itIsUp();
    game.projectiles = [wave(across(210))];

    expect(drawnBy(WET_STONE, { game }).rects.every(({ x }) => x <= 201)).toBe(true);
  });
});

describe('the stones of the way the freed water lays', () => {
  const laidBy = (ticks) => {
    const { game, boss } = itIsUp({ hero: 130 });
    boss.pool.slabs = ['npIslePedestalA', 'npIslePedestalB'];
    [0, 1].forEach((i) => setSlab(game, boss, i));
    runTicks(game, ticks);

    return drawnBy(FOOTINGS, { game }).drawn;
  };

  it('stand on piers that come up under them and meet them foot to top', () => {
    const [left, right] = laidBy(SLAB_COMES - 10);
    expect([left.name, right.name]).toEqual(FOOTINGS.frames);

    const drawn = laidBy(SLAB_COMES + 1);
    const at = (name) => drawn.find((one) => one.name === name);
    FOOTINGS.stones.forEach((stone, i) => {
      const [wide] = PIERS[i];

      expect(at(stone)).toMatchObject({ x: 202 + i * 32, y: 144 });
      expect(at(FOOTINGS.frames[i])).toMatchObject({ x: 216 + i * 32 - wide / 2, y: 160 });
    });
  });

  it('are not there till the water brings them, nor on the title', () => {
    expect(drawnBy(FOOTINGS, { game: itIsUp().game }).drawn).toEqual([]);
    expect(drawnBy(FOOTINGS).drawn).toEqual([]);
  });
});
