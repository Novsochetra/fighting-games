import { describe, expect, it } from 'vitest';
import { buildCave, landOf } from '../../src/land/cave/build.js';
import { gridOf } from '../../src/land/cave/grid.js';
import { CHANNELS } from '../../src/land/cave/light-channels.js';
import { lightAt } from '../../src/land/cave/light-at.js';
import { lightOn } from '../../src/land/cave/indoors.js';
import { CaveSpace } from '../../src/land/cave/space.js';
import { caveHubs } from '../../src/land/ridge/roads.js';
import { along, apart, minus, scale, size, unit } from '../../src/land/vectors.js';
import { ridgeWorld } from '../support/ridge-world.js';

const world = ridgeWorld();
const land = landOf(world).land;
const caves = caveHubs(world.ridges)
  .slice(0, 3)
  .map((hub) => buildCave({ ...world, hub }));
const [cave] = caves;
const { plan, skin } = cave;
const space = new CaveSpace([plan], land);
const eyesIn = (room) => space.floorUnder(room.at) + 1.72;

describe('a cave under a ridge', () => {
  it('has rooms with rock over them, and a way in', () => {
    caves.forEach(({ plan: { rooms, openings } }) => {
      expect(rooms.length).toBeGreaterThan(1);
      expect(openings.length).toBeGreaterThan(0);
      expect(land(unit(rooms[0].at)) - size(rooms[0].at) - rooms[0].tall).toBeGreaterThan(2);
    });
  });

  it('keeps its floors out of the sea', () => {
    const sea = world.planet.radius + world.planet.sea * world.planet.relief;
    caves.forEach(({ plan: { rooms } }) =>
      rooms.forEach((room) => expect(size(room.at)).toBeGreaterThan(sea)),
    );
  });

  it('is the same when it is made again', () => {
    const [hub] = caveHubs(world.ridges);
    expect(buildCave({ ...world, hub }).plan).toEqual(plan);
  });
});

describe('the columns of a cave', () => {
  it('stand in the hall, and none in the pool', () => {
    const wet = caves.map((one) => one.plan).filter(({ pool }) => pool);
    wet.forEach(({ columns, pool, rooms: [hall] }) => {
      const inHall = columns.filter(({ from }) => apart(from, hall.at) < hall.wide);
      expect(inHall.length).toBeGreaterThan(0);
      inHall.forEach(({ from }) => expect(apart(from, pool.at)).toBeGreaterThan(pool.wide));
    });
  });
});

describe('the frost on the land', () => {
  const [aim] = plan.rooms.map(({ up }) => up);
  const frostWith = (changes) =>
    landOf({ ...world, planet: { ...world.planet, ...changes } }).frostAt(aim);

  it('lies only where it is cold and there is water', () => {
    expect(frostWith({ T: 200 })).toBe(1);
    expect(frostWith({ T: 340 })).toBe(0);
    expect(frostWith({ T: 200, water: 0 })).toBe(0);
  });
});

describe('the rock of a cave', () => {
  it('is one skin with no holes: each edge has a face on both sides', () => {
    const open = new Map();
    for (let i = 0; i < skin.faces.length; i += 3) {
      const ids = skin.faces.subarray(i, i + 3);
      ids.forEach((id, corner) => {
        const next = ids[(corner + 1) % 3];
        if (id === next) {
          return;
        }

        const key = Math.min(id, next) * 1e7 + Math.max(id, next);
        open.set(key, (open.get(key) ?? 0) + (id < next ? 1 : -1));
      });
    }

    expect([...open.values()].filter(Boolean)).toHaveLength(0);
  });

  it('faces the air, so it is not seen from inside the stone', () => {
    let good = 0;
    let all = 0;
    for (let id = 0; id < skin.depths.length; id += 97) {
      const at = Array.from(skin.places.subarray(id * 3, id * 3 + 3));
      const out = Array.from(skin.normals.subarray(id * 3, id * 3 + 3));
      good += space.isInside(along(at, out, 1)) || size(along(at, out, 1)) > land(unit(at)) ? 1 : 0;
      all++;
    }

    expect(good / all).toBeGreaterThan(0.95);
  });

  it('has light baked on every point', () => {
    expect(cave.light).toHaveLength(skin.depths.length * CHANNELS);
    expect(cave.light.every(Number.isFinite)).toBe(true);
    expect(cave.light.some((part) => part > 0.2)).toBe(true);
  });
});

