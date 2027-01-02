import { describe, expect, it } from 'vitest';
import { GROUND_Y, VIEW_WIDTH } from '../../../src/config.js';
import { burrowIn, dropIn, surfaceIn } from '../../../src/data/missions/ambushes.js';
import { layoutMission } from '../../../src/data/missions/layout.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';

const SPEC = {
  name: 'Test Road',
  theme: 'pineRidge',
  boss: 'khan',
  reinforcements: ['grunt'],
  crates: ['ration', 'sword'],
  endWall: 'tpDoor',
  zones: [
    { screens: 1, waves: [['grunt'], ['grunt', 'knife']] },
    { screens: 3, waves: [['grunt'], ['knife'], ['grunt', 'grunt']] },
    { boss: 'colossus', label: 'Gate' },
    { boss: 'khan', label: 'Camp' },
  ],
};

describe('laying out a mission', () => {
  const mission = layoutMission(SPEC, 4);

  it('numbers the mission and its fighting zones', () => {
    expect(mission).toMatchObject({ index: 4, number: 5, name: 'Test Road' });
    expect(mission.zones.map((zone) => zone.label)).toEqual([
      'Zone 5-1',
      'Zone 5-2',
      'Gate',
      'Camp',
    ]);
  });

  it('places zones one after another with road between them', () => {
    const [first, wide, gate, camp] = mission.zones;
    expect(first).toMatchObject({ left: 300, right: 300 + VIEW_WIDTH, at: 410, screens: 1 });
    expect(wide.left).toBe(first.right + 300);
    expect(wide.right - wide.left).toBe(VIEW_WIDTH * 3);
    expect(gate.right - gate.left).toBe(VIEW_WIDTH);
    expect(mission.length).toBe(camp.right);
  });

  it('sends every wave of a single screen in at the start, the last one locking', () => {
    const [first] = mission.zones;
    expect(first.waves.map((wave) => wave.at)).toEqual([first.at, first.at]);
    expect(first.waves.map((wave) => wave.lock)).toEqual([false, true]);
  });

  it('spreads the waves of a wide zone across it, the last on its final screen', () => {
    const wide = mission.zones[1];
    const spots = wide.waves.map((wave) => wave.at);
    expect(spots[0]).toBe(wide.at);
    expect(spots[1]).toBeGreaterThan(spots[0]);
    expect(spots[2] - VIEW_WIDTH * 0.42).toBeGreaterThanOrEqual(wide.right - VIEW_WIDTH - 1);
    expect(wide.waves.map((wave) => wave.lock)).toEqual([false, false, true]);
  });

  it('turns a boss zone into one locked wave of that boss', () => {
    expect(mission.zones[2]).toMatchObject({ boss: 'colossus', screens: 1 });
    expect(mission.zones[2].waves).toEqual([
      { kinds: ['colossus'], ambush: null, at: mission.zones[2].at, lock: true },
    ]);
  });

  it('keeps where a boss waits for the hero, and how long he sleeps on once met', () => {
    const wavesOf = (gate) => layoutMission({ ...SPEC, zones: [gate] }, 0).zones[0].waves;
    const gate = { boss: 'colossus', label: 'Gate', bossWaitsAt: 250 };

    expect(wavesOf({ ...gate, bossWakes: 90 })[0]).toMatchObject({ waitsAt: 550, wakes: 90 });
    expect(wavesOf(gate)[0]).not.toHaveProperty('wakes');
  });

  it('keeps the way a wave ambushes the hero, and lays out its raiders as any wave', () => {
    const zones = [
      { screens: 2, waves: [['grunt'], dropIn(['knife', 'grunt']), burrowIn(['ghoul'])] },
    ];
    const [zone] = layoutMission({ ...SPEC, zones }, 0).zones;
    expect(zone.waves.map(({ kinds, ambush, lock }) => [kinds, ambush, lock])).toEqual([
      [['grunt'], null, false],
      [['knife', 'grunt'], 'drop', false],
      [['ghoul'], 'burrow', true],
    ]);
  });

  it('finds the spots of a wave that comes up out of the water on the road, and leaves them out where it names none', () => {
    const zones = [
      { screens: 2, waves: [surfaceIn(['diver'], [40, 90]), surfaceIn(['diver', 'knife'])] },
    ];
    const [zone] = layoutMission({ ...SPEC, zones }, 0).zones;
    expect(zone.waves[0].spots).toEqual([zone.left + 40, zone.left + 90]);
    expect(zone.waves[1]).toMatchObject({ ambush: 'surface', lock: true });
    expect(zone.waves[1].spots).toBeUndefined();
  });

  it('puts crates before every zone and inside the wide ones, leaves the weapon ones out, and the wall at the end', () => {
    const [first, wide, , camp] = mission.zones;
    expect(mission.crates.map((crate) => [crate.x, crate.item])).toEqual([
      [first.left - 120, 'ration'],
      [wide.left + VIEW_WIDTH + 60, 'ration'],
      [camp.left - 120, 'ration'],
    ]);
    expect(mission.props).toEqual([{ kind: 'tpDoor', x: mission.length - 61, y: GROUND_Y }]);
  });

  it('stands the crate before a zone where the zone says, if it does', () => {
    const [first, ...others] = SPEC.zones;
    const { crates, zones } = layoutMission(
      { ...SPEC, zones: [{ ...first, crate: 64 }, ...others] },
      4,
    );
    expect(crates[0].x).toBe(zones[0].left + 64);
    expect(crates.slice(1)).toEqual(mission.crates.slice(1));
  });

  it('puts the crate inside a wide zone where the zone asks for it', () => {
    const zones = [{ ...SPEC.zones[1], crateAt: 500 }];
    const own = layoutMission({ ...SPEC, zones, crates: ['ration'] }, 4);
    const [zone] = own.zones;

    expect(own.crates.map((crate) => crate.x)).toEqual([zone.left - 120, zone.left + 500]);
  });

  it('has a low bowl before a zone that asks for it, in the place of its crate', () => {
    const wide = SPEC.zones[1];
    const cratesOf = (zone) =>
      layoutMission({ ...SPEC, zones: [zone], crates: ['ration'] }, 4).crates;
    const [before, inside] = cratesOf(wide);

    expect(cratesOf({ ...wide, crateLow: true })).toEqual([{ ...before, low: true }, inside]);
  });

  it('has the food of a zone in a breakable of the kind it asks for', () => {
    const wide = { ...SPEC.zones[1], crateKind: 'shipBox' };
    const { crates } = layoutMission({ ...SPEC, zones: [wide], crates: ['ration'] }, 4);

    expect(crates.map(({ kind }) => kind)).toEqual(['shipBox', 'shipBox']);
  });

  it('stands every crate and prop on the ground of a hilly road', () => {
    const hilly = layoutMission(
      {
        ...SPEC,
        zones: SPEC.zones.map((zone) => ({
          ...zone,
          ground: [
            [-200, 0],
            [-150, 30],
            [150, 30],
            [200, 0],
          ],
        })),
      },
      0,
    );
    const things = [...hilly.crates, ...hilly.props];
    for (const thing of things) {
      expect(thing.y).toBe(groundAt(hilly.terrain, thing.x));
    }

    expect(things.some((thing) => thing.y < GROUND_Y)).toBe(true);
  });

  it("stands the way in from the last mission behind the hero's start, first of the props", () => {
    const entered = layoutMission({ ...SPEC, entry: 'tpDoorBroken' }, 6);
    expect(entered.props[0]).toEqual({ kind: 'tpDoorBroken', x: 10, y: GROUND_Y });
    expect(entered.props.slice(1)).toEqual(mission.props);
    expect(mission.props.some((prop) => prop.kind === 'tpDoorBroken')).toBe(false);
  });

  it("stands the way in in the new road's mist where the road is entered in mist", () => {
    const entered = layoutMission({ ...SPEC, entry: 'kohKerDoorOut', entryInMist: true }, 6);
    expect(entered.props[0].kind).toBe('kohKerDoorMistOut');
    expect(entered.wayIn.wall).toBe(entered.props[0]);
  });

  it("stands the way in in the new road's dusk where the road is entered at dusk", () => {
    const entered = layoutMission({ ...SPEC, entry: 'bokorDoorOut', entryAtDusk: true }, 6);

    expect(entered.props[0].kind).toBe('bokorDoorDuskOut');
    expect(entered.wayIn.wall).toBe(entered.props[0]);
  });

  it("stands the way in in the new road's dawn where the road is entered at dawn", () => {
    const entered = layoutMission({ ...SPEC, entry: 'samborPreiKukDoorOut', entryAtDawn: true }, 6);

    expect(entered.props[0].kind).toBe('samborPreiKukDoorDawnOut');
    expect(entered.wayIn.wall).toBe(entered.props[0]);
  });

  it('walks into a zone over a road of its own length (`road`), its scene from where it says', () => {
    const zones = SPEC.zones.with(1, { ...SPEC.zones[1], road: 96, sceneFrom: -96 });
    const near = layoutMission({ ...SPEC, zones }, 4);

    expect(near.zones[1].left).toBe(near.zones[0].right + 96);
    expect(near.zones[1].sceneFrom).toBe(near.zones[0].right);
    expect(near.length).toBe(mission.length - 300 + 96);
  });

  it("goes on past the last boss's one screen where his zone says so, its door at the road's end", () => {
    const zones = SPEC.zones.with(-1, { ...SPEC.zones.at(-1), roadPast: 120 });
    const longer = layoutMission({ ...SPEC, zones }, 4);

    expect(longer.length).toBe(longer.zones.at(-1).right + 120);
    expect(longer.props.at(-1).x).toBe(mission.props.at(-1).x + 120);
  });
});
