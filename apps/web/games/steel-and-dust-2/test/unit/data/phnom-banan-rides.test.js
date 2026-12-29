import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../src/config.js';
import {
  PB_FALL,
  PB_FALL_DRESS,
  PB_FALL_FX,
} from '../../../src/data/backdrops/phnom-banan-fall.js';
import { PHNOM_BANAN_FX } from '../../../src/data/backdrops/phnom-banan-fx.js';
import {
  PB_HOIST,
  PB_HOIST_DRESS,
  PB_RIDE_FX,
} from '../../../src/data/backdrops/phnom-banan-hoist.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import {
  DEEP_EXIT,
  DEEP_EXIT_DRESS,
  SHRINE_EXIT,
  TOWERS_ARRIVAL_DRESS,
} from '../../../src/data/missions/specs/26-phnom-banan-exits.js';
import { weightTop } from '../../../src/render/ride/passing-weight.js';
import { rideLayout } from '../../../src/render/ride/ride-layout.js';
import { rowOnScreen } from '../../../src/render/ride/ride-lurkers.js';
import { TILE } from '../../../src/render/tiles/tile-cells.js';
import { floorAt } from '../../../src/sim/stage/ride.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { pngSize } from '../../support/png-size.js';

const mission = MISSIONS.find((one) => one.theme === 'phnomBanan');
const folder = fileURLToPath(new URL('../../../assets/backdrops/phnom-banan/', import.meta.url));
const sizeOf = (name) => pngSize(`${folder}${name}.png`);
const zoneOf = (art) => mission.zones.find((zone) => zone.exit?.art === art);

function rideAt(art, time) {
  const { exit } = zoneOf(art);
  const middle = exit.x + exit.width / 2;

  return {
    ...exit,
    time,
    length: exit.ride,
    from: { floor: floorAt(mission.terrain, middle) },
    to: { floor: floorAt(mission.terrain, middle + exit.shift) },
  };
}

describe.each([
  ['pbFall', PB_FALL, 'ride/pb-fall-wall'],
  ['pbHoist', PB_HOIST, 'ride/pb-hoist-wall'],
])('the way of %s', (art, ride, wallName) => {
  const { exit } = zoneOf(art);
  const wall = ride.shaft.layers.find(({ name }) => name === wallName);
  const size = sizeOf(wallName);

  it('covers the screen from where it sets off to where it lands', () => {
    const starts = exit.x + exit.width / 2 - exit.fromCameraX;
    const lands = exit.x + exit.shift + exit.width / 2 - exit.toCameraX;
    for (const aside of [0, starts - lands]) {
      expect(wall.x + aside).toBeLessThanOrEqual(0);
      expect(wall.x + aside + size.width).toBeGreaterThanOrEqual(VIEW_WIDTH);
    }
  });

  it('is tall enough for its shaft, and more only where a zone hides it', () => {
    expect(size.height - Math.abs(wall.from ?? 0)).toBeGreaterThanOrEqual(ride.shaft.height);
  });

  it('sets off from level ground and lands on level ground', () => {
    for (const left of [exit.x, exit.x + exit.shift]) {
      const floors = Array.from({ length: exit.width }, (_, i) =>
        groundAt(mission.terrain, left + i),
      );

      expect(new Set(floors).size).toBe(1);
    }
  });
});

describe('the fall', () => {
  it('has pieces, bats and a ring that are all over before it lands', () => {
    const falls = SHRINE_EXIT.ride - SHRINE_EXIT.brace;

    expect(PB_FALL.show.bats[1]).toBeLessThan(falls);
    expect(PB_FALL.show.ring.ticks[1]).toBeLessThan(falls);
  });

  it('grows its ring a whole step at a time', () => {
    const { name, steps } = PB_FALL.show.ring;

    expect(sizeOf(`fx/${name}`).height % steps).toBe(0);
  });
});

describe('the hoist', () => {
  it('stops with its deck level with the floor the two raiders wait on', () => {
    const [{ at, seen }] = DEEP_EXIT.fights;
    const { height: shaftHeight } = PB_HOIST.shaft;
    const scroll = Math.round(at * (VIEW_HEIGHT + shaftHeight));
    const sill = rowOnScreen(PB_HOIST.lurk.row, { scroll, shaftHeight, direction: 1 });

    expect(seen).toBe(true);
    expect(Math.abs(sill - DEEP_EXIT.midFloor)).toBeLessThanOrEqual(1);
  });

  it('meets its counterweight half way, after the fight', () => {
    const { at } = PB_HOIST.show.weight;
    const layout = { progress: at, travel: 1256 };

    expect(at).toBeGreaterThan(DEEP_EXIT.fights[0].at);
    expect(Math.abs(at - 0.5)).toBeLessThan(0.05);
    expect(weightTop(PB_HOIST.show.weight, layout)).toBe(PB_HOIST.show.weight.level);
  });

  it('gives the bats some seconds, the last of them gone as it lands', () => {
    const { lasts, last } = PB_HOIST.show;

    expect(lasts - last).toBeGreaterThan(5 * 60);
    expect(last).toBeGreaterThan(60);
  });

  it('ends the summit’s own ground at the foot of its screen, where the painted well goes on', () => {
    const { to } = rideAt('pbHoist', DEEP_EXIT.ride);

    expect(to.floor + PB_HOIST.kitCourses * TILE).toBe(VIEW_HEIGHT);
  });

  it('brings its rim onto the screen only in the last of the way, and slowly', () => {
    const rises = [0, 1, 2].map(
      (second) => rideLayout(rideAt('pbHoist', DEEP_EXIT.ride - second * 60), PB_HOIST).scroll,
    );

    expect(rises[0] - rises[1]).toBeLessThan(60);
    expect(rises[1] - rises[2]).toBeLessThan(120);
  });
});

describe('the pictures of both', () => {
  const dress = { ...PB_FALL_DRESS, ...PB_HOIST_DRESS };

  it('has every effect of the shows on disk and loaded with the road', () => {
    for (const name of [...PB_FALL_FX, ...PB_RIDE_FX]) {
      expect(PHNOM_BANAN_FX).toContain(name);
      expect(sizeOf(`fx/${name}`).width, name).toBeGreaterThan(0);
    }
  });

  it('places every piece of dressing it names, and no other', () => {
    const placed = [...DEEP_EXIT_DRESS, ...TOWERS_ARRIVAL_DRESS].map(([, piece]) => piece);

    expect(placed.sort()).toEqual(Object.keys(dress).sort());
    for (const { file } of Object.values(dress)) {
      expect(sizeOf(file).width, file).toBeGreaterThan(0);
    }
  });

  it('has a picture on disk for every layer and every frame', () => {
    const { frames } = PB_HOIST.carrier;
    const layers = [...PB_FALL.shaft.layers, ...PB_HOIST.shaft.layers];
    const names = [...frames, ...layers].flatMap(({ name, frames: more = [] }) => [name, ...more]);

    for (const name of new Set(names)) {
      expect(sizeOf(name).width, name).toBeGreaterThan(0);
    }
  });
});