describe('the creases of the rock', () => {
  it('are darker than the air beside them', () => {
    const grid = gridOf(plan);
    const creased = Array.from(skin.creases.keys()).filter((id) => skin.creases[id] < 0.8);
    expect(creased.length).toBeGreaterThan(100);
    creased
      .filter((_, i) => i % 40 === 0)
      .forEach((id) => {
        const [at, out] = [skin.places, skin.normals].map((list) =>
          Array.from(list.subarray(id * 3, id * 3 + 3)),
        );
        const beside = lightAt(cave.lit, grid.from(along(at, out, 2.4)))[CHANNELS - 1];
        expect(cave.light[(id + 1) * CHANNELS - 1]).toBeLessThanOrEqual(beside * 0.81);
      });
  });
});

describe('what must stay clear of a cave', () => {
  it('is the way before a mouth, but not the land behind it', () => {
    const mouths = caves.flatMap((one) =>
      one.plan.openings
        .filter(({ kind }) => kind === 'mouth')
        .map((mouth) => ({ mouth, own: new CaveSpace([one.plan], land) })),
    );
    expect(mouths.length).toBeGreaterThan(0);
    mouths.forEach(({ mouth: { at, out }, own }) => {
      expect(own.isInFront(unit(along(at, out, 12)))).toBe(true);
      expect(own.isInFront(unit(along(at, out, -400)))).toBe(false);
    });
  });
});

describe('a player in a cave', () => {
  const [hall] = plan.rooms;
  const up = unit(hall.at);

  it('stands on the floor, under a roof', () => {
    const floor = space.floorUnder(hall.at);
    expect(floor).toBeLessThan(size(hall.at) + 1);
    expect(floor).toBeGreaterThan(size(hall.at) - hall.tall - 4);
    expect(land(up) - floor).toBeGreaterThan(10);
  });

  it('is stopped by the walls on every side', () => {
    const at = scale(up, eyesIn(hall) - 0.85);
    const east = unit([up[1], -up[0], 0]);
    let spot = at;
    for (let i = 0; i < 400; i++) {
      spot = space.besideWalls(along(spot, east, 0.4));
      expect(space.openness(spot)).toBeLessThan(0.1);
    }
  });

  it('stands on the land itself where there is no cave', () => {
    const far = unit([-up[0], up[1], -up[2]]);
    expect(space.floorUnder(scale(far, 5000))).toBe(land(far));
    expect(space.isHole(far)).toBe(false);
  });

  it('may fall in through a hole in the roof', () => {
    const skies = caves.flatMap((one) =>
      one.plan.openings
        .filter(({ kind }) => kind === 'sky')
        .map(({ at }) => ({ at, own: new CaveSpace([one.plan], land) })),
    );
    expect(skies.length).toBeGreaterThan(0);
    skies.forEach(({ at, own }) => {
      const over = scale(unit(at), size(at) + 2);
      expect(own.isHole(unit(at))).toBe(true);
      expect(land(unit(at)) - own.floorUnder(over)).toBeGreaterThan(6);
    });
  });

  it('gets less of the sky than outside', () => {
    const views = {
      caveAt: () => ({ ...cave, grid: gridOf(plan) }),
      isInside: (at) => space.isInside(at),
    };
    const sun = up;
    expect(lightOn(views, scale(up, land(up) + 2), sun).sky).toBe(1);
    const rooms = plan.rooms.map((room) => lightOn(views, room.at, sun).sky);
    expect(Math.min(...rooms)).toBeLessThan(0.7);
  });

  it('wades in a pool, and does not drown in it', () => {
    const wet = caves.find((one) => one.plan.pool);
    const { pool } = wet.plan;
    const own = new CaveSpace([wet.plan], land);
    const over = along(pool.at, pool.up, 1);
    const deep = size(pool.at) - own.floorUnder(over);
    expect(deep).toBeLessThan(1.1);
    expect(apart(over, pool.at)).toBeCloseTo(1, 6);
  });

  it('is stopped by the roof, and by nothing under the open sky', () => {
    const roofs = plan.rooms.map((room) => space.roofOver(room.at) - size(room.at));
    const [least] = roofs.toSorted((one, other) => one - other);
    expect(least).toBeGreaterThan(0);
    expect(least).toBeLessThan(hall.tall + 5);
    expect(space.roofOver(scale(up, land(up) + 5))).toBe(Infinity);
  });

  it('never looks out from under the water of a pool', () => {
    const wet = caves.find((one) => one.plan.pool);
    const { pool } = wet.plan;
    const own = new CaveSpace([wet.plan], land);
    const eyes = along(pool.at, pool.up, 1.5);
    const sunk = along(pool.at, pool.up, -0.8);
    const dry = along(pool.at, pool.up, 2);
    expect(size(minus(own.abovePool(eyes, sunk), pool.at))).toBeCloseTo(0.3, 6);
    expect(own.abovePool(eyes, dry)).toBe(dry);
  });
});
