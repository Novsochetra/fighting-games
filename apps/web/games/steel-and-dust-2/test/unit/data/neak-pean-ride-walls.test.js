import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { NP_HOIST } from '../../../src/data/backdrops/neak-pean-hoist.js';
import { NP_WELL } from '../../../src/data/backdrops/neak-pean-well.js';
import { POOLS_SCENE } from '../../../src/data/backdrops/neak-pean-scene-pools.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { rideLayout, ropeSkyRow } from '../../../src/render/ride/ride-layout.js';
import { ceilingRow, isInTicks } from '../../../src/render/ride/shaft-windows.js';
import { layerTopOf } from '../../../src/render/ride/shaft.js';
import { isOverhead } from '../../../src/render/scene/ride-layers.js';
import { readPngAlpha } from '../../support/png-alpha.js';
import { pngSize } from '../../support/png-size.js';

const mission = MISSIONS.find((one) => one.theme === 'neakPean');
const folder = fileURLToPath(new URL('../../../assets/backdrops/neak-pean/', import.meta.url));
const sizeOf = (name) => pngSize(`${folder}${name}.png`);
// the columns and the rows of each wall the wicks are painted at: the galleries' candles and lamp, and
// the well's two candles, the lamp in its drain's mouth and its bowl
const WICKS = {
  npHoist: [
    [237, 331],
    [241, 328],
    [438, 331],
  ],
  npWell: [
    [148, 299],
    [233, 532],
    [248, 790],
    [260, 272],
  ],
};
// and the ones its little falls come out at, the well's two stone spouts; the hoist has none
const SLOTS = {
  npHoist: [],
  npWell: [
    [84, 350],
    [84, 581],
  ],
};
const RIDES = [
  ['npHoist', NP_HOIST, 'pools', 'ride/np-hoist-shaft'],
  ['npWell', NP_WELL, 'conduit', 'ride/np-well-shaft'],
];

function rideAt(scene, time) {
  const { exit } = mission.zones.find((zone) => zone.scene === scene);

  return { ...exit, time, length: exit.ride, from: { floor: 0 }, to: { floor: 0 } };
}

// a shaft that fills hangs its flames and its falls on the wall by the wall's own rows
const WICKS_OR_SLOTS = new Set([undefined, 'burns', 'pours']);

function topOf(layer, layout) {
  const image = sizeOf(layer.name);
  const loaded = { ...layer, picture: { ready: true, image } };

  return layerTopOf({ shaft: { layers: [loaded] } }, layout, layer.name);
}

describe.each(RIDES)('the wall of %s', (name, art, scene, wallName) => {
  const layers = art.shaft.layers;
  const wall = layers.find((layer) => layer.name === wallName);
  // where on the wall each of a kind of layer stands, whatever the ride has scrolled
  // (what plays over the zone left, as the pit's own falls do, is not of the wall)
  const spots = (kind, time) => {
    const layout = rideLayout(rideAt(scene, time), art);
    const wallTop = topOf(wall, layout);

    return layers
      .filter(
        (layer) =>
          kind.test(layer.name) &&
          WICKS_OR_SLOTS.has(layer.wet) &&
          !layer.front &&
          (layer.wet || !layer.join),
      )
      .map((layer) => [layer.x - (wall.x ?? 0), layer.row ?? topOf(layer, layout) - wallTop]);
  };

  it.each([0, 140, 300])('stands every flame on its wick at tick %i', (time) => {
    expect(spots(/np-flame-0$/, time)).toEqual(WICKS[name].map(([x, row]) => [x - 2, row - 10]));
  });

  it.each([0, 300])('spills every fall from its slot at tick %i', (time) => {
    expect(spots(/np-(fall|pour)-0$/, time)).toEqual(SLOTS[name].map(([x, row]) => [x - 5, row]));
  });
});

// bent over a lip at its head and broken on a stone at its foot, a thread between them
function fallsFromLipToStone({ width, height, alpha }) {
  const wide = (y) => Array.from({ length: width }, (_, x) => alpha(x, y) > 0).filter(Boolean);
  const [head, body, foot] = [8, height / 2, height - 6].map((y) => wide(Math.round(y)).length);

  return head > 2 * body && foot > 2 * body;
}

