import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import { layoutMission } from '../../../src/data/missions/layout.js';

const flat = (extra = {}) => ({ screens: 2, waves: [['knife']], ...extra });

function missionWith(exit) {
  return layoutMission(
    {
      name: 'Test',
      theme: 'taProhm',
      boss: 'guardian',
      crates: ['ration'],
      props: [],
      endWall: 'angkorWatDoor',
      zones: [flat({ exit }), flat(), { boss: 'guardian' }],
    },
    0,
  );
}

describe('a zone that ends in a ride', () => {
  it('lays its exit on its last screen and the heroes where they stood on the screen', () => {
    const { zones } = missionWith({ kind: 'lift', at: 672, width: 80, ride: 200 });
    const [zone, next] = zones;
    const exit = zone.exit;

    expect(exit).toMatchObject({ kind: 'lift', x: zone.left + 672, width: 80, ride: 200 });
    expect(exit.fromCameraX).toBe(zone.right - VIEW_WIDTH);
    expect(exit.toCameraX).toBe(next.left);
    expect(exit.fromScreenX).toBe(exit.toScreenX);
    expect(exit.x + exit.shift - exit.toCameraX).toBe(exit.x - exit.fromCameraX);
  });

  it('lands on the next zone own spot, its camera kept on the zone', () => {
    const { zones } = missionWith({ kind: 'fall', at: 672, width: 80, ride: 150, arriveAt: 80 });
    const [zone, next] = zones;
    const exit = zone.exit;

    expect(exit.x + exit.shift).toBe(next.left + 80);
    expect(exit.toCameraX).toBe(next.left);
    expect(exit.toScreenX).toBe(80);
    expect(exit.fromScreenX).toBe(672 - VIEW_WIDTH);
  });

  it('says of a lift that carries on that it is the same one there', () => {
    const on = missionWith({ kind: 'lift', at: 672, width: 80, ride: 200, carriesOn: true });
    const off = missionWith({ kind: 'lift', at: 672, width: 80, ride: 200 });

    expect(on.zones[0].exit.carriesOn).toBe(true);
    expect('carriesOn' in off.zones[0].exit).toBe(false);
  });

  it('leaves zones without one as they were, and puts no crate on the road a ride skips', () => {
    const plain = missionWith(undefined);
    const riding = missionWith({ kind: 'lift', at: 672, width: 80, ride: 200 });

    expect(plain.zones.some((zone) => 'exit' in zone)).toBe(false);
    expect(plain.crates.some((crate) => crate.x === plain.zones[1].left - 120)).toBe(true);
    expect(riding.crates.some((crate) => crate.x === riding.zones[1].left - 120)).toBe(false);
  });
});

describe('a wave with a place of its own', () => {
  it('stands where it says, from the zone left wall, and the others spread as ever', () => {
    const spec = {
      name: 'Test',
      theme: 'taProhm',
      boss: 'guardian',
      crates: [],
      props: [],
      endWall: 'angkorWatDoor',
      zones: [flat({ waves: [{ kinds: ['knife'], at: 300 }, ['sling'], ['grunt']] })],
    };
    const [zone] = layoutMission(spec, 0).zones;

    expect(zone.waves[0]).toMatchObject({ at: zone.left + 300, kinds: ['knife'], ambush: null });
    expect(zone.waves[2].lock).toBe(true);
  });
});

describe('a lift that goes down', () => {
  it('is a lift going down only when its zone says so', () => {
    const down = missionWith({ kind: 'lift', at: 672, width: 80, ride: 200, down: true });
    const up = missionWith({ kind: 'lift', at: 672, width: 80, ride: 200 });

    expect(down.zones[0].exit.down).toBe(true);
    expect(up.zones[0].exit.down).toBe(false);
  });
});

describe('a ride of its own kind', () => {
  it('keeps the fights its raiders come aboard for and where it crosses the screen', () => {
    const fights = [{ at: 0.4, kinds: ['knife'], from: 'water' }];
    const lift = { kind: 'lift', at: 672, width: 80, ride: 200 };
    const [zone] = missionWith({ ...lift, fights, driftOver: [0.2, 0.8] }).zones;
    const [plain] = missionWith(lift).zones;

    expect(zone.exit).toMatchObject({ fights, driftOver: [0.2, 0.8] });
    expect(plain.exit).not.toHaveProperty('fights');
    expect(plain.exit).not.toHaveProperty('driftOver');
  });
});