describe('the pool bed the hoist breaks through', () => {
  const { layers } = NP_HOIST.shaft;
  const beds = layers.filter(({ name }) => name.startsWith('ride/np-hoist-bed-'));

  it('stands whole, breaks in steps while the ride braces and then stays open', () => {
    const [breaking, open] = beds;
    const { exit } = mission.zones.find((zone) => zone.scene === 'pools');

    expect(beds).toHaveLength(2);
    expect(breaking.ticks[0]).toBeGreaterThan(0);
    expect(breaking.frames).toHaveLength(3);
    expect(breaking.ticks[1] - breaking.ticks[0]).toBe(3 * breaking.period);
    expect(open.ticks).toEqual([breaking.ticks[1], Infinity]);
    expect(breaking.ticks[1]).toBeLessThanOrEqual(exit.brace);
  });

  it('lets the pool in over its broken lip, once it is open and no sooner', () => {
    const spills = layers.filter(({ name }) => name === 'ride/np-spill-0');
    const [spill] = spills;
    const sheets = spill.frames.map((name) => readPngAlpha(`${folder}${name}.png`));

    expect(spills).toHaveLength(1);
    expect(spill.ticks[0]).toBe(beds[1].ticks[0]);
    expect(sheets.every(fallsFromLipToStone)).toBe(true);
  });
});

describe('the water in the hoist', () => {
  it('drips from the mouth of the buried bell, and falls nowhere else', () => {
    const water = NP_HOIST.shaft.layers.filter(({ name }) => /np-(pour|fall|drip)-0$/.test(name));

    expect(water.map(({ name }) => name)).toEqual(['ride/np-drip-0']);
    expect(water[0].x - NP_HOIST.shaft.layers[0].x).toBe(424);
    expect(water[0].from).toBe(555);
  });
});

describe('the cradle of the hoist', () => {
  it('hangs by ropes that run off the top of the screen on every tick of the ride', () => {
    const { exit } = mission.zones.find((zone) => zone.scene === 'pools');

    for (let time = 0; time <= exit.ride; time++) {
      const layout = rideLayout(rideAt('pools', time), NP_HOIST);

      expect(ropeSkyRow(NP_HOIST.carrier, { layout, offsetY: 0 })).toBeLessThanOrEqual(0);
    }
  });
});

function hangs({ width, height, alpha }) {
  const painted = (y) => Array.from({ length: width }, (_, x) => x).some((x) => alpha(x, y) > 0);
  const lower = Array.from({ length: height / 2 }, (_, i) => height - 1 - i);

  return painted(0) && !lower.some(painted);
}

describe('the pools as the hoist sets off', () => {
  it('lift the leaves that hang over them out of the top, never down through the picture', () => {
    const hung = POOLS_SCENE.fronts.filter(({ name }) =>
      hangs(readPngAlpha(`${folder}${name}.png`)),
    );

    expect(hung.map(({ name }) => name)).toEqual(['pool-canopy']);
    expect(hung.every((layer) => isOverhead(layer, NP_HOIST.overhead))).toBe(true);
  });
});

describe('the water and the sluice of the old well', () => {
  const named = (name) => NP_WELL.shaft.layers.find((layer) => layer.name === `ride/np-${name}`);

  it('never lays its water over the island coming down, and leaves none as the raft lands', () => {
    const { exit } = mission.zones.find((zone) => zone.scene === 'conduit');
    const tide = named('tide-0');

    for (let time = 0; time <= exit.ride; time++) {
      const layout = rideLayout(rideAt('conduit', time), NP_WELL);
      const island = layout.scroll - layout.shaftHeight;

      expect(ceilingRow(tide, layout), `tick ${time}`).toBeGreaterThanOrEqual(island);
    }

    expect(ceilingRow(tide, rideLayout(rideAt('conduit', exit.ride), NP_WELL))).toBeGreaterThan(
      216,
    );
  });

  it('hauls the gate up in three steps before the raft stirs', () => {
    const { exit } = mission.zones.find((zone) => zone.scene === 'conduit');
    const shown = (time) =>
      [1, 2, 3].filter((step) =>
        isInTicks(named(`sluice-${step}`), rideLayout(rideAt('conduit', time), NP_WELL)),
      );

    expect([0, 12, 20, exit.brace].map(shown)).toEqual([[], [1], [2], [3]]);
  });
});
